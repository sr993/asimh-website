{
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    const set = (open) => {
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    };
    btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  }

  const pledge = document.querySelector('.pledge');
  if (pledge && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => {
      for (const e of es) if (e.isIntersecting) { pledge.classList.add('is-in'); io.disconnect(); }
    }, { rootMargin: '0px 0px -25% 0px' });
    io.observe(pledge);
  } else if (pledge) pledge.classList.add('is-in');

  const form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let ok = true;
      for (const f of form.querySelectorAll('[required]')) {
        const err = document.getElementById(f.id + '-err');
        const bad = !f.value.trim() || (f.type === 'email' && !/^\S+@\S+\.\S+$/.test(f.value));
        if (err) err.textContent = bad ? (f.type === 'email' ? 'Enter an email address we can reply to.' : 'Please fill this in.') : '';
        f.setAttribute('aria-invalid', String(bad));
        if (bad && ok) { f.focus(); ok = false; }
      }
      if (!ok) return;
      const d = new FormData(form);
      const subject = `[${d.get('topic')}] Message from ${d.get('name')}`;
      const body = `${d.get('message')}\n\n— ${d.get('name')} (${d.get('email')})`;
      location.href = `mailto:asimh0023@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      const note = document.getElementById('form-status');
      if (note) note.textContent = 'Your email app should open with the message ready to send. If it does not, write to asimh0023@gmail.com.';
    });
  }

  const car = document.querySelector('.carousel');
  if (car) {
    const slides = [...car.querySelectorAll('.slide')];
    const dotsEl = document.querySelector('.dots');
    const playBtn = document.querySelector('[data-car=play]');
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    // data-autoplay="off" holds the first slide; remove the attribute to auto-advance again
    let idx = 0, timer = null, userPaused = reduce || car.dataset.autoplay === 'off', hover = false;
    const dots = slides.map((s, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Show event ${i + 1} of ${slides.length}`);
      b.addEventListener('click', () => { go(i); });
      dotsEl && dotsEl.appendChild(b);
      return b;
    });
    const maxLeft = () => car.scrollWidth - car.clientWidth - 2;
    const go = (i) => {
      idx = (i + slides.length) % slides.length;
      const left = Math.min(slides[idx].offsetLeft - car.offsetLeft, maxLeft() + 2);
      car.scrollTo({ left, behavior: reduce ? 'auto' : 'smooth' });
    };
    const sync = () => {
      const x = car.scrollLeft;
      let best = 0, bestD = Infinity;
      slides.forEach((s, i) => { const d = Math.abs(s.offsetLeft - car.offsetLeft - x); if (d < bestD) { bestD = d; best = i; } });
      if (x >= maxLeft()) best = Math.max(best, idx);
      idx = best;
      dots.forEach((d, i) => d.setAttribute('aria-current', String(i === idx)));
    };
    let raf = 0;
    car.addEventListener('scroll', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(sync); }, { passive: true });
    const next = () => { (car.scrollLeft >= maxLeft()) ? go(0) : go(idx + 1); };
    document.querySelector('[data-car=next]')?.addEventListener('click', next);
    document.querySelector('[data-car=prev]')?.addEventListener('click', () => go(idx - 1));
    car.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); next(); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(idx - 1); }
    });
    const tick = () => { if (!userPaused && !hover && !document.hidden) next(); };
    const run = () => { clearInterval(timer); timer = userPaused ? null : setInterval(tick, 6000); };
    const setPaused = (p) => {
      userPaused = p;
      if (playBtn) { playBtn.setAttribute('aria-pressed', String(p)); playBtn.setAttribute('aria-label', p ? 'Play slideshow' : 'Pause slideshow'); }
      run();
    };
    playBtn?.addEventListener('click', () => setPaused(!userPaused));
    const region = car.closest('.wrap');
    region.addEventListener('pointerenter', () => { hover = true; });
    region.addEventListener('pointerleave', () => { hover = false; });
    region.addEventListener('focusin', () => { hover = true; });
    region.addEventListener('focusout', () => { hover = false; });
    setPaused(userPaused);
    sync();
  }

  // event notices disappear once the event is over
  for (const n of document.querySelectorAll('[data-until]')) if (Date.now() > Date.parse(n.dataset.until)) n.hidden = true;

  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
}
