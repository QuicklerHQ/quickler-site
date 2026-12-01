// Register-interest form (Philip 1 Dec 2026). Posts to the same Formspree form as the contact page,
// then swaps the form for a plain thank-you. All five fields are required (Philip 14:48).
// If someone presses the button with fields missing, what they did type is sent once, marked
// incomplete, so we still have it if they give up (Philip 14:48: "make sure it is saved anyway").
document.addEventListener('DOMContentLoaded', function () {
  var form = document.getElementById('register-form');
  if (!form) return;
  var thanks = document.getElementById('register-thanks');
  var btn = form.querySelector('button[type="submit"]');
  var err = document.getElementById('register-error');
  var partialSent = '';
  function sendPartial() {
    var fd = new FormData(form);
    var email = (fd.get('email') || '').trim(), phone = (fd.get('phone') || '').trim();
    if (!email && !phone) return;                       // nothing we could follow up
    var key = ['name', 'email', 'firm', 'phone', 'what_you_inspect'].map(function (k) { return (fd.get(k) || '').trim(); }).join('|');
    if (key === partialSent) return;                    // same details already saved
    partialSent = key;
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { fd.delete('email'); fd.set('email_as_typed', email); }  // Formspree refuses a half-typed email
    fd.set('topic', 'Register interest (incomplete)');
    fd.set('_subject', 'Register interest (INCOMPLETE): quickler.co/register');
    fetch(form.action, { method: 'POST', body: fd, headers: { 'Accept': 'application/json' } }).catch(function () {});
  }
  btn.addEventListener('click', function () { if (!form.checkValidity()) sendPartial(); });
  // Saved as they type (Philip 1 Dec 2026 14:56: "can't the box just say saving as they go?"): kept on the
  // device while typing, and sent once, marked ABANDONED, if they leave without registering.
  var status = document.getElementById('register-saving');
  var done = false, KEY = 'qreg';
  try { var old = JSON.parse(localStorage.getItem(KEY) || '{}'); Object.keys(old).forEach(function (k) { if (form.elements[k] && !form.elements[k].value) form.elements[k].value = old[k]; }); if (status && Object.keys(old).some(function (k) { return old[k]; })) { status.hidden = false; status.textContent = 'Saving as you go'; } } catch (x) {}
  form.addEventListener('input', function () {
    var o = {}; ['name', 'email', 'firm', 'phone', 'what_you_inspect'].forEach(function (k) { o[k] = form.elements[k].value; });
    try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (x) {}
    if (status) { status.hidden = false; status.textContent = 'Saving as you go'; }
  });
  function leave() {
    if (done) return;
    var fd = new FormData(form);
    var email = (fd.get('email') || '').trim(), phone = (fd.get('phone') || '').trim();
    if (!email && !phone) return;
    var key = ['name', 'email', 'firm', 'phone', 'what_you_inspect'].map(function (k) { return (fd.get(k) || '').trim(); }).join('|');
    if (key === partialSent) return;
    partialSent = key;
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { fd.delete('email'); fd.set('email_as_typed', email); }  // Formspree refuses a half-typed email
    fd.set('topic', 'Register interest (abandoned)');
    fd.set('_subject', 'Register interest (ABANDONED): quickler.co/register');
    try { navigator.sendBeacon(form.action, fd); } catch (x) {}
  }
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') leave(); });
  window.addEventListener('pagehide', leave);
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    err.hidden = true;
    btn.disabled = true;
    btn.textContent = 'Sending...';
    try {
      var res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } });
      if (!res.ok) throw new Error('failed');
      done = true;
      try { localStorage.removeItem(KEY); } catch (x) {}
      form.hidden = true;
      thanks.hidden = false;
    } catch (x) {
      err.hidden = false;
      btn.disabled = false;
      btn.textContent = 'Register interest';
    }
  });
});
