// Register-interest form: posts to the same Formspree form as the contact page,
// then swaps the form for a plain thank-you.
document.addEventListener('DOMContentLoaded', function () {
  var form = document.getElementById('register-form');
  if (!form) return;
  var thanks = document.getElementById('register-thanks');
  var btn = form.querySelector('button[type="submit"]');
  var err = document.getElementById('register-error');
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    err.hidden = true;
    btn.disabled = true;
    btn.textContent = 'Sending...';
    try {
      var res = await fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        headers: { 'Accept': 'application/json' }
      });
      if (!res.ok) throw new Error('failed');
      form.hidden = true;
      thanks.hidden = false;
    } catch (x) {
      err.hidden = false;
      btn.disabled = false;
      btn.textContent = 'Register interest';
    }
  });
});
