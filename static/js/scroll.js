document.querySelectorAll('a[data-scroll]').forEach(link => {
  link.addEventListener('click', e => {
    e.preventDefault();
    document.querySelector(link.dataset.scroll)
      .scrollIntoView({ behavior: 'smooth' });
  });
});
