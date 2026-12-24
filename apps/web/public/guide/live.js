/* guide-ux live adapter: First-Principles Signal OS course atlas. Same order as apps/web/src/api.ts: live API, then the static bundle. */
window.LIVE = (function () {
  'use strict';
  var API = '/api/v1';
  function get(path) { return fetch(path).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status + ' from ' + path); return r.json(); }); }
  function rows(c) {
    var by = {};
    (c.courses || []).forEach(function (x) { var d = by[x.domain] = by[x.domain] || [0, 0, 0, 0]; d[0]++; d[1] += x.mml_count || 0; d[2] += x.survey_count || 0; d[3] += x.lab_count || 0; });
    return Object.keys(by).sort(function (a, b) { return by[b][0] - by[a][0]; }).map(function (k) { return [k].concat(by[k].map(String)); });
  }
  var src = 'GET /api/v1/courses';
  return {
    get source() { return src; },
    get caption() { return 'Course atlas by domain · ' + src; },
    rowsNote: 'Summed by domain from the course catalogue. Course names are left out on this screen.',
    load: function () {
      return get(API + '/courses').then(function (c) { src = 'GET /api/v1/courses (live API)'; return rows(c); }, function () {
        return get('../static-bundle.json').then(function (b) { src = 'static-bundle.json (the live API was not reachable)'; return rows(b.courses || {}); },
          function () { throw new Error('Neither live API nor static-bundle.json available'); });
      });
    },
    submit: function (v) {
      var d = { Accept: 'accept', Revise: 'revise', Reject: 'reject' }[v.verdict];
      return fetch(API + '/reviews', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ signal_id: v.sig, decision: d, note: v.note }) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (r.status === 404 || r.status === 405 || r.status === 501) throw new Error('This copy is served without the API (a static host answered HTTP ' + r.status + '). Run services/api to record reviews. Nothing was recorded.'); if (!r.ok) throw new Error((j && typeof j.detail === 'string' ? j.detail : '') || ('HTTP ' + r.status + ' from /api/v1/reviews')); return 'Recorded on the server: ' + v.verdict + ' for ' + v.sig + '.'; }); },
          function () { throw new Error('The review API is not reachable from here (the static site has no backend). Nothing was recorded.'); });
    }
  };
})();
