/* SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
   SPDX-License-Identifier: MIT */

(() => {
  // Bookmarks from the local pilot used the guide introduction as the home page.
  const intro = [
    '#your-discourse-forum-is-up-what-now',
    '#start-with-your-members',
    '#walkthroughs-to-try-on-a-test-forum',
    '#as-the-guides-grow',
  ];
  if (location.pathname === '/' && intro.includes(location.hash)) {
    location.replace('/practical-discourse/' + location.hash);
    return;
  }

  const nav = document.querySelector('.site-nav');
  const toggle = nav.querySelector('button');
  const close = () => toggle.setAttribute('aria-expanded', 'false');
  toggle.hidden = false;
  toggle.addEventListener('click', () => {
    toggle.setAttribute('aria-expanded', toggle.getAttribute('aria-expanded') !== 'true');
  });
  nav.addEventListener('keydown', event => {
    if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      close();
      toggle.focus();
    }
  });
  document.addEventListener('click', event => {
    if (!toggle.contains(event.target)) close();
  });
  document.addEventListener('focusin', event => {
    if (!nav.contains(event.target)) close();
  });

  // Follow the current section on the single-page consultancy site.
  if (!document.querySelector('#top')) return;
  const sections = Array.from(nav.querySelectorAll('a[href^="/#"]'), link => ({
    link, section: document.getElementById(link.hash.slice(1)),
  })).reverse();
  let current;
  function highlight() {
    // The last section can be too short to reach the top of a tall screen.
    const atEnd = Math.ceil(window.scrollY + innerHeight) >= document.documentElement.scrollHeight;
    const active = sections.find(({ section }) => atEnd || section.getBoundingClientRect().top <= innerHeight / 3);
    if (current === active?.link) return;
    current?.removeAttribute('aria-current');
    current = active?.link;
    current?.setAttribute('aria-current', 'location');
  }
  window.addEventListener('scroll', highlight, { passive: true });
  window.addEventListener('resize', highlight);
  highlight();
})();
