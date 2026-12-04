/* Live chat button (Philip 4 Dec 2026): appears bottom right after 10 seconds of stillness.
   The link opens Telegram with a short code for the page, so Philip sees where the visitor was. */
(function () {
  var a = document.querySelector('[data-live-chat]');
  if (!a) return;
  var code = (location.pathname.replace(/^\/pages\//, '').replace(/\.html$/, '').replace(/\/+$/, '')
    .replace(/[^A-Za-z0-9]+/g, '-').replace(/^-+|-+$/g, '') || 'home').slice(0, 58);
  a.href = a.getAttribute('data-base') + '?start=p_' + code;
  var t;
  function show() { a.classList.add('lc-on'); a.removeAttribute('aria-hidden'); a.tabIndex = 0; stop(); }
  function arm() { clearTimeout(t); t = setTimeout(show, 10000); }
  var ev = ['scroll', 'mousemove', 'touchstart', 'touchmove', 'keydown', 'wheel', 'click'];
  function stop() { clearTimeout(t); ev.forEach(function (e) { removeEventListener(e, arm, true); }); }
  ev.forEach(function (e) { addEventListener(e, arm, { capture: true, passive: true }); });
  arm();
})();
