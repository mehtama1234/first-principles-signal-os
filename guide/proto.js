/* Guide prototype v2 — behaviour + composed scale model. Content comes from window.P (data.js). */
(function () {
  'use strict';
  var P = window.P, T = Guide.T, CO = Guide.iso;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var f1 = function (v) { return Math.round(v * 10) / 10; };
  var inner = function (s) { return s.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, ''); };
  var qs = new URLSearchParams(location.search);
  var page = document.body.dataset.page;
  var MONO = "'JetBrains Mono', ui-monospace, monospace";

  /* ---------- test state (window.name survives navigation in this tab) ---------- */
  var KEY = 'p_' + P.slug;
  var store = {
    all: function () { try { var o = JSON.parse(window.name || '{}'); return (o && o[KEY]) || {}; } catch (e) { return {}; } },
    get: function (k) { var v = store.all()[k]; return v === undefined ? null : v; },
    set: function (k, v) { var o; try { o = JSON.parse(window.name || '{}') || {}; } catch (e) { o = {}; } var a = o[KEY] || {}; a[k] = v; o[KEY] = a; try { window.name = JSON.stringify(o); } catch (e) { /* ignore */ } }
  };
  if (qs.get('task') && P.tasks[+qs.get('task') - 1]) store.set('task', +qs.get('task'));
  function done(n) {
    if (store.get('task') !== n) return;
    var res = store.get('results') || {}; res[n] = 'pass'; store.set('results', res); store.set('task', null);
    var b = $('#taskbar'); if (b) b.remove();
    var t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status');
    t.innerHTML = '<span>Task ' + n + ' complete.</span><a href="test.html">Back to the tasks</a>';
    document.body.appendChild(t);
  }
  function taskBanner() {
    var n = store.get('task'); if (!n || page === 'test') return;
    var b = document.createElement('div'); b.className = 'notice ghostbox'; b.id = 'taskbar'; b.setAttribute('role', 'note');
    b.style.cssText = 'margin:12px auto 0;max-width:1248px;width:calc(100% - 32px)';
    b.innerHTML = '<span><span class="mono" style="font-size:13px">TASK ' + n + ' · </span>' + esc(P.tasks[n - 1].text) + '</span><a href="test.html">Leave task</a>';
    var m = $('main'); m.insertBefore(b, m.firstChild);
  }

  /* ---------- the composed 2.5D scale model ---------- */
  /* stages along world X on one plate; leaders leave each top-back vertex straight up, then elbow right. */
  function model(o) {
    o = o || {};
    var st = P.stages, n = st.length, S = 100, a = 60, b = 60, Y0 = 30, B = 120, A = n * S + 10, fs = o.fs || 21;
    var lift = o.lift || 0, ox = B * CO + 16, oy = 0, out = [], lab = [];
    var p = function (X, Y, Z) { return [ox + (X - Y) * CO, oy + (X + Y) * 0.5 - (Z || 0)]; };
    var hs = st.map(function (s) { return s.h || 56; });
    var tops = st.map(function (s, i) { var z = hs[i] + (s.focus ? lift : 0); return p(i * S + 20, Y0, z); });
    var R0 = Math.min.apply(null, tops.map(function (t, i) { return t[1] - 52 - i * 50; }));
    oy = -R0 + 26; // shift everything down so the first label row sits at y=26
    tops = st.map(function (s, i) { var z = hs[i] + (s.focus ? lift : 0); return p(i * S + 20, Y0, z); });
    var rows = st.map(function (s, i) { return 26 + i * 50; });
    // plate
    var pl = Guide.svg('plate', { a: A, b: B, grid: 0 }); var po = p(0, 0, 0);
    out.push('<g class="guide-fade"><g transform="translate(' + f1(po[0] - (8 + B * CO)) + ' ' + f1(po[1] - 8) + ')">' + inner(pl) + '</g></g>');
    // spine
    var sp = Guide.svg('block', { a: A - 60, b: 18, h: 6, tone: 'esp', shadow: false, sx: n * 2, sy: 1, sz: 1 }); var so = p(20, Y0 + a / 2 - 9, 0);
    out.push('<g class="guide-drop" style="animation-delay:60ms"><g transform="translate(' + f1(so[0] - 14 - 18 * CO) + ' ' + f1(so[1] - 14 - 6) + ')">' + inner(sp) + '</g></g>');
    st.forEach(function (s, i) {
      var X = i * S + 20, h = hs[i], z0 = s.focus ? lift : 0, g = '', cls = s.ghost ? ' ghost' : '';
      var q = p(X, Y0, z0);
      if (s.ghost) g = ghostBox(p, X, Y0, a, b, h);
      else {
        var blk = Guide.svg('block', { a: a, b: b, h: h, focus: !!s.focus, sx: s.sx || 3, sy: s.sy || 3, sz: s.sz || 2, shadow: !lift || !s.focus });
        g = '<g transform="translate(' + f1(q[0] - 14 - b * CO) + ' ' + f1(q[1] - 14 - h) + ')">' + inner(blk) + '</g>';
        if (lift && s.focus) { var dl = ''; [[X, Y0 + b], [X + a, Y0 + b], [X + a, Y0]].forEach(function (c) { var u = p(c[0], c[1], lift), d = p(c[0], c[1], 0); dl += 'M' + f1(u[0]) + ' ' + f1(u[1]) + 'L' + f1(d[0]) + ' ' + f1(d[1]); });
          g = '<path d="' + dl + '" stroke="' + T.rust + '" stroke-width="1.5" stroke-dasharray="4 4" fill="none"/>' + g; }
      }
      out.push('<g class="guide-drop' + cls + '" style="animation-delay:' + (140 + i * 70) + 'ms">' + g + '</g>');
      // leader
      var t = tops[i], ry = rows[i], col = s.focus ? T.rust : T.muted, tc = s.focus ? T.rust : T.ink, L = '';
      L += '<path d="M' + f1(t[0]) + ' ' + f1(t[1]) + 'V' + f1(ry) + 'H' + f1(t[0] + 16) + '" fill="none" stroke="' + col + '" stroke-width="' + (s.focus ? 1.5 : 1) + '"' + (s.ghost ? ' stroke-dasharray="4 3"' : '') + '/>';
      L += '<circle cx="' + f1(t[0]) + '" cy="' + f1(t[1]) + '" r="2.6" fill="' + col + '"/>';
      L += '<text x="' + f1(t[0] + 24) + '" y="' + f1(ry + 5) + '" font-family="' + MONO + '" font-size="' + fs + '" font-weight="500" fill="' + tc + '">' + esc(s.name) + '</text>';
      var sub = s.ghost ? '—  ' + (s.ghostTag || 'no source') : s.short;
      if (sub) {
        if (s.ghost) { var gw = sub.length * fs * 0.6 + 14; L += '<path d="M' + f1(t[0] + 18) + ' ' + f1(ry + 11) + 'h' + f1(gw) + 'v22h' + f1(-gw) + 'Z" fill="' + T.paper + '" stroke="' + T.ctl + '" stroke-width="1.5" stroke-dasharray="4 3"/>'; }
        L += '<text x="' + f1(t[0] + 24) + '" y="' + f1(ry + 27) + '" font-family="' + MONO + '" font-size="' + fs + '" fill="' + T.muted + '">' + esc(sub) + '</text>';
      }
      lab.push('<g class="guide-fade lbl' + cls + (s.focus ? ' lf' : '') + '" style="animation-delay:' + (600 + i * 50) + 'ms">' + L + '</g>');
    });
    var maxLen = Math.max.apply(null, st.map(function (s) { return Math.max((pad(1) + '  ' + s.name).length, ((s.ghost ? '—  ' + (s.ghostTag || '') : s.short) || '').length); }));
    var W = Math.max(p(A, 0, 0)[0] + 10, tops[n - 1][0] + 24 + maxLen * fs * 0.6 + 10), H = p(A, B, 0)[1] + 24;
    var vb = '0 0 ' + f1(W) + ' ' + f1(H);
    if (o.crop) { var fi = st.findIndex(function (s) { return s.focus; }); var ft = tops[fi], fq = p(fi * S + 20, Y0 + b, 0);
      var cw = o.cropW || 360; vb = f1(ft[0] - 76) + ' ' + f1(rows[fi] - 22) + ' ' + cw + ' ' + f1(fq[1] - rows[fi] + 56); }
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="' + vb + '" class="guide-model' + (o.crop ? ' guide-crop' : '') + '" role="img" aria-label="' + esc(o.alt || ('Scale model of ' + P.name + ': ' + st.map(function (s, i) { return (i + 1) + ' ' + s.name + (s.ghost ? ' (unknown)' : '') + (s.focus ? ' (focus)' : ''); }).join(', '))) + '" style="overflow:hidden">' + out.join('') + lab.join('') + '</svg>';
  }
  var gid = 0;
  function ghostBox(p, x, y, a, b, h) {
    var P3 = function (X, Y, Z) { var q = p(X, Y, Z); return f1(q[0]) + ' ' + f1(q[1]); };
    var hex = 'M' + [P3(x, y, h), P3(x + a, y, h), P3(x + a, y, 0), P3(x + a, y + b, 0), P3(x, y + b, 0), P3(x, y + b, h)].join('L') + 'Z';
    var edges = 'M' + P3(x, y + b, h) + 'L' + P3(x + a, y + b, h) + 'L' + P3(x + a, y, h) + 'M' + P3(x + a, y + b, h) + 'L' + P3(x + a, y + b, 0);
    var id = 'gh' + P.slug.replace(/\W/g, '') + (++gid), c = p(x, y, h), hd = '';
    for (var k = -200; k < 260; k += 9) hd += 'M' + f1(c[0] + k - 120) + ' ' + f1(c[1] + 160) + 'L' + f1(c[0] + k + 60) + ' ' + f1(c[1] - 20);
    var m = p(x + a / 2, y + b / 2, h);
    return '<defs><clipPath id="' + id + '"><path d="' + hex + '"/></clipPath></defs><path d="' + hex + '" fill="rgba(251,248,242,.55)" stroke="' + T.ctl + '" stroke-width="1.5" stroke-dasharray="4 3"/>' +
      '<path d="' + hd + '" stroke="' + T.ctl + '" stroke-width="1" opacity=".55" clip-path="url(#' + id + ')"/><path d="' + edges + '" fill="none" stroke="' + T.ctl + '" stroke-width="1" stroke-dasharray="4 3"/>' +
      '<text x="' + f1(m[0]) + '" y="' + f1(m[1] + 8) + '" text-anchor="middle" font-family="' + MONO + '" font-size="22" fill="' + T.muted + '">—</text>';
  }
  function pad(i) { return String(i).padStart(2, '0'); }
  function tb(dwg, w) { return '<div class="tb" data-tb="' + esc(dwg) + '" data-w="' + (w || 420) + '"></div>'; }
  function cap(n, what, rust) { return '<p class="cap">FIG. ' + n + ' — ' + esc(what) + ' Rust: ' + esc(rust) + '</p>'; }
  function legendList() { return '<ol class="stage-legend">' + P.stages.map(function (s, i) { return '<li class="' + (s.focus ? 'focus' : '') + (s.ghost ? ' ghost' : '') + '"><span class="tg">' + pad(i + 1) + '</span><span>' + esc(s.name) + (s.ghost ? ' <span class="gtag">— ' + esc(s.ghostTag) + '</span>' : '') + '</span></li>'; }).join('') + '</ol>'; }
  function figure(n, opts) {
    return '<figure class="sheet hero-fig" id="fig' + n + '"><div class="fig-desk">' + model(opts) + '</div>' +
      '<div class="fig-mob">' + model({ crop: true, fs: 17, lift: opts.lift, alt: 'Detail A at 2:1: the focus stage, ' + P.stages.filter(function (s) { return s.focus; })[0].name }) + '<p class="eyebrow" style="margin-top:6px">DETAIL A · 2:1 — the focus stage. All stages:</p>' + legendList() + '</div>' +
      '<div class="figfoot">' + tb(P.dwg + '-' + pad(n), 420) + (opts.toggle ? '<button type="button" class="toggle" id="ghostToggle" aria-pressed="true">[ unknowns : on ]</button>' : '') + '</div>' +
      cap(n, opts.cap, P.rustNote) + '</figure>';
  }
  function factsHTML(list) { return '<ul class="facts">' + list.map(function (id) { var c = P.claims.filter(function (x) { return x.id === id; })[0]; return '<li><span class="v num">' + esc(c.value) + '</span><span class="k">' + esc(c.label) + '</span><span class="s">' + esc(c.src) + '</span></li>'; }).join('') + '</ul>'; }

  /* ---------- pages ---------- */
  var R = {};
  R.home = function (m) {
    m.innerHTML = '<section class="hero"><div class="wrap hero-grid"><div><p class="eyebrow">' + esc(P.eyebrow) + '</p><h1>' + esc(P.h1[0]) + ' <em>' + esc(P.h1[1]) + '</em></h1><p class="lead">' + esc(P.lead) + '</p>' +
      '<div class="ctas"><a class="cta" href="../papers/index.html">All white papers &amp; decks</a><a class="cta ghost" href="how.html">See how it works</a></div>' + factsHTML(P.heroFacts) + '</div>' +
      figure(1, { toggle: true, cap: P.figCap }) + '</div></section>' +
      '<section class="sec dk"><div class="wrap"><p class="eyebrow">Inside the model</p><h2>' + esc(P.inside[0]) + ' <em>' + esc(P.inside[1]) + '</em></h2><div class="grid g3" style="margin-top:32px">' +
      P.stages.map(function (s, i) { var wpSlug = s.path ? 'wp-' + s.path.split('/').pop().replace(/\.md$/, '') : ''; return '<article class="card tilt' + (s.ghost ? ' stg ghostc' : '') + '" style="display:flex"><p class="eyebrow" style="color:#54493f">' + (s.focus ? 'Core focus' : (s.ghost ? 'Hard blind spot' : 'Physical law')) + '</p><h3>' + esc(s.name) + '</h3><p>' + esc(s.role) + '</p><div style="display:flex;gap:12px;flex-wrap:wrap">' + (wpSlug ? '<a href="../papers/' + wpSlug + '.html">White Paper →</a><a href="../decks/md/' + wpSlug + '.html">Slide Deck ↗</a>' : '<a href="how.html#stage-' + (i + 1) + '">Read details</a>') + '</div></article>'; }).join('') +
      '</div><div class="ctas" style="margin-top:40px"><a class="cta" href="../papers/index.html">Browse all white papers &amp; decks</a><a class="cta ghost" href="deck.html">Open overview deck</a></div></div></section>';
    var b = $('#ghostToggle'), fig = $('#fig1');
    b.addEventListener('click', function () { var off = fig.classList.toggle('no-ghosts'); b.setAttribute('aria-pressed', String(!off)); b.textContent = '[ unknowns : ' + (off ? 'off' : 'on') + ' ]'; if (off) done(1); });
  };
  R.how = function (m) {
    m.innerHTML = '<section class="sec" style="padding-top:40px"><div class="wrap"><p class="eyebrow">How it works</p><h1>' + esc(P.howH[0]) + ' <em>' + esc(P.howH[1]) + '</em></h1><p class="lead">' + esc(P.howLead) + '</p>' +
      '<div style="margin-top:28px">' + figure(2, { lift: 36, cap: P.fig2Cap }) + '</div>' +
      '<div class="grid" style="margin-top:40px">' + P.stages.map(function (s, i) {
        var ic = s.ghost ? Guide.svg('ghost', { a: 60, b: 60, h: s.h || 56, label: 'Unknown', source: s.ghostTag }) : Guide.svg('block', { a: 60, b: 60, h: s.h || 56, focus: !!s.focus, alt: '' });
        return '<article class="card stg' + (s.focus ? ' focus' : '') + (s.ghost ? ' ghostc' : '') + '" id="stage-' + (i + 1) + '" tabindex="-1"><div class="ic" aria-hidden="true">' + ic + '</div><div style="display:flex;flex-direction:column;gap:8px;min-width:0"><p class="eyebrow">Stage ' + pad(i + 1) + (s.focus ? ' · the focus part' : '') + (s.ghost ? ' · unknown' : '') + '</p><h2 style="font-size:28px">' + esc(s.name) + '</h2><p>' + esc(s.role) + '</p>' +
          (s.why ? '<p><strong>Why it is the focus:</strong> ' + esc(s.why) + '</p>' : '') + (s.ghost ? '<p><span class="gtag">— ' + esc(s.ghostTag) + '</span></p>' : '') + '<p class="path">' + esc(s.path) + '</p></div></article>';
      }).join('') + '</div>' +
      (P.formulas.length ? '<h2 style="margin-top:56px">Formulas, <em>as written in the code</em></h2><div class="grid" style="margin-top:20px">' + P.formulas.map(function (f) { return '<div><pre class="formula">' + esc(f.expr) + '</pre><p class="path" style="margin-top:6px">' + esc(f.src) + (f.note ? ' — ' + esc(f.note) : '') + '</p></div>'; }).join('') + '</div>' : '') +
      '</div></section>';
    if (location.hash) { var t = $(location.hash); if (t) t.focus(); }
  };
  R.evidence = function (m) {
    var CL = P.claims.filter(function (c) { return c.kind !== 'corrected'; }), FX = P.claims.filter(function (c) { return c.kind === 'corrected'; });
    var counts = {}; CL.forEach(function (c) { counts[c.kind] = (counts[c.kind] || 0) + 1; });
    var mx = Math.max.apply(null, Object.keys(counts).map(function (k) { return counts[k]; })) + 2;
    m.innerHTML = '<section class="sec" style="padding-top:40px"><div class="wrap"><p class="eyebrow">Evidence</p><h1>Every number, <em>with its source line</em></h1><p class="lead">' + esc(P.evLead) + '</p>' +
      '<figure class="sheet" style="margin:28px 0 0"><div class="ev-bars">' + ['sourced', 'worked out', 'conflict', 'unknown'].map(function (k) { return Guide.svg('bar', { label: k[0].toUpperCase() + k.slice(1), value: counts[k] || 0, max: mx, evidence: k, focus: k === 'conflict', unit: 'claims', w: 260, note: k === 'sourced' ? 'matches code or a test' : k === 'worked out' ? 'checked by count or rerun' : k === 'conflict' ? 'text and code disagree' : 'no source in the repo' }); }).join('') + '</div>' +
      '<div class="figfoot">' + tb(P.dwg + '-03', 420) + '</div>' + cap(3, 'Claims by evidence kind, ' + CL.length + ' in all.', 'claims where the repo text and its code disagree.') + '</figure>' +
      '<div class="ev-grid" style="margin-top:32px"><div class="tbl-wrap"><table><caption class="eyebrow" style="text-align:left;padding:12px">Select a row to read the source</caption><thead><tr><th>#</th><th>Figure</th><th>What it says</th><th>Source</th><th>Kind</th></tr></thead><tbody id="evb"></tbody></table></div>' +
      '<aside class="card ins" id="ins" tabindex="-1" aria-live="polite"></aside></div>' +
      (FX.length ? '<h2 style="margin-top:56px;font-size:32px">Corrected <em>in the docs</em></h2><p class="lead">These claims no longer disagree with the code: the docs were changed to match it.</p><ul class="stage-legend" style="margin-top:16px">' + FX.map(function (c) { return '<li><span class="tg">' + esc(c.id) + '</span><span><strong>' + esc(c.label) + '.</strong> Was: “' + esc(c.quote) + '” (' + esc(c.src) + '). Now: ' + esc(c.now) + '</span></li>'; }).join('') + '</ul>' : '') +
      '</div></section>';
    var sel = qs.get('c') || CL[0].id;
    function render() {
      $('#evb').innerHTML = CL.map(function (c) { return '<tr class="' + (c.id === sel ? 'sel' : '') + '"><td class="mono">' + esc(c.id) + '</td><td class="n">' + esc(c.value) + '</td><td><button type="button" class="rowbtn" data-id="' + esc(c.id) + '" aria-pressed="' + (c.id === sel) + '">' + esc(c.label) + '</button></td><td><span class="src">' + esc(c.src) + '</span></td><td><span class="kind ' + c.kind.replace(' ', '-') + '">' + esc(c.kind) + '</span></td></tr>'; }).join('');
      var c = CL.filter(function (x) { return x.id === sel; })[0];
      $('#ins').innerHTML = '<p class="eyebrow">' + esc(c.id) + ' · ' + esc(c.kind) + '</p><p style="font:400 44px/1 Fraunces,serif;margin:0" class="num">' + esc(c.value) + '</p><h3>' + esc(c.label) + '</h3><p><span class="eyebrow">Repo text</span><br>“' + esc(c.quote) + '”</p><p class="path">' + esc(c.src) + '</p>' + (c.check ? '<p><span class="eyebrow">Checked against</span><br>' + esc(c.check) + '</p>' : '') + (c.checkSrc ? '<p class="path">' + esc(c.checkSrc) + '</p>' : '');
      $$('.rowbtn').forEach(function (b) { b.addEventListener('click', function () { sel = b.dataset.id; render(); $('#ins').focus(); if (sel === P.tasks[1].claim) done(2); }); });
    }
    render();
  };
  R.app = function (m) {
    var A = P.app, L = window.LIVE, state = L ? (qs.get('state') === 'error' ? 'error' : 'loading') : (qs.get('state') || 'populated'), liveErr = '', liveRows = null;
    if (store.get('task') === 3 && !qs.get('state')) state = 'error';
    if (L && state === 'error') liveErr = 'Preview: the first load is forced to fail so the retry path can be tried.';
    m.innerHTML = '<section class="sec" style="padding-top:40px"><div class="wrap"><p class="eyebrow">' + esc(A.eyebrow) + '</p><h1>' + esc(A.h[0]) + ' <em>' + esc(A.h[1]) + '</em></h1><p class="lead">' + esc(A.lead) + '</p>' +
      (L ? '<p class="cap" id="livesrc" style="margin-top:16px">Live: ' + esc(L.source) + '</p>' : '') + '<div class="controls" role="group" aria-label="Screen state (prototype control)"' + (L ? ' hidden' : '') + '><span class="eyebrow" style="align-self:center">State</span><div class="seg">' + ['populated', 'empty', 'loading', 'error'].map(function (s) { return '<button type="button" class="chip" data-s="' + s + '">' + s[0].toUpperCase() + s.slice(1) + '</button>'; }).join('') + '</div></div>' +
      '<div id="sb" class="statebox" aria-live="polite"></div>' +
      '<form class="card" id="af" novalidate style="margin-top:32px"><h2 style="font-size:26px">' + esc(A.formH) + '</h2><p>' + esc(A.formLead) + '</p><div class="form-grid">' +
      A.fields.map(function (f) { return '<div class="field"><label for="f_' + f.id + '">' + esc(f.label) + '</label>' + (f.options ? '<select id="f_' + f.id + '"><option value="">Choose…</option>' + f.options.map(function (o) { return '<option>' + esc(o) + '</option>'; }).join('') + '</select>' : '<input type="text" id="f_' + f.id + '" autocomplete="off">') + '<span class="hint">' + esc(f.hint) + '</span><span class="err" id="e_' + f.id + '"></span></div>'; }).join('') +
      '<div><button class="cta" type="submit">' + esc(A.submit) + '</button></div></div><div id="sent" role="status"></div></form></div></section>';
    function rows() {
      return '<div class="tbl-wrap"><table><caption class="eyebrow" style="text-align:left;padding:12px">' + esc(L && L.caption ? L.caption : A.caption) + '</caption><thead><tr>' + A.cols.map(function (c) { return '<th scope="col">' + esc(c) + '</th>'; }).join('') + '</tr></thead><tbody>' +
        (liveRows || A.rows).map(function (r) { return '<tr>' + r.map(function (v, i) { return '<td' + (i === A.numCol ? ' class="n"' : '') + '>' + esc(v) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div><p class="cap" style="margin-top:8px">' + esc(L ? L.rowsNote : A.rowsNote) + '</p>';
    }
    function render() {
      $$('.chip[data-s]').forEach(function (c) { c.setAttribute('aria-pressed', String(c.dataset.s === state)); });
      var sb = $('#sb');
      if (state === 'populated') sb.innerHTML = rows();
      if (state === 'empty') sb.innerHTML = '<div class="emptybox"><span class="dash" aria-hidden="true">—</span><h2 style="font-size:26px">' + esc(A.emptyH) + '</h2><p>' + esc(A.emptyText) + '</p><p class="cap" style="margin:8px auto 16px">' + esc(A.emptySrc) + '</p><button type="button" class="cta ghost" id="loadEx">Load the sample rows</button></div>';
      if (state === 'loading') sb.innerHTML = '<div role="status" aria-label="Loading"><p class="eyebrow" style="margin-bottom:12px">' + esc(A.loadingText) + '</p>' + [1, 2, 3, 4, 5].map(function () { return '<div class="skel skel-row"></div>'; }).join('') + '</div>';
      if (state === 'error') sb.innerHTML = '<div class="errbox" role="alert"><div><strong>Could not load the ' + esc(A.noun) + '.</strong><p style="margin:6px 0 0">' + esc(L ? (liveErr || A.errorText) : A.errorText) + '</p><p class="cap" style="margin-top:6px">' + esc(L ? 'From ' + L.source : A.errorSrc) + '</p></div><button type="button" class="cta" id="retry">Retry</button></div>';
      var r = $('#retry'); if (r) r.addEventListener('click', function () { if (L) { live(true); return; } state = 'loading'; render(); setTimeout(function () { state = 'populated'; render(); done(3); var c = $('#sb caption'); if (c) { c.tabIndex = -1; c.focus(); } }, 700); });
      var l = $('#loadEx'); if (l) { if (L) l.textContent = 'Check again'; l.addEventListener('click', function () { if (L) live(false); else { state = 'populated'; render(); } }); }
    }
    $$('.chip[data-s]').forEach(function (c) { c.addEventListener('click', function () { state = c.dataset.s; render(); }); });
    function live(fromRetry) {
      state = 'loading'; render();
      Promise.resolve().then(function () { return L.load(); }).then(function (rows) {
        liveRows = rows; state = rows.length ? 'populated' : 'empty'; render(); var ls = $('#livesrc'); if (ls) ls.textContent = 'Live: ' + L.source;
        if (fromRetry && rows.length) { done(3); var c = $('#sb caption'); if (c) { c.tabIndex = -1; c.focus(); } }
      }, function (e) { liveErr = (e && e.message) || String(e); state = 'error'; render(); var b = $('#retry'); if (fromRetry && b) b.focus(); });
    }
    render();
    if (L && state === 'loading') live(false);
    $('#af').addEventListener('submit', function (e) {
      e.preventDefault(); var bad = null, hadErr = store.get('t5err');
      A.fields.forEach(function (f) { var el = $('#f_' + f.id), v = el.value.trim(), msg = v.length >= (f.min || 1) ? '' : f.err; $('#e_' + f.id).textContent = msg; el.setAttribute('aria-invalid', msg ? 'true' : 'false'); if (msg) { el.setAttribute('aria-describedby', 'e_' + f.id); if (!bad) bad = el; } else el.removeAttribute('aria-describedby'); });
      if (bad) { bad.focus(); store.set('t5err', true); $('#sent').innerHTML = ''; return; }
      if (L && L.submit) {
        var vals = {}; A.fields.forEach(function (f) { vals[f.id] = $('#f_' + f.id).value.trim(); });
        var sb2 = $('#af button[type=submit]'); sb2.disabled = true; $('#sent').innerHTML = '<p class="sent" role="status">Sending…</p>';
        Promise.resolve().then(function () { return L.submit(vals); }).then(function (msg) { $('#sent').innerHTML = '<p class="sent">' + esc(msg) + '</p>'; sb2.disabled = false; if (hadErr) done(5); },
          function (e) { $('#sent').innerHTML = '<div class="errbox" role="alert" style="margin-top:12px"><div><strong>Not recorded.</strong><p style="margin:6px 0 0">' + esc((e && e.message) || String(e)) + '</p></div></div>'; sb2.disabled = false; if (hadErr) done(5); });
        return;
      }
      if (L) { $('#sent').innerHTML = '<p class="sent"><span class="gtag">— · not wired</span> There is no API for this yet. Nothing was sent.</p>'; if (hadErr) done(5); return; }
      $('#sent').innerHTML = '<p class="sent">prototype · nothing sent. The form checked your fields and stopped here.</p>';
      if (hadErr) done(5);
    });
  };
  R.deck = function (m) {
    var D = P.deck, cur = 0;
    m.innerHTML = '<h1 class="eyebrow" style="position:absolute;left:-9999px">' + esc(P.name) + ' deck</h1><div class="deck-shell"><div class="stage-box" id="sbx"><div class="stage" id="stg">' + D.map(function (s, i) {
      return '<section class="slide ' + (s.dark ? 'dkS' : 'ltS') + '" aria-roledescription="slide" aria-label="Slide ' + (i + 1) + ' of ' + D.length + '"><p class="eyebrow">' + pad(i + 1) + ' / ' + pad(D.length) + ' · ' + esc(s.eyebrow) + '</p><h2>' + esc(s.h[0]) + ' <em>' + esc(s.h[1]) + '</em></h2>' + slideBody(s) + '</section>';
    }).join('') + '</div></div><div class="deck-bar"><button type="button" class="cta" id="prev">‹ Previous</button><div class="dots">' + D.map(function (s, i) { return '<button type="button" class="dot" data-i="' + i + '" aria-label="Slide ' + (i + 1) + ': ' + esc(s.eyebrow) + '">' + (i + 1) + '</button>'; }).join('') + '</div><button type="button" class="cta" id="next">Next ›</button><span class="mono" style="font-size:13px" aria-live="polite" id="pos"></span><button type="button" class="cta" id="fs" aria-pressed="false">Full screen ⤢</button></div><div class="deck-legend wrap" id="dleg" hidden><p class="eyebrow" style="margin-top:16px">The model’s parts, left to right</p>' + legendList() + '</div></div>';
    function fit() { var bx = $('#sbx'), w = bx.clientWidth; $('#stg').style.transform = 'translate(-50%,-50%) scale(' + (w / 1920) + ')'; }
    function go(i) { cur = Math.max(0, Math.min(D.length - 1, i)); $$('.slide').forEach(function (s, k) { s.classList.toggle('on', k === cur); s.setAttribute('aria-hidden', String(k !== cur)); }); $$('.dot').forEach(function (d, k) { d.setAttribute('aria-current', String(k === cur)); }); $('#pos').textContent = 'Slide ' + (cur + 1) + ' of ' + D.length + ' · use ← →'; $('#dleg').hidden = D[cur].kind !== 'model'; if (cur === P.tasks[3].slide - 1) done(4); }
    var shell = $('.deck-shell'), fsb = $('#fs');
    fsb.addEventListener('click', function () {
      var on = !!document.fullscreenElement;
      try { if (on) document.exitFullscreen(); else if (shell.requestFullscreen) shell.requestFullscreen().then(function () { try { screen.orientation.lock('landscape').catch(function () {}); } catch (e) { /* not supported */ } }).catch(function () { shell.classList.toggle('pseudo-fs'); document.dispatchEvent(new Event('fullscreenchange')); }); else { shell.classList.toggle('pseudo-fs'); document.dispatchEvent(new Event('fullscreenchange')); } } catch (e) { shell.classList.toggle('pseudo-fs'); document.dispatchEvent(new Event('fullscreenchange')); }
    });
    document.addEventListener('fullscreenchange', function () { var on = !!document.fullscreenElement || shell.classList.contains('pseudo-fs'); fsb.setAttribute('aria-pressed', String(on)); fsb.textContent = on ? 'Exit full screen' : 'Full screen ⤢'; setTimeout(fit, 50); });
    $('#prev').addEventListener('click', function () { go(cur - 1); }); $('#next').addEventListener('click', function () { go(cur + 1); });
    $$('.dot').forEach(function (d) { d.addEventListener('click', function () { go(+d.dataset.i); }); });
    document.addEventListener('keydown', function (e) { if (e.target.closest && e.target.closest('input,select,textarea')) return; if (e.key === 'ArrowRight' || e.key === 'PageDown') { go(cur + 1); e.preventDefault(); } if (e.key === 'ArrowLeft' || e.key === 'PageUp') { go(cur - 1); e.preventDefault(); } if (e.key === 'Home') go(0); if (e.key === 'End') go(D.length - 1); });
    window.addEventListener('resize', fit); fit(); go(+(qs.get('s') || 1) - 1);
  };
  function slideBody(s) {
    if (s.kind === 'model') return '<div style="display:flex;gap:60px;align-items:flex-end;flex:1;min-height:0"><p class="big" style="flex:0 0 640px;max-width:none">' + esc(s.big) + '</p><div class="art" style="flex:1;align-self:stretch;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:16px 24px">' + model({ fs: 17, alt: 'Scale model of ' + P.name }).replace('class="guide-model"', 'class="guide-model" style="width:100%;height:auto;max-height:560px"') + '<div style="display:flex;gap:24px;align-items:center;margin-top:12px;width:100%"><div style="width:440px;flex:none">' + Guide.svg('titleblock', { dwg: P.dwg + '-D1', rev: 'B', scale: '1:1 NTS', status: 'PROTOTYPE v2', w: 440 }) + '</div><p class="cap" style="font-size:16px;color:#54493f">FIG. D1 — ' + esc(P.figCap) + ' Rust: ' + esc(P.rustNote) + '</p></div></div></div>';
    if (s.kind === 'facts') return '<p class="big">' + esc(s.big) + '</p>' + factsHTML(s.facts).replace('class="facts"', 'class="facts" style="grid-template-columns:repeat(' + s.facts.length + ',1fr)"');
    if (s.kind === 'list') return '<ol class="big">' + s.items.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ol>';
    if (s.kind === 'ghosts') return '<ol class="big">' + s.items.map(function (x) { return '<li>' + esc(x[0]) + ' <span class="gtag">— ' + esc(x[1]) + '</span></li>'; }).join('') + '</ol>';
    return '<p class="big">' + esc(s.big) + '</p>';
  }
  R.test = function (m) {
    var res = store.get('results') || {};
    m.innerHTML = '<section class="sec" style="padding-top:40px"><div class="wrap" style="max-width:960px"><p class="eyebrow">Test</p><h1>Five tasks, <em>one sitting</em></h1><p class="lead">Start a task, do it on the page it opens, and come back here. A pass is recorded in this tab only; nothing leaves your browser.</p><div style="margin-top:28px">' +
      P.tasks.map(function (t, i) { var n = i + 1, ok = res[n] === 'pass'; return '<div class="task"><span class="no">' + n + '</span><p style="margin:0">' + esc(t.text) + '</p><span class="act" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><span class="res ' + (ok ? 'pass' : 'none') + '">' + (ok ? 'pass' : '— not yet') + '</span><a class="cta ghost" href="' + esc(t.href) + (t.href.indexOf('?') > -1 ? '&' : '?') + 'task=' + n + '">Start task ' + n + '</a></span></div>'; }).join('') +
      '</div><p style="margin-top:24px"><span class="mono" style="font-size:13px">' + Object.keys(res).length + ' of ' + P.tasks.length + ' passed · </span><button type="button" class="cta ghost" id="reset">Reset results</button></p></div></section>';
    $('#reset').addEventListener('click', function () { store.set('results', {}); store.set('task', null); store.set('t5err', null); R.test(m); $('#reset').focus(); });
  };
  R.notfound = function (m) {
    m.innerHTML = '<section class="sec"><div class="wrap" style="max-width:760px"><p class="eyebrow">404</p><h1>This page is <em>not in the model</em></h1><p class="lead">The address does not match any of the six pages.</p><div style="margin:24px 0">' + Guide.svg('ghost', { label: 'Page not found', source: 'no file at this address' }) + '</div><a class="cta" href="index.html">Back to the home page</a></div></section>';
  };

  /* ---------- chrome ---------- */
  var main = $('main');
  (R[page] || R.notfound)(main);
  $$('[data-tb]').forEach(function (el) { el.innerHTML = ''; });
  var btn = $('.menu-btn'), nav = $('#nav');
  if (btn) btn.addEventListener('click', function () { var o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', String(o)); btn.textContent = o ? 'Close' : 'Menu'; });
  taskBanner();
})();
