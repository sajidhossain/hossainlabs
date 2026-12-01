{
  // Mobile menu
  const btn = document.querySelector('.menu');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', e => { if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
  }

  // Copy buttons on code blocks
  document.querySelectorAll('.code .copy').forEach(b => {
    b.addEventListener('click', async () => {
      const code = b.closest('.code').querySelector('code').innerText;
      try { await navigator.clipboard.writeText(code); b.textContent = 'Copied'; }
      catch (e) { b.textContent = 'Press Ctrl+C'; const r = document.createRange(); r.selectNodeContents(b.closest('.code').querySelector('code')); const s = getSelection(); s.removeAllRanges(); s.addRange(r); }
      setTimeout(() => { b.textContent = 'Copy'; }, 1800);
    });
  });

  // Table of contents highlight
  const tocLinks = [...document.querySelectorAll('.toc a')];
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const map = new Map(tocLinks.map(a => [decodeURIComponent(a.hash.slice(1)), a]));
    const tocObserver = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (en.isIntersecting) { tocLinks.forEach(a => a.classList.remove('on')); const a = map.get(en.target.id); if (a) a.classList.add('on'); }
      });
    }, { rootMargin: '-90px 0px -70% 0px' });
    map.forEach((a, id) => { const h = document.getElementById(id); if (h) tocObserver.observe(h); });
  }

  // Blog search and topic filter
  const list = document.getElementById('posts');
  if (list) {
    const input = document.getElementById('q');
    const rows = [...list.querySelectorAll('li')];
    const btns = [...document.querySelectorAll('.filters button')];
    const count = document.getElementById('count');
    const empty = document.getElementById('empty');
    let topic = '';
    const apply = () => {
      const q = (input.value || '').trim().toLowerCase();
      let shown = 0;
      rows.forEach(r => {
        const ok = (!topic || r.dataset.topics.split('|').includes(topic)) && (!q || r.dataset.text.includes(q));
        r.hidden = !ok; if (ok) shown++;
      });
      count.textContent = shown === 1 ? '1 article' : shown + ' articles';
      empty.hidden = shown !== 0;
    };
    btns.forEach(b => b.addEventListener('click', () => {
      topic = b.dataset.topic;
      btns.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      apply();
    }));
    input.addEventListener('input', apply);
    const params = new URLSearchParams(location.search);
    if (params.get('q')) { input.value = params.get('q'); }
    apply();
  }
}
