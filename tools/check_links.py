"""Check a built copy of the site for broken internal links, anchors and images.

    python3 tools/check_links.py path/to/built/site

Exit status is 1 if anything is broken. External links are counted, not fetched.
"""
import html
import os
import re
import sys
from urllib.parse import urljoin, urlparse, unquote


def main(root):
    pages = [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f.endswith('.html')]
    anchors, broken, external = {}, [], set()

    def ids(path):
        if path not in anchors:
            with open(path, encoding='utf-8') as handle:
                anchors[path] = set(re.findall(r'\bid="([^"]+)"', handle.read()))
        return anchors[path]

    for page in pages:
        with open(page, encoding='utf-8') as handle:
            text = handle.read()
        rel = '/' + os.path.relpath(page, root)
        for src in set(re.findall(r'<img[^>]+src="([^"]+)"', text)):
            u = urlparse(urljoin(rel, html.unescape(src)))
            if not u.netloc and not os.path.exists(os.path.join(root, unquote(u.path).lstrip('/'))):
                broken.append((rel, 'image ' + src))
        for href in set(re.findall(r'<a[^>]+href="([^"]+)"', text)):
            href = html.unescape(href)
            if href.startswith(('mailto:', 'javascript:')):
                continue
            u = urlparse(urljoin(rel, href))
            if u.netloc:
                external.add(href)
                continue
            target = os.path.join(root, unquote(u.path).lstrip('/'))
            if os.path.isdir(target):
                target = os.path.join(target, 'index.html')
            if not os.path.exists(target):
                broken.append((rel, 'link ' + href))
            elif u.fragment and target.endswith('.html') and unquote(u.fragment) not in ids(target):
                broken.append((rel, 'anchor ' + href))
            elif u.path.endswith('.md'):
                broken.append((rel, 'unconverted link ' + href))

    print('pages: %d | external links: %d | broken internal: %d' % (len(pages), len(external), len(broken)))
    for rel, what in sorted(broken):
        print('  %s: %s' % (rel, what))
    return 1 if broken else 0


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
