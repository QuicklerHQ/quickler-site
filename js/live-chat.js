/* Live chat (Philip 7 Dec 2026): the "Chat with us" button appears after 10 seconds of stillness and opens a small
   panel on the page: a message list, a text box and a send control. Messages go to the chat backend (data-api),
   identified by a random id kept in this browser. The backend sends no chat to Telegram. */
(function () {
  var a = document.querySelector('[data-live-chat]');
  if (!a) return;
  var api = a.getAttribute('data-api'), panel = null, list, box, send, busy = false, t;
  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
                set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  var id = store.get('qlc-id');
  if (!id || !/^[A-Za-z0-9]{16,40}$/.test(id)) {
    var b = new Uint8Array(12); (window.crypto || window.msCrypto).getRandomValues(b);
    id = Array.prototype.map.call(b, function (x) { return ('0' + x.toString(16)).slice(-2); }).join('');
    store.set('qlc-id', id);
  }
  function add(who, text) {
    var m = document.createElement('div'); m.className = 'lc-msg lc-' + who; m.textContent = text;
    list.appendChild(m); list.scrollTop = list.scrollHeight; return m;
  }
  function build() {
    panel = document.createElement('div'); panel.className = 'lc-panel'; panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-label', a.textContent.trim());
    list = document.createElement('div'); list.className = 'lc-list'; list.setAttribute('aria-live', 'polite');
    var f = document.createElement('form'); f.className = 'lc-form';
    box = document.createElement('input'); box.type = 'text'; box.maxLength = 1000; box.autocomplete = 'off';
    box.className = 'lc-box'; box.setAttribute('aria-label', 'Message'); box.placeholder = 'Type a message';
    send = document.createElement('button'); send.type = 'submit'; send.className = 'lc-send'; send.textContent = 'Send';
    f.appendChild(box); f.appendChild(send); panel.appendChild(list); panel.appendChild(f);
    document.body.appendChild(panel);
    add('bot', 'Hello, welcome to Quickler. Ask me anything about it.');
    f.addEventListener('submit', function (e) { e.preventDefault(); go(); });
  }
  function go() {
    var text = box.value.trim(); if (!text || busy) return;
    box.value = ''; busy = true; send.disabled = true; add('me', text);
    var wait = add('bot', '...');
    var done = function (r) { wait.textContent = r; busy = false; send.disabled = false; list.scrollTop = list.scrollHeight; box.focus(); };
    fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' },
                 body: JSON.stringify({ id: id, text: text, page: location.pathname }) })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (j) { done(String(j.reply || '')); })
      .catch(function () { done('Sorry, the chat is not working just now. Call Philip on +44 1382 797 737.'); });
  }
  a.addEventListener('click', function () {
    if (!panel) build();
    var open = panel.classList.toggle('lc-open'); a.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) box.focus();
  });
  function show() { a.classList.add('lc-on'); a.removeAttribute('aria-hidden'); a.tabIndex = 0; stop(); }
  function arm() { clearTimeout(t); t = setTimeout(show, 10000); }
  var ev = ['scroll', 'mousemove', 'touchstart', 'touchmove', 'keydown', 'wheel', 'click'];
  function stop() { clearTimeout(t); ev.forEach(function (e) { removeEventListener(e, arm, true); }); }
  ev.forEach(function (e) { addEventListener(e, arm, { capture: true, passive: true }); });
  arm();
})();
