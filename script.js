const navButton = document.querySelector('.nav-toggle');
const nav = document.querySelector('#site-nav');

if (navButton && nav) {
  navButton.addEventListener('click', () => {
    const isOpen = navButton.getAttribute('aria-expanded') === 'true';
    navButton.setAttribute('aria-expanded', String(!isOpen));
    nav.classList.toggle('is-open', !isOpen);
  });

  nav.addEventListener('click', (event) => {
    if (event.target.closest('a')) {
      navButton.setAttribute('aria-expanded', 'false');
      nav.classList.remove('is-open');
    }
  });
}
