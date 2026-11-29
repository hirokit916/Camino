/* Camino English — header menu and the counseling form
   (email confirmation, plan from ?plan=, weekday date picker, Formspree). */
(function () {
  var top = document.querySelector('.top');
  if (top) {
    var onScroll = function () { top.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  var menu = document.querySelector('.menu'), nav = document.getElementById('nav');
  if (menu && nav) {
    var set = function (open) {
      nav.classList.toggle('open', open);
      menu.setAttribute('aria-expanded', open ? 'true' : 'false');
      menu.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
      document.body.style.overflow = open ? 'hidden' : '';
    };
    menu.addEventListener('click', function () { set(menu.getAttribute('aria-expanded') !== 'true'); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
    var wide = window.matchMedia('(min-width: 901px)');
    var reset = function () { if (wide.matches) set(false); };
    if (wide.addEventListener) wide.addEventListener('change', reset); else wide.addListener(reset);
  }
})();

(function () {
  var form = document.getElementById('enquiry');
  if (!form) return;
  var ENDPOINT = 'https://formspree.io/f/meaqnzaq';
  var MAIL = 'hirokit916@gmail.com';
  var $ = function (id) { return document.getElementById(id); };
  var val = function (id) { var el = $(id); return el ? el.value.trim() : ''; };
  var W = ['日', '月', '火', '水', '木', '金', '土'];

  function flag(el, bad) { if (el) el.classList.toggle('is-err', !!bad); return !bad; }

  /* ---------- email + confirmation ---------- */
  var e1 = $('f-email'), e2 = $('f-email2');
  ['paste', 'drop'].forEach(function (t) { e2.addEventListener(t, function (ev) { ev.preventDefault(); }); });
  function emailOk() { return e1.value.trim() !== '' && e1.checkValidity(); }
  function liveMatch() {
    var a = e1.value.trim(), b = e2.value.trim();
    // while the second field is still being typed and matches so far, stay quiet
    var typing = document.activeElement === e2 && a.indexOf(b) === 0;
    flag($('fld-email2'), b !== '' && a !== b && !typing);
  }
  e1.addEventListener('input', function () { if ($('fld-email').classList.contains('is-err')) flag($('fld-email'), !emailOk()); liveMatch(); });
  e1.addEventListener('blur', function () { if (e1.value.trim()) flag($('fld-email'), !emailOk()); });
  e2.addEventListener('input', liveMatch);
  e2.addEventListener('blur', liveMatch);
  $('f-name').addEventListener('input', function () { if (val('f-name')) flag($('fld-name'), false); });
  $('f-agree').addEventListener('change', function () { if (this.checked) flag($('fld-agree'), false); });

  /* ---------- plan chosen on the price page (?plan=) ---------- */
  var picked = $('f-picked');
  function showPicked(r) {
    if (!r || r.dataset.key === 'undecided') { picked.hidden = true; return; }
    picked.innerHTML = '<span>お申し込み中のプラン</span><b>' + r.value + '</b><small>' + r.dataset.price + '</small>';
    picked.hidden = false;
  }
  var q = new URLSearchParams(location.search).get('plan');
  if (q) {
    var r0 = form.querySelector('input[name=plan][data-key="' + q + '"]');
    if (r0) { r0.checked = true; showPicked(r0); }
  }
  form.querySelectorAll('input[name=plan]').forEach(function (r) {
    r.addEventListener('change', function () { if (q) showPicked(r); });
  });

  /* ---------- date picker: weekdays only, no Japanese holidays or year-end break ---------- */
  var HOLI = {};
  ['2026-12-29', '2026-12-30', '2026-12-31', '2027-01-01', '2027-01-02', '2027-01-03', '2027-01-11', '2027-02-11',
   '2027-02-23', '2027-03-22', '2027-04-29', '2027-05-03', '2027-05-04', '2027-05-05', '2027-07-19', '2027-08-11',
   '2027-09-20', '2027-09-23', '2027-10-11', '2027-11-03', '2027-11-23', '2027-12-29', '2027-12-30', '2027-12-31']
    .forEach(function (k) { HOLI[k] = 1; });
  var MIN_DAYS = 3, MAX_DAYS = 60;
  var today = new Date(); today.setHours(0, 0, 0, 0);
  var minD = new Date(today); minD.setDate(today.getDate() + MIN_DAYS);
  var maxD = new Date(today); maxD.setDate(today.getDate() + MAX_DAYS);
  function key(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function closed(d) { var w = d.getDay(); return w === 0 || w === 6 || HOLI[key(d)] || d < minD || d > maxD; }
  function label(d) {
    return (d.getFullYear() !== today.getFullYear() ? d.getFullYear() + '年' : '') + (d.getMonth() + 1) + '月' + d.getDate() + '日（' + W[d.getDay()] + '）';
  }
  var first = new Date(minD); while (closed(first) && first <= maxD) first.setDate(first.getDate() + 1);

  var pickers = [].slice.call(form.querySelectorAll('.dp'));
  var pop = document.createElement('div');
  pop.className = 'dp-pop'; pop.hidden = true;
  pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', '日付を選ぶ');
  document.body.appendChild(pop);
  var cur = null, view = null;

  function refresh(p) {
    var b = p.querySelector('.dp-btn');
    p.querySelector('.dp-label').textContent = p._date ? label(p._date) : '日付を選ぶ';
    b.classList.toggle('dp-empty', !p._date);
  }
  function render() {
    var y = view.getFullYear(), m = view.getMonth();
    var start = new Date(y, m, 1).getDay(), days = new Date(y, m + 1, 0).getDate();
    var canPrev = new Date(y, m, 1) > new Date(minD.getFullYear(), minD.getMonth(), 1);
    var canNext = new Date(y, m, 1) < new Date(maxD.getFullYear(), maxD.getMonth(), 1);
    var sel = cur && cur._date ? key(cur._date) : '';
    var h = '<div class="dp-head"><button type="button" class="dp-nav" data-nav="-1"' + (canPrev ? '' : ' disabled') + ' aria-label="前の月">‹</button>' +
      '<div class="dp-title">' + y + '年' + (m + 1) + '月</div>' +
      '<button type="button" class="dp-nav" data-nav="1"' + (canNext ? '' : ' disabled') + ' aria-label="次の月">›</button></div><div class="dp-grid">';
    W.forEach(function (w, i) { h += '<div class="dp-wd' + (i === 0 ? ' sun' : i === 6 ? ' sat' : '') + '">' + w + '</div>'; });
    for (var b = 0; b < start; b++) h += '<div></div>';
    for (var d = 1; d <= days; d++) {
      var dt = new Date(y, m, d), k = key(dt);
      h += '<button type="button" class="dp-day' + (k === sel ? ' sel' : '') + '" data-d="' + k + '"' + (closed(dt) ? ' disabled' : '') +
        ' aria-label="' + label(dt) + '">' + d + '</button>';
    }
    h += '</div><p class="dp-foot">平日のみ選べます（土日・祝日、年末年始を除く）</p>';
    if (cur && cur._date) h += '<button type="button" class="dp-clear">選択を解除</button>';
    pop.innerHTML = h;
  }
  function place() {
    var r = cur.querySelector('.dp-btn').getBoundingClientRect(), w = pop.offsetWidth;
    var left = Math.max(8, Math.min(r.left, document.documentElement.clientWidth - w - 8));
    pop.style.left = (left + window.scrollX) + 'px';
    pop.style.top = (r.bottom + window.scrollY + 6) + 'px';
  }
  function open(p) {
    cur = p; var d = p._date || first;
    view = new Date(d.getFullYear(), d.getMonth(), 1);
    render(); pop.hidden = false; place();
    var f = pop.querySelector('.dp-day.sel') || pop.querySelector('.dp-day:not([disabled])');
    if (f) f.focus({ preventScroll: true });
  }
  function close(back) { var c = cur; pop.hidden = true; cur = null; if (back && c) c.querySelector('.dp-btn').focus(); }
  pickers.forEach(function (p) {
    refresh(p);
    p.querySelector('.dp-btn').addEventListener('click', function (e) {
      e.stopPropagation();
      if (cur === p) { close(); return; }
      open(p);
    });
  });
  pop.addEventListener('click', function (e) {
    e.stopPropagation();
    var nav = e.target.closest('.dp-nav'), day = e.target.closest('.dp-day'), clr = e.target.closest('.dp-clear');
    if (nav && !nav.disabled) { view = new Date(view.getFullYear(), view.getMonth() + (+nav.dataset.nav), 1); render(); return; }
    if (day && !day.disabled) {
      var a = day.dataset.d.split('-'), d = new Date(+a[0], +a[1] - 1, +a[2]);
      cur._date = d;
      cur.querySelector('input[type=hidden]').value = day.dataset.d + '（' + W[d.getDay()] + '）';
      refresh(cur);
      var s = cur.closest('.slot'); if (s && s.classList.contains('is-err') && s.querySelector('select').value) flag(s, false);
      close(true); return;
    }
    if (clr) { cur._date = null; cur.querySelector('input[type=hidden]').value = ''; refresh(cur); close(true); }
  });
  document.addEventListener('click', function () { if (cur) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && cur) close(true); });
  window.addEventListener('resize', function () { if (cur) place(); });
  // selects still showing their placeholder option look like placeholders
  form.querySelectorAll('.slot select, #f-level').forEach(function (s) {
    var mark = function () { s.classList.toggle('empty', !s.value); };
    s.addEventListener('change', mark); mark();
  });
  form.querySelectorAll('.slot select').forEach(function (s) {
    s.addEventListener('change', function () {
      var slot = s.closest('.slot');
      if (slot.classList.contains('is-err') && s.value && slot.querySelector('input[type=hidden]').value) flag(slot, false);
    });
  });

  /* ---------- submit ---------- */
  function slotText(n) {
    var d = val('f-d' + n), t = val('f-t' + n);
    return d || t ? (d || '日付未定') + ' ' + (t || '時間帯未定') : '—';
  }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var bad = [];
    if (!flag($('fld-name'), !val('f-name'))) bad.push($('f-name'));
    if (!flag($('fld-email'), !emailOk())) bad.push(e1);
    if (!flag($('fld-email2'), e2.value.trim() !== e1.value.trim() || !e2.value.trim())) bad.push(e2);
    if (!flag($('slot1'), !val('f-d1') || !val('f-t1'))) bad.push($('slot1').querySelector(val('f-d1') ? 'select' : '.dp-btn'));
    [2, 3].forEach(function (n) {
      var half = !!val('f-d' + n) !== !!val('f-t' + n);
      if (!flag($('slot' + n), half)) bad.push($('slot' + n).querySelector(val('f-d' + n) ? 'select' : '.dp-btn'));
    });
    if (!flag($('fld-agree'), !$('f-agree').checked)) bad.push($('f-agree'));
    if (bad.length) { bad[0].focus(); bad[0].scrollIntoView({ block: 'center', behavior: 'smooth' }); return; }

    var plan = form.querySelector('input[name=plan]:checked');
    var topics = [].map.call(form.querySelectorAll('input[name=topic]:checked'), function (c) { return c.value; });
    var rows = [
      ['お名前', val('f-name')],
      ['email', val('f-email')],
      ['お住まいの国・地域', val('f-where') || '—'],
      ['ご希望のプラン', plan ? plan.value : '—'],
      ['ご相談したいテーマ', topics.join('、') || '—'],
      ['現在の英語の状況', val('f-level') || '—'],
      ['英語を使いたい場面・現在のお悩み', val('f-msg') || '—'],
      ['第1希望', slotText(1)],
      ['第2希望', slotText(2)],
      ['第3希望', slotText(3)],
      ['日時についてのご要望', val('f-when') || '—'],
      ['使用するツール', val('f-tool') || 'どちらでもよい']
    ];
    var subject = '[Camino English] 無料カウンセリングのお申し込み';
    var btn = form.querySelector('button[type=submit]'), label = btn.textContent;
    btn.disabled = true; btn.textContent = '送信しています…';
    var fd = new FormData();
    rows.forEach(function (r) { fd.append(r[0], r[1]); });
    fd.append('_subject', subject);
    fetch(ENDPOINT, { method: 'POST', headers: { Accept: 'application/json' }, body: fd })
      .then(function (res) {
        if (!res.ok) throw new Error('send');
        form.hidden = true;
        var done = $('form-done'); done.hidden = false;
        done.scrollIntoView({ block: 'center', behavior: 'smooth' });
        done.focus({ preventScroll: true });
      })
      .catch(function () {
        btn.disabled = false; btn.textContent = label;
        var body = rows.map(function (r) { return r[0] + '：' + r[1]; }).join('\n');
        location.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      });
  });
})();
