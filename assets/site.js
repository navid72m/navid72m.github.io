const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const caption = document.querySelector('.map output');
for (const link of document.querySelectorAll('.plot a')) {
  const arcs = document.querySelectorAll('[data-pair~="' + link.hash.slice(1) + '"]');
  const show = () => {
    caption.textContent = link.dataset.caption;
    arcs.forEach(arc => arc.classList.add('active'));
  };
  const reset = () => {
    caption.textContent = 'Explore the terrain';
    arcs.forEach(arc => arc.classList.remove('active'));
  };
  link.addEventListener('pointerenter', show);
  link.addEventListener('focus', show);
  link.addEventListener('pointerleave', reset);
  link.addEventListener('blur', reset);
}

const waveform = document.querySelector('.audio svg');
for (let i = 0; i < 110; i++) {
  const bar = document.createElementNS(waveform.namespaceURI, 'path');
  const amplitude = 2 + 51 * Math.sin(i / 11) ** 2 * (0.6 + 0.4 * Math.cos(i * 5));
  bar.setAttribute('d', 'M' + (i*4+2) + ' ' + (60-amplitude) + 'v' + amplitude*2);
  bar.style.setProperty('--delay', i*20+'ms');
  waveform.append(bar);
}

const observer = new IntersectionObserver(entries => {
  for (const entry of entries) {
    if (entry.isIntersecting) {
      entry.target.classList.add('run');
      observer.unobserve(entry.target);
    }
  }
}, {threshold: 0.55});
for (const panel of document.querySelectorAll('.trace,.audio')) {
  const button = panel.querySelector('button');
  button.hidden = reduced.matches;
  reduced.addEventListener('change', () => { button.hidden = reduced.matches; });
  button.onclick = () => {
    panel.classList.remove('run');
    void panel.offsetWidth;
    panel.classList.add('run');
  };
  observer.observe(panel);
}

const choices = document.querySelector('.choices');
choices.hidden = false;
const route = document.querySelector('.route');
const explanation = document.querySelector('.retrieval output');
const paths = [
  [route.textContent, explanation.textContent],
  ['Split → Search each → Rerank → Synthesize', 'For a comparison, retrieve evidence for both subjects and rescore the merged candidates before answering.']
];
Array.from(choices.children).forEach((button,index) => {
  button.onclick = () => {
    for (const item of choices.children) item.setAttribute('aria-pressed', item === button);
    [route.textContent, explanation.textContent] = paths[index];
    if (!reduced.matches) route.animate([{opacity:0.35,transform:'translateX(-8px)'},{}],320);
  };
});
