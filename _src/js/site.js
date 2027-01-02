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

  /* hero model: stills first, live 3D on capable desktops */
  const st = $('.stage');
  if (st) {
    const imgs = Object.fromEntries($$('img[data-view]', st).map(i => [i.dataset.view, i])), cap = $('#layer-text'), btns = $$('.seg button');
    let api = null, view = 'all';
    const load = i => { if (i && i.dataset.src) { i.srcset = i.dataset.srcset; i.src = i.dataset.src; delete i.dataset.src; } return i; };
    const show = v => { const i = load(imgs[v]); const go = () => { if (view === v && !api) Object.values(imgs).forEach(x => x.classList.toggle('on', x === i)); }; i.complete && i.naturalWidth ? go() : i.addEventListener('load', go, { once: true }); };
    btns.forEach(b => b.addEventListener('click', () => {
      view = b.dataset.view; btns.forEach(x => x.setAttribute('aria-pressed', x === b)); cap.textContent = b.dataset.text;
      api ? api.setView(view) : show(view);
    }));
    const live = !calm && matchMedia('(min-width:62rem) and (pointer:fine)').matches && !(navigator.connection && navigator.connection.saveData) && !/HeadlessChrome-nogl/.test(navigator.userAgent);
    const still = () => { if (!api) show(view); };
    if (live) {
      const start = () => import(st.dataset.model).then(m => {
        api = m.mount(st, { zoom: .86, lx: 1.5, ly: 1.2 }); const cv = $('canvas', st);
        api.assemble(); cv.classList.add('on'); Object.values(imgs).forEach(x => x.classList.remove('on')); if (view !== 'all') api.setView(view);
        st.addEventListener('model-lost', () => { api = null; cv.remove(); show(view); });
      }).catch(still);
      const idle = window.requestIdleCallback || (f => setTimeout(f, 200));
      const boot = () => idle(start, { timeout: 1500 });
      d.readyState === 'complete' ? boot() : addEventListener('load', boot);
    } else if (calm) still(); else setTimeout(still, 700);
  }

  /* needs list: the drawing follows the row in focus */
  const nv = $('.needs__view');
  if (nv) $$('.need').forEach((a, n) => { const on = () => { $$('.need').forEach(x => x.classList.toggle('on', x === a)); $$('img', nv).forEach((i, k) => i.classList.toggle('on', k === n)); }; a.addEventListener('pointerenter', e => e.pointerType !== 'touch' && on()); a.addEventListener('focus', on); });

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
