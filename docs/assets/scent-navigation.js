// Scripted decisions, with the same captions in the print and no-script lesson.
(() => {
  const player = document.querySelector('.atlas-player');
  const sequences = document.getElementById('atlas-sequences');
  const select = player.querySelector('#atlas-choice');
  const steps = player.querySelector('#atlas-steps');
  const route = player.querySelector('#atlas-route');
  const hits = player.querySelector('#atlas-hits');
  const robot = player.querySelector('#atlas-robot');
  const play = player.querySelector('#atlas-play');
  const slider = player.querySelector('#atlas-time');
  const comment = player.querySelector('#atlas-comment');
  const plume = player.querySelector('#atlas-plume');
  let phases, current, position, animation;

  function draw(parent, tag, attributes) {
    const shape = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [key, value] of Object.entries(attributes)) shape.setAttribute(key, value);
    parent.append(shape);
    return shape;
  }

  // Scripted puffs travel downwind, spreading laterally as they go.
  // Use the slider position so stepping backwards reproduces the same view.
  const puffs = Array.from({ length: 80 }, (_, i) => ({
    shape: draw(plume, 'ellipse', {
      rx: 36, ry: 14 + i % 12, opacity: 0.1 + 0.6 * Math.pow(Math.cos(0.27 * i), 2)
    }),
    offset: 38 * Math.sin(i * 0.22) + 27 * Math.cos(i * 2.3)
  }));
  function drift(wall) {
    puffs.forEach(({shape, offset}, i) => {
      const x = 55 + (i * 7.5 + position * 95) % 600;
      const spread = Math.min(1, (x - 55) / 170);
      const bend = wall ? 118 * Math.exp(-Math.pow((x - 291) / 89, 2)) : 0;
      const width = spread * (1 - bend / 150);
      const y = 154 - bend + width * offset;
      shape.setAttribute('transform', 'translate(' + x + ' ' + y + ') scale(' + (0.22 + 0.78 * width) + ')');
    });
  }

  // One slider unit per decision. The end of a step belongs to that step
  // so a student can see its whole path before advancing to the next one.
  function show(value) {
    position = Math.min(phases.length, value);
    slider.value = position;
    drift(select.value === 'wall');
    const index = Math.max(0, Math.ceil(position) - 1);
    const phase = phases[index];
    const travelled = phase.length * (position - index);
    const point = phase.path.getPointAtLength(travelled);
    const ahead = phase.path.getPointAtLength(Math.min(travelled + 1, phase.length));
    const behind = phase.path.getPointAtLength(Math.max(0, travelled - 1));
    const angle = Math.atan2(ahead.y - behind.y, ahead.x - behind.x) * 180 / Math.PI;
    robot.setAttribute('transform', 'translate(' + point.x + ' ' + point.y + ') rotate(' + angle + ')');
    phase.path.style.strokeDashoffset = phase.length - travelled;
    for (const mark of hits.children) mark.style.visibility = Number(mark.dataset.at) <= position ? 'visible' : 'hidden';

    if (index === current) return;
    current = index;
    phases.forEach((item, i) => {
      item.button.setAttribute('aria-pressed', i === index);
      item.path.style.visibility = i <= index ? 'visible' : 'hidden';
      if (i < index) item.path.style.strokeDashoffset = 0;
    });
    if (select.value === 'infotaxis') {
      player.querySelector('#atlas-upper').style.opacity = [1, 0.4, 0.4, 0.12][index];
      player.querySelector('#atlas-lower').style.opacity = [0.55, 0.8, 0.8, 1][index];
    }
    slider.setAttribute('aria-valuetext', phase.button.textContent);
    comment.textContent = phase.action;
  }

  function pause() {
    cancelAnimationFrame(animation);
    animation = null;
    play.textContent = 'Play';
  }

  function choose() {
    pause();
    current = -1;
    const id = select.value;
    const example = sequences.querySelector('[data-example="' + id + '"]');
    player.querySelector('#atlas-question').textContent = example.querySelector('p').textContent;
    player.querySelectorAll('[data-scene]').forEach(group => {
      group.style.display = group.dataset.scene === id ? '' : 'none';
    });
    steps.replaceChildren();
    route.replaceChildren();
    hits.replaceChildren();
    phases = Array.from(example.querySelectorAll('li'), (item, index) => {
      const signal = item.querySelector('em').textContent;
      const button = document.createElement('button');
      button.type = 'button';
      button.dataset.signal = signal;
      button.append((index + 1) + '. ' + item.querySelector('strong').textContent + ' ', item.querySelector('em').cloneNode(true));
      button.addEventListener('click', () => { pause(); show(index + 1); });
      steps.append(button);
      const path = draw(route, 'path', { d: item.dataset.path, 'data-signal': signal });
      const length = path.getTotalLength();
      path.style.strokeDasharray = length;
      if (id === 'oio' && signal === 'Contact') {
        for (let fraction = 0.15; fraction < 1; fraction += 0.32) {
          const point = path.getPointAtLength(length * fraction);
          draw(hits, 'circle', { cx: point.x, cy: point.y, r: 5, 'data-at': index + fraction });
        }
      }
      return { path, length, button, action: item.querySelector('span').textContent };
    });
    slider.max = phases.length;
    show(phases.length);
  }

  play.addEventListener('click', () => {
    if (animation != null) return pause();
    if (position === phases.length) show(0);
    play.textContent = 'Pause';
    const start = performance.now() - position * 3200;
    function tick(now) {
      show(Math.max(0, (now - start) / 3200));
      if (position === phases.length) pause();
      else animation = requestAnimationFrame(tick);
    }
    animation = requestAnimationFrame(tick);
  });
  slider.addEventListener('input', () => { pause(); show(slider.valueAsNumber); });
  select.addEventListener('change', choose);
  document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });
  player.hidden = false;
  choose();
  sequences.hidden = true;
})();
