"""Print the built course site to one PDF edition, with a cover, contents, bookmarks and page numbers.

    python3 tools/make_pdf.py <built-site-dir> <output.pdf>

Needs Google Chrome (headless printing) and pypdf. Pages are printed in course order: the start
pages, each reading track in docs/_data/order.yml, then the remaining content pages. Interactive or
navigation-only pages (search, site map, milestones, redirects, 404) are left out. Links that point
at the local server are rewritten to the public course address.
"""
from concurrent.futures import ThreadPoolExecutor
import functools
import html
import http.server
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject
import yaml

ROOT = Path(__file__).resolve().parents[1]
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PUBLIC = 'https://kordelfrancetech.github.io/Machine-Olfaction-Course'
START = ['/', '/about.html', '/getting-started.html', '/curriculum.html']
SKIP = {'/search.html', '/navigation.html', '/milestones.html', '/404.html'}


def course_record():
    cfg = yaml.safe_load((ROOT / 'docs' / '_config.yml').read_text())
    return cfg['title'], cfg['course'], cfg.get('preview')


def page_title(path):
    text = path.read_text(errors='ignore')
    if 'http-equiv="refresh"' in text:
        return None
    m = re.search(r'<h1[^>]*>(.*?)</h1>', text, re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else None


def reading_order(site):
    order = yaml.safe_load((ROOT / 'docs' / '_data' / 'order.yml').read_text())
    urls = list(START)
    for track in order.values():
        urls += [item['url'] for item in track]
    def file_of(url):
        return site / (url.lstrip('/') + 'index.html' if url.endswith('/') else url.lstrip('/'))
    rest = sorted('/' + p.relative_to(site).as_posix().replace('index.html', '') for p in site.rglob('*.html'))
    urls += [u for u in rest if not u.startswith('/milestones/')]
    seen, pages = set(), []
    for url in urls:
        f = file_of(url)
        if url in seen or url in SKIP or not f.is_file():
            continue
        seen.add(url)
        title = page_title(f)
        if title:
            pages.append((url, title))
    return pages


def serve(site):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site))
    handler.log_message = lambda *a: None
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f'http://127.0.0.1:{server.server_address[1]}'


def chrome_pdf(url, out, profile):
    cmd = [CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--hide-scrollbars',
           f'--user-data-dir={profile}', '--virtual-time-budget=20000', f'--print-to-pdf={out}', url]
    status = 'no attempt'
    for attempt in (1, 2, 3):
        try:
            result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
            status = f'exit {result.returncode}'
            if result.returncode == 0 and Path(out).is_file():
                return out
        except subprocess.TimeoutExpired:
            status = 'timed out'
    raise RuntimeError(f'Chrome could not print {url} ({status})')


PRINT_CSS = """
@page { margin: 18mm 16mm 20mm; }
body { font-family: Avenir, "Avenir Next", -apple-system, "Segoe UI", sans-serif; color: #111; margin: 0; }
h1 { font-size: 30pt; margin: 0 0 8mm; } h2 { font-size: 16pt; margin: 0 0 6mm; }
p { font-size: 11pt; line-height: 1.5; margin: 0 0 3mm; }
.toc { width: 100%; border-collapse: collapse; font-size: 10pt; }
.toc td { padding: 1.2mm 0; border-bottom: 0.2mm solid #ddd; } .toc td.n { text-align: right; width: 14mm; }
"""


def html_pdf(body, out, work, profile):
    src = work / (out.stem + '.html')
    src.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{PRINT_CSS}</style>'
                   f'</head><body>{body}</body></html>')
    return chrome_pdf(src.as_uri(), out, profile)


def cover_html(title, course, preview):
    doi = course.get('doi')
    lines = [f'<h1>{html.escape(title)}</h1>',
             '<h2>A graduate course in machine olfaction for robotics and physical AI</h2>',
             f'<p><strong>Kordel Kade France</strong> · {html.escape(course["publisher"])}</p>',
             f'<p>Version {html.escape(course["version"])}</p>']
    if preview:
        lines.append(f'<p>{html.escape(preview["label"])}</p>')
    if doi:
        archived = course.get('archive_title', title)
        label = 'DOI' if archived == title else f'Archived as <em>{html.escape(archived)}</em>'
        lines.append(f'<p>{label}: <a href="https://doi.org/{doi}">https://doi.org/{doi}</a></p>')
    lines += [f'<p>Read online: <a href="{PUBLIC}/">{PUBLIC}/</a></p>',
              f'<p>Text, figures and datasets: {html.escape(course["licence_name"])}. Code: MIT.</p>',
              '<p>This PDF is printed from the course website. Interactive pages (search, milestones) '
              'are online only; notebooks and datasets are in the source repository.</p>']
    return '<div style="padding-top:45mm">' + ''.join(lines) + '</div>'


