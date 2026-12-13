// Home opening (spec stage 3, plan E). The registered business description shrinks to grey lines,
// the four phrases that name the businesses fold into ember squares, the squares scatter, a small
// drawing appears in each, and they stay as links.
//
// The real sentence stays in the HTML (h1) for screen readers and search engines; the motion runs on an
// aria-hidden copy. <head> has already chosen ember-play (visitor came from outside the site) or
// ember-final (inside the site, or reduced motion). Nothing is stored on the device. A click, key,
// wheel, touch or scroll jumps to the last state. Plays once, then stops.
(() => {
  const root = document.documentElement;
  const h1 = document.querySelector('h1.gewerbe');
  const field = document.querySelector('.ember__field');
  if (!h1 || !field) return;
  const items = [...field.querySelectorAll('.ember__item')];
  const EASE = 'cubic-bezier(.16, 1, .3, 1)';
  const strokesOf = (item) => item.querySelectorAll('.ember__icon path, .ember__icon rect:not(.ember__playhead)');

  // draw one square's picture; returns its animations
  function drawIcon(item, delay, fill) {
    const out = [];
    strokesOf(item).forEach((s, i) => out.push(s.animate(
      [{ strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDasharray: 1, strokeDashoffset: 0 }],
      { duration: 650, delay: delay + i * 35, easing: EASE, fill })));
    item.querySelectorAll('.ember__dot').forEach((d, i) => out.push(d.animate(
      [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: delay + 350 + i * 60, fill })));
    const head = item.querySelector('.ember__playhead');
    if (head) out.push(head.animate(
      [{ opacity: 0, transform: 'translateX(0)' }, { opacity: 1, transform: 'translateX(0)', offset: .1 },
       { opacity: 1, transform: 'translateX(58px)', offset: .85 }, { opacity: 0, transform: 'translateX(58px)' }],
      { duration: 1000, delay: delay + 450, easing: 'linear', fill }));
    return out;
  }

  // last state: the picture moves once more when the pointer arrives
  function hover() {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    items.forEach((item) => {
      let busy = false;
      item.querySelector('a').addEventListener('mouseenter', () => {
        if (busy) return;
        busy = true;
        Promise.all(drawIcon(item, 0, 'backwards').map((a) => a.finished)).finally(() => { busy = false; });
      });
    });
  }

  if (!root.classList.contains('ember-play')) { hover(); return; }

  const start = () => {
    // the copy of the sentence, word by word (split on spaces, so ä, ö, ü and ß stay inside their word)
    const copy = document.createElement('p');
    copy.className = 'prompt__line gewerbe ember__text';
    copy.setAttribute('aria-hidden', 'true');
    copy.lang = 'de';
    const words = [];
    const word = (text, service) => {
      const w = document.createElement('span');
      w.className = 'ember__w';
      const b = document.createElement('b');
      b.textContent = text;
      w.append(b, document.createElement('i'));
      if (service) w.dataset.service = service;
      words.push(w);
      return w;
    };
    h1.childNodes.forEach((node) => {
      const service = node.nodeType === 1 ? node.dataset.service : null;
      node.textContent.split(/(\s+)/).forEach((part) => {
        if (!part) return;
        copy.append(/^\s+$/.test(part) ? document.createTextNode(part) : word(part, service));
      });
    });
    h1.after(copy);
    h1.style.opacity = '0';

    const READ = 2000, STEP = 30;
    const anims = [];
    words.forEach((w, i) => {
      const t = READ + i * STEP;
      const [b, line] = w.children;
      if (w.dataset.service) {
        anims.push(b.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, delay: t, fill: 'both' }));
      } else {
        anims.push(b.animate([{ opacity: 1, transform: 'scaleY(1)' }, { opacity: 0, transform: 'scaleY(.15)' }],
          { duration: 260, delay: t, easing: 'ease-in', fill: 'both' }));
        anims.push(line.animate([{ opacity: 0, transform: 'scaleX(0)' }, { opacity: 1, transform: 'scaleX(1)' }],
          { duration: 280, delay: t + 80, easing: EASE, fill: 'both' }));
      }
    });
    const LINES_END = READ + words.length * STEP + 360;
    anims.push(copy.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 500, delay: LINES_END, fill: 'both' }));

    // each phrase becomes its square where it stands, then the square flies to its place in the field
    const SCATTER = LINES_END + 100, GROW = SCATTER + 900, T = GROW + 380;
    items.forEach((item, n) => {
      const sq = item.querySelector('.ember__sq');
      const label = item.querySelector('.ember__label');
      const own = words.filter((w) => w.dataset.service === item.dataset.service);
      const first = words.indexOf(own[0]);
      const rects = own.map((w) => w.getBoundingClientRect());
      // the middle of the phrase's first line (a phrase can wrap)
      const line1 = rects.filter((r) => r.top - rects[0].top < 4);
      const cx = (Math.min(...line1.map((r) => r.left)) + Math.max(...line1.map((r) => r.right))) / 2;
      const cy = (rects[0].top + rects[0].bottom) / 2;
      const box = sq.getBoundingClientRect();
      const dx = cx - (box.left + box.width / 2), dy = cy - (box.top + box.height / 2);
      const s0 = Math.max(.12, ((rects[0].bottom - rects[0].top) * .7) / box.width);
      const at = `translate(${dx}px, ${dy}px) scale(${s0})`;
      const tA = READ + first * STEP;
      anims.push(sq.animate([
        { offset: 0, opacity: 0, transform: at },
        { offset: tA / T, opacity: 0, transform: at },
        { offset: (tA + 220) / T, opacity: 1, transform: at },
        { offset: SCATTER / T, opacity: 1, transform: at, easing: 'cubic-bezier(.2, .7, .2, 1)' },
        { offset: GROW / T, opacity: 1, transform: 'translate(0, 0) scale(.62)', easing: EASE },
        { offset: 1, opacity: 1, transform: 'none' },
      ], { duration: T, fill: 'both' }));
      const ICON = T - 100 + n * 120;
      anims.push(...drawIcon(item, ICON, 'both'));
      anims.push(label.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }],
        { duration: 500, delay: ICON + 300, easing: EASE, fill: 'both' }));
    });

    // the last state takes over from CSS; skipping lands in the same place
    let done = false;
    const skipEvents = ['pointerdown', 'keydown', 'wheel', 'touchstart', 'scroll', 'resize'];
    const finish = () => {
      if (done) return;
      done = true;
      skipEvents.forEach((ev) => removeEventListener(ev, finish));
      anims.forEach((a) => a.cancel());
      copy.remove();
      h1.style.opacity = '';
      root.classList.replace('ember-play', 'ember-final');
      hover();
    };
    skipEvents.forEach((ev) => addEventListener(ev, finish, { passive: true }));
    Promise.all(anims.map((a) => a.finished)).then(finish, () => {});
  };

  (document.fonts ? document.fonts.ready : Promise.resolve()).then(start);
})();
