/* NexGen site behaviour. No dependencies; every feature works without it or degrades to plain HTML. */
(() => {
  const d = document, $ = (s, r = d) => r.querySelector(s), $$ = (s, r = d) => [...r.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* menu */
  const bg = $('.burger'), nav = $('.nav');
  if (bg) {
    const set = o => { nav.classList.toggle('is-open', o); bg.setAttribute('aria-expanded', o); $('span', bg).textContent = o ? 'Close' : 'Menu'; d.body.style.overflow = o ? 'hidden' : ''; $$('main,footer').forEach(e => e.inert = o); };
    bg.addEventListener('click', () => set(bg.getAttribute('aria-expanded') !== 'true'));
    d.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('is-open')) { set(false); bg.focus(); } });
    nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
    matchMedia('(min-width:62rem)').addEventListener('change', e => e.matches && set(false));
  }

  /* one switch for everything that loops */
  const root = d.documentElement, films = [], pb = $$('.pause');
  const pause = o => { root.classList.toggle('paused', o); pb.forEach(b => { b.setAttribute('aria-pressed', o); $('span', b).textContent = o ? 'Play motion' : 'Pause motion'; }); films.forEach(f => f()); };
  if (calm) pb.forEach(b => b.hidden = true);
  pb.forEach(b => b.addEventListener('click', () => pause(!root.classList.contains('paused'))));
  const seen = (els, fn, opt) => { if (!els.length) return; const o = new IntersectionObserver(es => es.forEach(e => fn(e.target, e.isIntersecting, o)), opt); els.forEach(x => o.observe(x)); };

  /* brand film: poster first, the clip only when near and only when motion is welcome */
  const lean = navigator.connection && navigator.connection.saveData, wide = matchMedia('(min-width:62rem)').matches;
  if (!calm && !lean) addEventListener('load', () => seen($$('.film'), (f, on) => {
    let v = $('video', f);
    if (on && !v) {
      v = d.createElement('video'); v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.disablePictureInPicture = true; v.tabIndex = -1;
      v.src = `assets/video/${f.dataset.film}${!wide && 'small' in f.dataset ? '-s' : ''}.mp4`;
      v.addEventListener('playing', () => v.classList.add('on'), { once: true }); f.append(v);
      films.push(() => { root.classList.contains('paused') || !f._on ? v.pause() : v.play().catch(() => {}); });
    }
    f._on = on; films.forEach(x => x());
  }, { rootMargin: '120px' }));

  /* service drawings: draw once, then move only while in view */
  seen($$('.art'), (a, on) => { a.classList.toggle('live', on); if (on) a.classList.add('seen'); }, { threshold: .15 });

  /* light follows the pointer across a card */
  $$('.card').forEach(c => c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(); c.style.setProperty('--mx', e.clientX - r.left + 'px'); c.style.setProperty('--my', e.clientY - r.top + 'px'); }));

  /* headings and cards rise once */
  if (calm) $$('.rv').forEach(x => x.classList.add('in')); else seen($$('.rv'), (x, on, o) => { if (on) { x.classList.add('in'); o.unobserve(x); } }, { rootMargin: '0px 0px -8% 0px' });

  /* years count up */
  $$('[data-n]').forEach(x => { if (calm) return; const n = +x.dataset.n, t0 = performance.now() + 500, f = t => { const k = Math.min(1, Math.max(0, (t - t0) / 1300)); x.textContent = Math.round(n * (1 - Math.pow(1 - k, 3))) + '+'; k < 1 && requestAnimationFrame(f); }; requestAnimationFrame(f); });

  /* the gold strip speeds up a little with the scroll */
  const tk = $('.tick__t');
  if (tk && !calm) { let y = scrollY, r = 1, on = false; const an = () => tk.getAnimations()[0], ease = () => { r += (1 - r) * .06; const a = an(); a && a.updatePlaybackRate(r); Math.abs(r - 1) > .02 ? requestAnimationFrame(ease) : on = false; }; addEventListener('scroll', () => { r = Math.min(5, 1 + Math.abs(scrollY - y) * .06); y = scrollY; if (!on) { on = true; requestAnimationFrame(ease); } }, { passive: true }); }

  /* the model builds as the page scrolls: live 3D on capable desktops, stills elsewhere */
  const sc = $('.scene');
  if (sc && !calm) {
    const st = $('.scene__stage', sc), beats = $$('.beats li', sc), imgs = $$('img', st), bar = $('.bar', sc); let api = null, p = 0, cur = -1, want = 0, raf = 0;
    sc.classList.add('run');
    const load = i => { if (i.dataset.src) { i.srcset = i.dataset.srcset; i.src = i.dataset.src; delete i.dataset.src; } };
    const step = n => { if (n === cur) return; cur = n; beats.forEach((b, k) => b.classList.toggle('on', k === n)); if (!api) imgs.forEach((i, k) => i.classList.toggle('on', k === n)); };
    const draw = () => { raf = 0; p += (want - p) * .16; if (Math.abs(want - p) < .0008) p = want; bar.style.setProperty('--p', p); api && api.scrub(p); step(p < .36 ? 0 : p < .62 ? 1 : p < .84 ? 2 : 3); if (p !== want) raf = requestAnimationFrame(draw); };
    const read = () => { const r = sc.getBoundingClientRect(), h = r.height - innerHeight; want = Math.min(1, Math.max(0, (-r.top + innerHeight * .25) / (h + innerHeight * .25))); if (!raf) raf = requestAnimationFrame(draw); };
    addEventListener('scroll', read, { passive: true }); addEventListener('resize', read); read(); step(0);
    const live = wide && matchMedia('(pointer:fine)').matches && !lean;
    seen([sc], (x, on, o) => {
      if (!on) return; o.disconnect(); imgs.forEach(load);
      if (live) import(st.dataset.model).then(m => { api = m.mount(st, { zoom: .84, lx: 1, ly: 1.4 }); const cv = $('canvas', st); cv.classList.add('on'); imgs.forEach(i => i.classList.remove('on')); api.scrub(p); st.addEventListener('model-lost', () => { api = null; cv.remove(); cur = -1; read(); }); }).catch(() => {});
    }, { rootMargin: '900px' });
  }

  /* coordination drawing */
  const cs = $('.coord svg');
  if (cs) {
    const bs = $$('.checks button'), box = $('.coord__draw');
    bs.forEach(b => b.addEventListener('click', () => {
      const off = b.getAttribute('aria-pressed') === 'true', k = off ? null : b.dataset.k;
      bs.forEach(x => x.setAttribute('aria-pressed', x === b && !off)); cs.classList.toggle('dim', !off);
      $$('[data-p]', cs).forEach(e => e.classList.toggle('hit', !!k && e.dataset.p.split(' ').includes(k)));
      if (k && box.scrollWidth > box.clientWidth) box.scrollTo({ left: +b.dataset.x * (box.scrollWidth - box.clientWidth), behavior: calm ? 'auto' : 'smooth' });
    }));
  }

  /* one reveal: model views wipe in once, from the ground line up */
  const w = $$('.wipe');
  if (w.length && !calm && 'IntersectionObserver' in window) {
    const o = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { $$('.wipe', e.target).forEach(x => x.classList.add('in')); o.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });
    const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { $$('img[loading]', e.target).forEach(x => x.loading = 'eager'); near.unobserve(e.target); } }), { rootMargin: '1000px' });
    w.forEach(x => { o.observe(x.parentElement); near.observe(x.parentElement); });
  } else w.forEach(x => x.classList.add('in'));

  /* project filter */
  const fl = $('.filter');
  if (fl) {
    const rows = $$('.index details'), out = $('.count'), bs = $$('button', fl);
    const run = k => { let n = 0; rows.forEach(r => { const ok = k === 'all' || r.dataset.k === k; r.hidden = !ok; if (!ok) r.open = false; n += ok; }); out.textContent = n + (n === 1 ? ' project' : ' projects'); bs.forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k)); };
    fl.addEventListener('click', e => { const b = e.target.closest('button'); b && run(b.dataset.k); }); fl.hidden = false;
  }

  /* capability statement viewer */
  const dl = $('.view');
  if (dl) {
    const bs = $$('.sheets button'), im = $('img', dl), tx = $('p', dl); let n = 0;
    const go = k => { n = (k + bs.length) % bs.length; const b = bs[n]; im.src = b.dataset.full; im.alt = b.dataset.alt; tx.textContent = `Page ${n + 1} of ${bs.length}: ${b.dataset.t}`; };
    bs.forEach((b, k) => b.addEventListener('click', () => { go(k); dl.showModal(); }));
    $('[data-prev]', dl).addEventListener('click', () => go(n - 1)); $('[data-next]', dl).addEventListener('click', () => go(n + 1)); $('[data-close]', dl).addEventListener('click', () => dl.close());
    dl.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(n - 1); if (e.key === 'ArrowRight') go(n + 1); });
    dl.addEventListener('click', e => e.target === dl && dl.close()); dl.addEventListener('close', () => bs[n].focus());
  }

  /* enquiry form. With an endpoint it posts directly; without one it opens the visitor's email app, filled in. */
  const fm = $('#enquiry');
  if (fm) {
    fm.noValidate = true; const q = new URLSearchParams(location.search).get('help'); if (q) { const o = [...fm.help.options].find(x => x.dataset.k === q); if (o) fm.help.value = o.value; }
    const s = $('.status', fm), bt = $('button[type=submit]', fm), label = bt.textContent, box = el => el.closest('.f');
    const bad = el => { const ok = el.checkValidity(); box(el).classList.toggle('bad', !ok); el.setAttribute('aria-invalid', !ok); return !ok; };
    const fields = $$('input,select,textarea', fm).filter(e => e.type !== 'hidden' && e.name !== '_gotcha');
    /* clear an error while typing, not on blur: a message vanishing on blur would move the button under the pointer */
    fields.forEach(e => e.addEventListener('input', () => box(e).classList.contains('bad') && e.checkValidity() && bad(e)));
    const say = (kind, html) => { s.dataset.s = kind; s.innerHTML = html; };
    const text = () => fields.filter(e => e.value.trim()).map(e => `${e.dataset.l}: ${e.value.trim()}`).join('\n');
    fm.addEventListener('submit', async e => {
      e.preventDefault(); const wrong = fields.filter(bad);
      if (wrong.length) { say('bad', `Please check ${wrong.length === 1 ? 'one field' : wrong.length + ' fields'} above.`); wrong[0].focus(); return; }
      const body = text(), sub = `Project enquiry: ${fm.help.value}, ${fm.location.value.trim()}`, mail = `mailto:admin@nexgen-engineering.com.au?subject=${encodeURIComponent(sub)}&body=${encodeURIComponent(body + '\n\n(Attach drawings, survey, soil report or photos here.)')}`;
      const other = `<div class="acts"><a class="btn btn--sm" href="${mail.replace(/&/g, '&amp;').replace(/"/g, '%22')}">Open the email</a><a class="tlink" target="_blank" rel="noopener" href="https://wa.me/61428619259?text=${encodeURIComponent(sub + '\n' + body)}">Send by WhatsApp</a><button class="btn btn--sm btn--line" type="button" data-copy>Copy the details</button></div>`;
      if (fm.dataset.endpoint) {
        bt.disabled = true; bt.textContent = 'Sending';
        try { const r = await fetch(fm.dataset.endpoint, { method: 'POST', body: new FormData(fm), headers: { Accept: 'application/json' } }); if (!r.ok) throw 0; fm.reset(); say('ok', '<strong>Enquiry sent.</strong> We aim to reply within one business day. To add drawings, reply to our email or send them to admin@nexgen-engineering.com.au.'); }
        catch { say('bad', '<strong>The enquiry was not sent.</strong> Your details are still in the form. Send them another way:' + other); }
        bt.disabled = false; bt.textContent = label;
      } else { location.href = mail; say('ok', '<strong>Your email app should now be open with these details filled in.</strong> Attach any drawings, then press send. If nothing opened, use one of these:' + other); }
      const c = $('[data-copy]', s); c && c.addEventListener('click', () => navigator.clipboard.writeText(`To: admin@nexgen-engineering.com.au\n${sub}\n\n${body}`).then(() => c.textContent = 'Copied'));
    });
  }
})();
