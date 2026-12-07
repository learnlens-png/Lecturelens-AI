(() => {
  let current = 0;
  const panels = [...document.querySelectorAll('.panel')];
  const steps = [...document.querySelectorAll('.step')];
  function show(n) {
    current = Math.max(0, Math.min(3, n));
    panels.forEach((p, i) => p.classList.toggle('hidden', i !== current));
    steps.forEach((s, i) => {
      s.classList.toggle('active', i === current);
      s.setAttribute('aria-current', i === current ? 'step' : 'false');
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  document.querySelectorAll('[data-next]').forEach(b => b.addEventListener('click', () => show(Number(b.dataset.next))));
  document.querySelectorAll('[data-back]').forEach(b => b.addEventListener('click', () => show(Number(b.dataset.back))));
  steps.forEach(s => s.addEventListener('click', () => show(Number(s.dataset.step))));
  document.getElementById('reset').addEventListener('click', () => show(0));
  document.getElementById('finish').addEventListener('click', () => show(0));
})();
