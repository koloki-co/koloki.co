/* SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
   SPDX-License-Identifier: MIT */

(() => {
  const key = 'practical-discourse.forum-url';

  function forumBase(value) {
    const address = value.trim();
    if (!/^https?:\/\/[^/]/i.test(address) || /[\s\\?#\u0000-\u001f\u007f]/.test(address)) return null;
    try {
      const url = new URL(address);
      if (url.username || url.password) return null;
      url.pathname = url.pathname.replace(/\/+$/, '') + '/';
      return url;
    } catch {
      return null;
    }
  }

  function forumLink(base, path) {
    if (!base || !/^\/(?!\/)/.test(path) || /[\s\\\u0000-\u001f\u007f]/.test(path)) return null;
    try {
      const url = new URL(path.slice(1), base);
      return url.origin === base.origin && url.pathname.startsWith(base.pathname) ? url : null;
    } catch {
      return null;
    }
  }

  const template = document.querySelector('#pd-forum-control');
  const headerTitle = document.querySelector('.md-header__title');
  if (!template || !headerTitle) return;

  const control = template.content.firstElementChild.cloneNode(true);
  headerTitle.after(control);
  const summary = control.querySelector('summary');
  const hostname = control.querySelector('.pd-forum__host');
  const check = control.querySelector('.pd-forum__check');
  const form = control.querySelector('form');
  const input = form.querySelector('input');
  const clear = form.querySelector('[data-clear-forum]');
  const message = form.querySelector('#pd-forum-message');

  function apply(base) {
    const address = base ? base.href.slice(0, -1) : '';
    const label = base ? base.host + base.pathname.slice(0, -1) : '';
    input.value = address;
    hostname.textContent = label;
    hostname.hidden = !base;
    check.hidden = !base;
    clear.hidden = !base;
    summary.setAttribute('aria-label', base ? `Your forum: ${label}` : 'Your forum');
    summary.title = base ? `Your forum: ${address}` : 'Set your forum URL';

    for (const marker of document.querySelectorAll('code[data-forum-path]')) {
      const path = marker.textContent;
      const target = forumLink(base, path);
      const current = marker.parentElement.closest('a');
      if (current && !current.classList.contains('pd-forum-link')) continue;
      if (!target) {
        if (current) current.replaceWith(marker);
        continue;
      }
      const link = current || document.createElement('a');
      link.href = target.href;
      link.className = 'pd-forum-link';
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.referrerPolicy = 'no-referrer';
      link.title = 'Opens in a new tab';
      link.setAttribute('aria-label', `${path} on your forum`);
      if (!current) {
        marker.replaceWith(link);
        link.append(marker);
      }
    }
  }

  function load() {
    try {
      apply(forumBase(localStorage.getItem(key) || ''));
    } catch {
      // The form and the links still work on this page if storage is blocked.
    }
  }

  function save(base) {
    apply(base);
    let saved = false;
    try {
      if (base) localStorage.setItem(key, base.href);
      else localStorage.removeItem(key);
      saved = true;
    } catch {
      message.textContent = base
        ? 'Forum links are active on this page only. The browser did not save the URL.'
        : 'Forum links are off on this page. The browser did not clear the saved URL.';
    }
    return saved;
  }

  function close() {
    control.open = false;
    summary.focus();
  }

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const base = forumBase(input.value);
    if (!base) {
      input.setAttribute('aria-invalid', 'true');
      message.textContent = 'Enter the forum’s home URL, starting with https:// or http://. Leave out login details, query strings and fragments.';
      input.focus();
      return;
    }
    input.removeAttribute('aria-invalid');
    message.textContent = '';
    if (save(base)) close();
  });

  clear.addEventListener('click', () => {
    input.removeAttribute('aria-invalid');
    message.textContent = '';
    if (save(null)) close();
    else input.focus();
  });

  input.addEventListener('input', () => {
    input.removeAttribute('aria-invalid');
    message.textContent = '';
  });

  control.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && control.open) {
      event.preventDefault();
      close();
    }
  });

  document.addEventListener('click', (event) => {
    if (!control.contains(event.target)) control.open = false;
  });

  window.addEventListener('storage', (event) => {
    if (event.key === key || event.key === null) load();
  });
  window.addEventListener('pageshow', (event) => {
    if (event.persisted) load();
  });
  load();
})();
