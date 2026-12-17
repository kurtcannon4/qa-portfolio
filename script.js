const navButton = document.querySelector('.nav-toggle');
const nav = document.querySelector('#site-nav');

if (navButton && nav) {
  function closeNavigation() {
    navButton.setAttribute('aria-expanded', 'false');
    nav.classList.remove('is-open');
  }

  navButton.addEventListener('click', () => {
    const isOpen = navButton.getAttribute('aria-expanded') === 'true';
    navButton.setAttribute('aria-expanded', String(!isOpen));
    nav.classList.toggle('is-open', !isOpen);
  });

  nav.addEventListener('click', (event) => {
    if (event.target.closest('a')) closeNavigation();
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && navButton.getAttribute('aria-expanded') === 'true') {
      closeNavigation();
      navButton.focus();
    }
  });

  document.addEventListener('click', (event) => {
    if (!nav.contains(event.target) && !navButton.contains(event.target)) closeNavigation();
  });
}
