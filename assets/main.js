(function () {
  'use strict';
  document.documentElement.classList.add('js');
  var button = document.querySelector('.menu-button');
  var nav = document.getElementById('site-nav');
  if (!button || !nav) return;

  function setMenu(open) {
    nav.classList.toggle('open', open);
    button.setAttribute('aria-expanded', String(open));
    button.textContent = open ? 'Close' : 'Menu';
  }
  button.addEventListener('click', function () {
    setMenu(button.getAttribute('aria-expanded') !== 'true');
  });
  nav.addEventListener('click', function (e) {
    if (e.target.closest('a')) setMenu(false);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      button.focus();
    }
  });

  // Mark the section being read in the main menu.
  if (!('IntersectionObserver' in window)) return;
  var links = {};
  nav.querySelectorAll('a').forEach(function (a) { links[a.hash.slice(1)] = a; });
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      Object.keys(links).forEach(function (id) { links[id].removeAttribute('aria-current'); });
      if (links[entry.target.id]) links[entry.target.id].setAttribute('aria-current', 'true');
    });
  }, { rootMargin: '-30% 0px -65% 0px' });
  document.querySelectorAll('main > section').forEach(function (s) { observer.observe(s); });
})();
