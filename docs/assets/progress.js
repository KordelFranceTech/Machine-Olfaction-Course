/*
 * Progress and milestones for Foundations of Machine Olfaction for Robotics.
 *
 * No dependencies and no network requests. A reader's ticks are kept in this browser's
 * localStorage under one key and are never sent anywhere. If storage is unavailable
 * (private mode, blocked site data) the page still works; the ticks then last until it closes.
 *
 * Used by two kinds of page:
 *   a module, lab or build-stage page   one "Mark complete" box (_includes/progress-toggle.html)
 *   milestones.html                     checklist, progress bars, badges, sharing, export/import
 *
 * Which items unlock which badge comes from _data/milestones.yml, printed into the page as
 * JSON in <script type="application/json" id="progress-rules">.
 */
(function () {
  'use strict';

  var KEY = 'fmo-progress-v1';
  var ID_PATTERN = /^[a-z0-9][a-z0-9-]{0,39}$/;
  var MAX_IDS = 500;

  var storageWorks = true;
  var done = {};            // item id -> true
  var rules = [];

  /* ---------- storage ---------- */

  function cleanIds(list) {
    var out = {};
    if (!Array.isArray(list)) { return out; }
    list.slice(0, MAX_IDS).forEach(function (id) {
      if (typeof id === 'string' && ID_PATTERN.test(id)) { out[id] = true; }
    });
    return out;
  }

  function load() {
    try {
      var raw = window.localStorage.getItem(KEY);
      var parsed = raw ? JSON.parse(raw) : null;
      return cleanIds(parsed && parsed.done);
    } catch (error) {
      storageWorks = false;
      return {};
    }
  }

  function save() {
    try {
      window.localStorage.setItem(KEY, JSON.stringify({ version: 1, done: Object.keys(done).sort() }));
      storageWorks = true;
    } catch (error) {
      storageWorks = false;
    }
    showStorageNote();
  }

  function storageProbe() {
    try {
      var probe = KEY + '-probe';
      window.localStorage.setItem(probe, '1');
      window.localStorage.removeItem(probe);
      return true;
    } catch (error) {
      return false;
    }
  }

  /* ---------- rules ---------- */

  function readRules() {
    var node = document.getElementById('progress-rules');
    if (!node) { return []; }
    try {
      var parsed = JSON.parse(node.textContent);
      return Array.isArray(parsed) ? parsed : [];
    } catch (error) {
      return [];
    }
  }

  function countDone(ids) {
    return ids.filter(function (id) { return done[id]; }).length;
  }

  // Returns { got, of, unlocked } for one milestone. With alternatives, the closest one counts.
  function status(rule) {
    var all = rule.all || [];
    var got = countDone(all);
    var of = all.length;
    var groups = rule.any_of || [];
    if (groups.length) {
      var best = groups[0];
      groups.forEach(function (group) {
        if (group.length - countDone(group) < best.length - countDone(best)) { best = group; }
      });
      got += countDone(best);
      of += best.length;
    }
    return { got: got, of: of, unlocked: of > 0 && got === of };
  }

  function unlockedIds() {
    return rules.filter(function (rule) { return status(rule).unlocked; })
                .map(function (rule) { return rule.id; });
  }

  /* ---------- messages ---------- */

  function announce(message) {
    var live = document.getElementById('progress-live');
    if (live) { live.textContent = message; }
  }

  function showStorageNote() {
    var note = document.getElementById('progress-storage-note');
    if (note) { note.hidden = storageWorks; }
  }

  function titlesOf(ids) {
    return rules.filter(function (rule) { return ids.indexOf(rule.id) !== -1; })
                .map(function (rule) { return rule.title; });
  }

  /* ---------- changing the state ---------- */

  // Applies a change, saves it and returns the milestones it newly unlocked.
  function change(mutate) {
    var before = unlockedIds();
    mutate();
    save();
    return unlockedIds().filter(function (id) { return before.indexOf(id) === -1; });
  }

  function setItem(id, value) {
    return change(function () {
      if (value) { done[id] = true; } else { delete done[id]; }
    });
  }

  /* ---------- a course page: one "Mark complete" box ---------- */

  function setUpPageBox() {
    var box = document.querySelector('input[data-progress-item]');
    if (!box) { return; }
    var id = box.getAttribute('data-progress-item');
    var wrapper = box.closest('.progress-mark');
    var live = document.getElementById('progress-live');

    function paint() {
      box.checked = !!done[id];
      if (wrapper) { wrapper.classList.toggle('is-complete', box.checked); }
    }

    box.addEventListener('change', function () {
      var fresh = setItem(id, box.checked);
      paint();
      if (!live) { return; }
      live.textContent = '';
      var text = box.checked ? 'Marked complete.' : 'Mark removed.';
      if (!storageWorks) { text += ' This browser is not storing it, so it will not last.'; }
      live.appendChild(document.createTextNode(text));
      if (fresh.length) {
        var link = document.createElement('a');
        link.href = (live.getAttribute('data-milestones-url') || 'milestones.html') + '#badge-' + fresh[0];
        link.textContent = 'See and share it';
        live.appendChild(document.createTextNode(' Milestone unlocked: ' + titlesOf(fresh).join(', ') + '. '));
        live.appendChild(link);
        live.appendChild(document.createTextNode('.'));
      }
    });

    if (wrapper) { wrapper.hidden = false; }
    paint();
    return paint;
  }

  /* ---------- the milestones page ---------- */

  function paintChecklist() {
    Array.prototype.forEach.call(document.querySelectorAll('input[data-item]'), function (box) {
      box.checked = !!done[box.getAttribute('data-item')];
    });
  }

  function paintBars() {
    Array.prototype.forEach.call(document.querySelectorAll('progress[data-track-bar]'), function (bar) {
      var track = bar.getAttribute('data-track-bar');
      var got;
      var of;
      if (track === 'milestones') {
        got = unlockedIds().length;
        of = rules.length;
      } else {
        var boxes = document.querySelectorAll('input[data-item][data-track="' + track + '"]');
        of = boxes.length;
        got = Array.prototype.filter.call(boxes, function (box) {
          return done[box.getAttribute('data-item')];
        }).length;
      }
      bar.max = of || 1;
      bar.value = got;
      var count = document.querySelector('[data-track-count="' + track + '"]');
      if (count) { count.textContent = got + ' of ' + of; }
    });
  }

  function paintBadges() {
    rules.forEach(function (rule) {
      var card = document.getElementById('badge-' + rule.id);
      if (!card) { return; }
      var state = status(rule);
      card.classList.toggle('is-unlocked', state.unlocked);
      var label = card.querySelector('[data-badge-state]');
      if (label) {
        label.textContent = state.unlocked ? 'Unlocked' : 'Locked · ' + state.got + ' of ' + state.of + ' done';
      }
      var share = card.querySelector('[data-badge-share]');
      if (share) { share.hidden = !state.unlocked; }
    });
  }

  function paintBoard() {
    paintChecklist();
    paintBars();
    paintBadges();
  }

  // The share links are written at build time. In a local preview the milestone address has
  // no host, so rebuild the links around the address this page was actually loaded from.
  function fixShareLinks() {
    Array.prototype.forEach.call(document.querySelectorAll('.share-actions'), function (block) {
      var given = block.getAttribute('data-share-url') || '';
      var absolute;
      try { absolute = new URL(given, document.baseURI).href; } catch (error) { return; }
      if (absolute === given) { return; }
      var text = block.getAttribute('data-share-text') || '';
      var post = text + ' ' + absolute;
      var targets = {
        x: 'https://twitter.com/intent/tweet?text=' + encodeURIComponent(text) + '&url=' + encodeURIComponent(absolute),
        linkedin: 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(absolute),
        bluesky: 'https://bsky.app/intent/compose?text=' + encodeURIComponent(post),
        threads: 'https://www.threads.net/intent/post?text=' + encodeURIComponent(post)
      };
      block.setAttribute('data-share-url', absolute);
      Array.prototype.forEach.call(block.querySelectorAll('a[data-share]'), function (link) {
        var target = targets[link.getAttribute('data-share')];
        if (target) { link.href = target; }
      });
      var shown = block.querySelector('.share-preview-url');
      if (shown) { shown.textContent = absolute; }
    });
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (error) { ok = false; }
      document.body.removeChild(area);
      if (ok) { resolve(); } else { reject(new Error('copy failed')); }
    });
  }

  function setUpSharing() {
    fixShareLinks();
    var canShare = typeof navigator.share === 'function';
    Array.prototype.forEach.call(document.querySelectorAll('.share-native'), function (button) {
      button.hidden = !canShare;
      if (button.parentNode && button.parentNode.tagName === 'LI') { button.parentNode.hidden = !canShare; }
    });

    document.addEventListener('click', function (event) {
      var button = event.target.closest ? event.target.closest('.share-native, .share-copy') : null;
      if (!button) { return; }
      var block = button.closest('.share-actions');
      if (!block) { return; }
      var title = block.getAttribute('data-share-title') || '';
      var text = block.getAttribute('data-share-text') || '';
      var url = block.getAttribute('data-share-url') || '';

      if (button.classList.contains('share-native')) {
        navigator.share({ title: title, text: text, url: url }).catch(function () { /* dismissed */ });
        return;
      }
      copyText(text + ' ' + url).then(function () {
        button.textContent = 'Copied';
        announce('Post text for ' + title + ' copied.');
        window.setTimeout(function () { button.textContent = 'Copy post text'; }, 2500);
      }, function () {
        announce('Copying was blocked. Select the post text shown above the buttons instead.');
      });
    });
  }

  function exportProgress() {
    var payload = {
      course: 'Foundations of Machine Olfaction for Robotics',
      version: 1,
      exported: new Date().toISOString(),
      done: Object.keys(done).sort()
    };
    var blob = new Blob([JSON.stringify(payload, null, 2) + '\n'], { type: 'application/json' });
    var url = URL.createObjectURL(blob);
    var link = document.createElement('a');
    link.href = url;
    link.download = 'machine-olfaction-progress.json';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    announce('Progress exported: ' + payload.done.length + ' items.');
  }

  function importProgress(file) {
    if (!file) { return; }
    if (file.size > 200000) {
      announce('That file is too large to be a progress export.');
      return;
    }
    var reader = new FileReader();
    reader.onerror = function () { announce('The file could not be read.'); };
    reader.onload = function () {
      var incoming;
      try {
        var parsed = JSON.parse(String(reader.result));
        incoming = cleanIds(Array.isArray(parsed) ? parsed : parsed && parsed.done);
      } catch (error) {
        announce('That file is not a progress export from this course.');
        return;
      }
      // Keep only ids this page lists, so a stray or outdated entry is not counted.
      var ids = Object.keys(incoming).filter(function (id) {
        return document.querySelector('input[data-item="' + id + '"]');
      });
      if (!ids.length) {
        announce('That file holds no completed items.');
        return;
      }
      var added = ids.filter(function (id) { return !done[id]; }).length;
      var fresh = change(function () {
        ids.forEach(function (id) { done[id] = true; });
      });
      paintBoard();
      announce('Imported ' + ids.length + ' items, ' + added + ' of them new.' +
        (fresh.length ? ' Milestones unlocked: ' + titlesOf(fresh).join(', ') + '.' : ''));
    };
    reader.readAsText(file);
  }

  function setUpBoard() {
    if (!document.querySelector('input[data-item]')) { return; }

    document.addEventListener('change', function (event) {
      var box = event.target;
      if (!box || !box.matches || !box.matches('input[data-item]')) { return; }
      var fresh = setItem(box.getAttribute('data-item'), box.checked);
      paintBars();
      paintBadges();
      announce(fresh.length ? 'Milestone unlocked: ' + titlesOf(fresh).join(', ') + '.' : '');
    });

    var exportButton = document.getElementById('progress-export');
    if (exportButton) { exportButton.addEventListener('click', exportProgress); }

    var importInput = document.getElementById('progress-import');
    var importButton = document.getElementById('progress-import-button');
    if (importInput && importButton) {
      importButton.addEventListener('click', function () { importInput.click(); });
      importInput.addEventListener('change', function () {
        importProgress(importInput.files && importInput.files[0]);
        importInput.value = '';
      });
    }

    var resetButton = document.getElementById('progress-reset');
    if (resetButton) {
      resetButton.addEventListener('click', function () {
        var count = Object.keys(done).length;
        if (!count) {
          announce('Nothing to reset: no items are ticked.');
          return;
        }
        if (!window.confirm('Clear all ' + count + ' ticks stored in this browser? Export first if you want a copy.')) {
          return;
        }
        done = {};
        try { window.localStorage.removeItem(KEY); } catch (error) { storageWorks = false; }
        paintBoard();
        announce('Progress reset.');
      });
    }

    setUpSharing();
    paintBoard();
    return paintBoard;
  }

  /* ---------- start ---------- */

  function start() {
    rules = readRules();
    done = load();
    if (storageWorks) { storageWorks = storageProbe(); }
    showStorageNote();

    var repaintBox = setUpPageBox();
    var repaintBoard = setUpBoard();

    // Keep two open tabs in step.
    window.addEventListener('storage', function (event) {
      if (event.key !== null && event.key !== KEY) { return; }
      done = load();
      if (repaintBox) { repaintBox(); }
      if (repaintBoard) { repaintBoard(); }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', start);
  } else {
    start();
  }
}());
