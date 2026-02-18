(() => {
  const year = document.getElementById('year');
  if (year) year.textContent = String(new Date().getFullYear());

  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.site-nav');
  if (toggle && nav) {
    const setOpen = (open) => {
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.dataset.open = open ? 'true' : 'false';
      document.body.dataset.navOpen = open ? 'true' : 'false';
    };
    setOpen(false);

    toggle.addEventListener('click', () => {
      const open = nav.dataset.open === 'true';
      setOpen(!open);
    });

    // Close on nav click (mobile)
    nav.addEventListener('click', (e) => {
      const a = e.target.closest('a');
      if (!a) return;
      setOpen(false);
    });
  }

  window.AC = {
    handleSubmit: (e) => {
      e.preventDefault();
      const note = document.getElementById('formNote');
      if (note) note.textContent = 'Tak! (Demo) Formularen er ikke koblet til mail endnu.';
      e.target.reset();
      return false;
    }
  };
})();