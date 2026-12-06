// Client-side search over /search.json. No network calls beyond that one file.
(function () {
  var box = document.getElementById('search-box');
  var list = document.getElementById('search-results');
  var status = document.getElementById('search-status');
  if (!box || !list) { return; }
  var pages = null;

  function escapeHtml(s) {
    return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }
  function escapeRegex(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }

  function snippet(text, terms) {
    var lower = text.toLowerCase();
    var at = -1;
    for (var i = 0; i < terms.length && at < 0; i++) { at = lower.indexOf(terms[i]); }
    if (at < 0) { at = 0; }
    var start = Math.max(0, at - 70);
    var piece = (start > 0 ? '… ' : '') + text.slice(start, start + 220) + ' …';
    var html = escapeHtml(piece);
    terms.forEach(function (t) {
      html = html.replace(new RegExp('(' + escapeRegex(escapeHtml(t)) + ')', 'ig'), '<mark>$1</mark>');
    });
    return html;
  }

  function run() {
    var terms = box.value.toLowerCase().split(/\s+/).filter(function (t) { return t.length > 1; });
    list.innerHTML = '';
    if (!pages) { status.textContent = 'Loading the index…'; return; }
    if (!terms.length) { status.textContent = ''; return; }
    var hits = [];
    pages.forEach(function (p) {
      var title = p.title.toLowerCase();
      var text = p.text.toLowerCase();
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i];
        var inTitle = title.indexOf(t) >= 0;
        var count = text.split(t).length - 1;
        if (!inTitle && count === 0) { return; }
        score += (inTitle ? 50 : 0) + Math.min(count, 20);
      }
      hits.push({ page: p, score: score });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    status.textContent = hits.length ? hits.length + (hits.length === 1 ? ' page' : ' pages') : 'No page contains all of those words.';
    hits.slice(0, 30).forEach(function (h) {
      var li = document.createElement('li');
      li.innerHTML = '<a href="' + encodeURI(h.page.url) + '">' + escapeHtml(h.page.title) + '</a>' +
        (h.page.kicker ? ' <span class="search-kicker">' + escapeHtml(h.page.kicker) + '</span>' : '') +
        '<p>' + snippet(h.page.text, terms) + '</p>';
      list.appendChild(li);
    });
  }

  box.addEventListener('input', run);
  fetch(box.getAttribute('data-index'))
    .then(function (r) { return r.json(); })
    .then(function (data) {
      pages = data;
      var q = new URLSearchParams(window.location.search).get('q');
      if (q) { box.value = q; }
      run();
    })
    .catch(function () { status.textContent = 'The search index could not be loaded. Use the site map instead.'; });
  box.focus();
})();
