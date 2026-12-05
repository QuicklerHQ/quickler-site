/* Footer language picker (Philip 4 Dec 2026). Contract with the app:
   cookie qk_lang=xx (Domain .quickler.co), and every app.quickler.co link carries ?lang=xx
   for a non-English choice. English = no cookie, no param. Translated homes: /fr/ /de/ /it/ /es/ /pt/ /nl/ /pl/ /ro/ /cs/ /sv/ /el/ /hu/ /da/ /fi/ /sk/ /bg/ /hr/ /lt/ /sl/ /lv/ /et/ /mt/ /ga/. */
(function () {
  var LANGS = ['en', 'fr', 'de', 'it', 'es', 'pt', 'nl', 'pl', 'ro', 'cs', 'sv', 'el', 'hu', 'da', 'fi', 'sk', 'bg', 'hr', 'lt', 'sl', 'lv', 'et', 'mt', 'ga'];
  var sel = document.querySelector('[data-lang-select]');
  function save(l) {
    var host = location.hostname, dom = /(^|\.)quickler\.co$/.test(host) ? '; Domain=.quickler.co' : '';
    try {
      document.cookie = l === 'en'
        ? 'qk_lang=; Max-Age=0; Path=/' + dom + '; SameSite=Lax'
        : 'qk_lang=' + l + dom + '; Path=/; Max-Age=31536000; SameSite=Lax';
    } catch (e) {}
    try { if (l === 'en') localStorage.removeItem('qk_lang'); else localStorage.setItem('qk_lang', l); } catch (e) {}
  }
  var pm = location.pathname.match(/^\/(fr|de|it|es|pt|nl|pl|ro|cs|sv|el|hu|da|fi|sk|bg|hr|lt|sl|lv|et|mt|ga)(?:\/|$)/);
  // The picker always shows the language of the page being read (Philip 5 Dec 2026: an English guide showed
  // "Français" from a remembered choice). Path prefix first, then <html lang>, else English.
  var htmlLang = ((document.documentElement.getAttribute('lang') || 'en').slice(0, 2)).toLowerCase();
  var pageLang = pm ? pm[1] : (LANGS.indexOf(htmlLang) > -1 ? htmlLang : 'en');
  function current() { return pageLang; }
  function target(l) {
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + l + '"], link[rel="alternate"][hreflang^="' + l + '-"]');
    if (alt && alt.getAttribute('href')) return alt.getAttribute('href');
    return l === 'en' ? '/' : '/' + l + '/';
  }
  function tagLinks(l) {
    var links = document.querySelectorAll('a[href^="https://app.quickler.co"]');
    for (var i = 0; i < links.length; i++) {
      try {
        var u = new URL(links[i].getAttribute('href'));
        if (u.hostname !== 'app.quickler.co') continue;
        if (l === 'en') u.searchParams.delete('lang'); else u.searchParams.set('lang', l);
        links[i].setAttribute('href', u.toString());
      } catch (e) {}
    }
  }
  var cur = current();
  if (sel) sel.value = cur;
  tagLinks(cur);
  if (sel) sel.addEventListener('change', function () {
    var l = sel.value; if (LANGS.indexOf(l) < 0) return;
    save(l);
    if (l === pageLang) return;
    location.href = target(l);
  });
})();