def toc_html(entries):
    rows = ''.join(f'<tr><td>{html.escape(t)}</td><td class="n">{n}</td></tr>' for t, n in entries)
    return f'<h2>Contents</h2><table class="toc">{rows}</table>'


def fix_links(writer, base):
    for page in writer.pages:
        for annot in page.get('/Annots') or []:
            obj = annot.get_object()
            action = obj.get('/A')
            if action and '/URI' in action and str(action['/URI']).startswith(base):
                action[NameObject('/URI')] = TextStringObject(PUBLIC + str(action['/URI'])[len(base):])


def shrink(writer):
    """Compress the merged page streams and store large photographs as JPEG."""
    done = set()
    for page in writer.pages:
        page.compress_content_streams(level=9)
        for img in page.images:
            ref = img.indirect_reference.idnum if img.indirect_reference else None
            if ref in done:
                continue
            done.add(ref)
            im = img.image
            if im.mode in ('RGB', 'L') and im.width * im.height >= 400 * 400:
                img.replace(im, quality=82)


def main(site, out):
    site, out = Path(site).resolve(), Path(out).resolve()
    title, course, preview = course_record()
    pages = reading_order(site)
    server, base = serve(site)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        def job(i_url):
            i, (url, _) = i_url
            return chrome_pdf(base + url, work / f'p{i:03d}.pdf', work / f'profile{i}')
        with ThreadPoolExecutor(max_workers=4) as pool:
            parts = list(pool.map(job, enumerate(pages)))
        counts = [len(PdfReader(p).pages) for p in parts]
        cover = html_pdf(cover_html(title, course, preview), work / 'cover.pdf', work, work / 'profileA')
        draft = html_pdf(toc_html([(t, 0) for _, t in pages]), work / 'toc0.pdf', work, work / 'profileA')
        front = len(PdfReader(cover).pages) + len(PdfReader(draft).pages)
        starts, n = [], front + 1
        for c in counts:
            starts.append(n)
            n += c
        toc = html_pdf(toc_html([(t, s) for (_, t), s in zip(pages, starts)]), work / 'toc.pdf', work, work / 'profileA')
        assert len(PdfReader(toc).pages) == len(PdfReader(draft).pages)
        total = n - 1
        stamp_css = ('<style>@page { size: 8.5in 11in; margin: 0; } .num { height: 11in; position: relative; '
                     'page-break-after: always; } .num span { position: absolute; bottom: 5mm; left: 0; right: 0; '
                     'text-align: center; font: 9pt Avenir, sans-serif; color: #555; }</style>')
        stamps = html_pdf(stamp_css + ''.join(f'<div class="num"><span>{title} · {k}</span></div>' for k in range(1, total + 1)),
                          work / 'stamps.pdf', work, work / 'profileA')
        stamp_pages = PdfReader(stamps).pages
        writer = PdfWriter()
        for src in [cover, toc, *parts]:
            writer.append(str(src))
        for k, page in enumerate(writer.pages):
            if k >= front:
                page.merge_page(stamp_pages[k])
        writer.add_outline_item('Contents', len(PdfReader(cover).pages))
        for (_, t), s in zip(pages, starts):
            writer.add_outline_item(t, s - 1)
        fix_links(writer, base)
        shrink(writer)
        writer.add_metadata({'/Title': title, '/Author': 'Kordel Kade France',
                             '/Subject': f'Version {course["version"]}', '/Keywords': ', '.join(course['keywords'])})
        writer.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
        with open(out, 'wb') as fh:
            writer.write(fh)
    server.shutdown()
    print(f'{out}: {len(pages)} pages of the site, {total} PDF pages')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
