/* Lesson overview, shared by every app. Edit 09_tools/lesson_overviews/lesson.js, then run build.py.
   It works the app only through its page: the Play button, preset buttons and inputs. So it needs
   nothing from the app's own script, and it still opens if the 3D library fails to load.
   Each li.step has data-do: things to do in order, separated by ;. #id=value sets an input, and any other
   CSS selector is clicked. */
(function () {
'use strict';
const el = (id) => document.getElementById(id), all = (s) => Array.from(document.querySelectorAll(s));
const ovw = el('ovw'), body = el('ovwBody'), cue = el('startCue'), play = el('playBtn');
const smooth = !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
const query = new URLSearchParams(location.search);
const store = {
  get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } },
  set: (k, v) => { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { /* storage blocked */ } },
};
const HIDE = 'a445-overview-hide:' + ovw.dataset.app;
const steps = all('#ovw li.step'), secs = all('#ovwBody > section[data-nav]');
const L = { step: -1, done: new Set(), waiting: false, scroll: 0, jump: false };
const playing = () => !!play && /pause/i.test(play.textContent);
const pause = () => { if (playing()) play.click(); };

/* ---- opening, closing and the list of sections ---- */
el('ovwNav').innerHTML = secs.map((s) => `<a href="#${s.id}" data-sec="${s.id}">${s.dataset.nav}</a>`).join('');
const links = all('#ovwNav a');
const scrollTo = (node, anim) => { if (node) body.scrollTo({ top: Math.max(0, node.offsetTop - 10), behavior: anim && smooth ? 'smooth' : 'auto' }); };
links.forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); scrollTo(el(a.dataset.sec), true); }));
function spy() {
  let cur = secs[0];
  for (const s of secs) if (s.offsetTop <= body.scrollTop + 60) cur = s;
  if (body.scrollTop > 0 && body.scrollTop + body.clientHeight >= body.scrollHeight - 4) cur = secs[secs.length - 1];
  links.forEach((a) => {
    const on = a.dataset.sec === cur.id;
    if (a.classList.contains('on') !== on) { a.classList.toggle('on', on); if (on) a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
  });
}
body.addEventListener('scroll', spy, { passive: true });
function open() {
  pause();
  const next = steps.findIndex((s, i) => !L.done.has(i));
  steps.forEach((s, i) => { s.classList.toggle('done', L.done.has(i)); s.classList.toggle('next', L.done.size > 0 && i === next); });
  if (!ovw.open) ovw.showModal();
  if (L.jump && next >= 0) scrollTo(steps[next]); else body.scrollTop = L.scroll;
  L.jump = false;
  spy(); tick();
}
ovw.addEventListener('close', () => { L.scroll = body.scrollTop; if (document.activeElement) document.activeElement.blur(); tick(); });
ovw.addEventListener('click', (e) => { if (e.target === ovw) ovw.close(); });
all('#ovw [data-close]').forEach((b) => b.addEventListener('click', () => ovw.close()));
el('lessonBtn').addEventListener('click', open);
el('ovwPrint').addEventListener('click', () => window.print());
el('ovwShow').checked = store.get(HIDE) !== '1';
el('ovwShow').addEventListener('change', (e) => store.set(HIDE, e.target.checked ? null : '1'));
/* O opens and closes the overview. While it is open, the app's own shortcuts stay off. */
window.addEventListener('keydown', (e) => {
  const typing = /^(input|textarea|select)$/i.test(e.target.tagName || '') && e.target.type !== 'checkbox';
  if (e.key.toLowerCase() === 'o' && !typing && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); e.stopPropagation(); if (ovw.open) ovw.close(); else open(); }
  else if (ovw.open) e.stopPropagation();
}, true);

/* ---- key terms: the app's own list, shown again here ---- */
const terms = document.querySelector('.analysis details.terms dl');
if (terms && el('ovwTerms')) el('ovwTerms').appendChild(terms.cloneNode(true));

/* ---- "Check yourself" questions: data-ans is the index of the right option ---- */
all('#ovw .quiz').forEach((q) => {
  const opts = Array.from(q.querySelectorAll('.opt')), ans = +q.dataset.ans, why = q.querySelector('.why');
  opts.forEach((o, i) => o.addEventListener('click', () => {
    opts.forEach((p, j) => { p.classList.toggle('right', j === ans); p.classList.toggle('wrong', j === i && i !== ans); p.disabled = true; });
    why.querySelector('.verdict').textContent = i === ans ? 'Right. ' : 'Not quite. ';
    why.hidden = false;
  }));
});

/* ---- "Try this" steps ---- */
const watch = document.createElement('div');
watch.className = 'lessonwatch'; watch.hidden = true;
const card = document.querySelector('.analysis .group');
if (card) { const h = card.querySelector('h2'); if (h && h.parentNode === card) h.after(watch); else card.prepend(watch); }
let loading = false;
function load(i) {
  const d = steps[i].dataset;
  loading = true;
  (d.do || '').split(';').map((x) => x.trim()).filter(Boolean).forEach((x) => {
    const m = /^(#[\w-]+)=(.*)$/.exec(x), n = document.querySelector(m ? m[1] : x);
    if (!n) { console.warn('Lesson step: nothing matches ' + x); return; }
    if (!m) { n.click(); return; }
    if (n.type === 'checkbox') { if (n.checked !== (m[2] === '1')) n.click(); return; }
    n.value = m[2];
    n.dispatchEvent(new Event('input', { bubbles: true })); n.dispatchEvent(new Event('change', { bubbles: true }));
  });
  loading = false;
  pause();
  L.step = i; L.done.add(i); L.jump = true; L.waiting = true;
  if (ovw.open) ovw.close();
  tick();
}
steps.forEach((s, i) => s.querySelector('.load').addEventListener('click', () => load(i)));
/* choosing a preset by hand leaves the lesson path */
document.addEventListener('click', (e) => { if (!loading && e.isTrusted && e.target.closest('.controls [data-preset], .controls [data-spin], .controls [data-moi], .controls [data-sensor]')) { L.step = -1; L.waiting = false; tick(); } });
el('cuePlay').addEventListener('click', () => { if (!playing()) play.click(); });
el('cueOvw').addEventListener('click', open);
let shown = '';
function tick() {
  if (playing()) L.waiting = false;
  cue.hidden = !L.waiting || ovw.open;
  const key = L.step + '|' + L.waiting;
  if (key === shown) return;
  shown = key;
  const s = steps[L.step], html = (c) => { const n = s && s.querySelector(c); return n ? n.innerHTML : ''; };
  el('cueLbl').textContent = s ? 'Step ' + (L.step + 1) + ' · Predict' : 'Ready';
  el('cueQ').innerHTML = s ? html('.predict .q') : 'The simulation is paused at the start.';
  watch.hidden = !s;
  if (s) {
    watch.innerHTML = `<span class="lo-lbl">Step ${L.step + 1} · ${L.waiting ? 'Predict' : 'What to look for'}</span>${html(L.waiting ? '.predict .q' : '.watch')}<br><button type="button" class="linkbtn">${L.done.size < steps.length ? 'Next step' : 'Lesson overview'}</button>`;
    watch.querySelector('button').addEventListener('click', open);
  }
}
setInterval(tick, 150);

/* ?overview=0 opens the app without the overview; ?step=2 opens it at step 2, paused */
const first = +query.get('step');
if (first >= 1 && first <= steps.length) load(first - 1);
else if (query.get('overview') !== '0' && store.get(HIDE) !== '1') { if (playing()) L.waiting = true; open(); }
})();
