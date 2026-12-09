/* Каталог: смена предметных сцен при прокрутке и подсветка текущего бренда.
   Скролл не перехватывается: только наблюдение за тем, какая категория в центре экрана. */
(() => {
  if (!('IntersectionObserver' in window)) return;
  const wide = window.matchMedia('(min-width: 1001px)');

  document.querySelectorAll('.spread').forEach((spread) => {
    const figures = [...spread.querySelectorAll('.stage-frame figure')];
    const cats = [...spread.querySelectorAll('.cat')];
    if (!figures.length || !cats.length) return;
    spread.classList.add('js-stage');
    const show = (index) => {
      figures.forEach((f) => f.classList.toggle('is-active', f.dataset.scene === index));
      cats.forEach((c) => c.classList.toggle('is-active', c.dataset.cat === index));
    };
    show('0');
    const io = new IntersectionObserver((entries) => {
      if (!wide.matches) return;
      entries.forEach((e) => { if (e.isIntersecting) show(e.target.dataset.cat); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    cats.forEach((c) => {
      io.observe(c);
      c.addEventListener('focusin', () => show(c.dataset.cat));
      c.addEventListener('mouseenter', () => { if (wide.matches) show(c.dataset.cat); });
    });
  });

  const links = [...document.querySelectorAll('.brandbar a[data-brand]')];
  if (links.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        links.forEach((a) => {
          const on = a.dataset.brand === e.target.dataset.spread;
          a.classList.toggle('is-current', on);
          if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-50% 0px -49% 0px' });
    document.querySelectorAll('[data-spread]').forEach((s) => io.observe(s));
  }
})();
