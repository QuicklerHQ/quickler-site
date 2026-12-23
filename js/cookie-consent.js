(function () {
    const CONSENT_KEY = "quickler_cookie_consent_v1";
    // Quickler site GA4 stream.
    const GA_ID = "G-NM61T48RDV";
    // Google Ads conversion tag. Shares the ONE gtag.js script and the ONE
    // dataLayer with GA above: Google's own setup page says never to add a
    // second Google tag to a page, and the snippet it hands you would have
    // clobbered our Consent Mode defaults by calling gtag("js") again with no
    // consent block. So the ID is registered as an extra config target on the
    // existing tag instead. Ads storage stays DENIED until the visitor clicks
    // "Yes", which is what Google's own EEA consent-mode guidance requires.
    const ADS_ID = "AW-18306578924";
    // Microsoft Clarity project ID — heatmaps + session recordings. Free.
    // Clarity sets cookies, so it stays behind explicit consent (loaded on grant).
    const CLARITY_ID = "xd0e3wnnxe";
    const BANNER_ID = "quickler-cookie-banner";
    let navMenuIdCounter = 0;

    // Quickler staff: app.quickler.co sets q_staff=1 (Domain=.quickler.co) at staff
    // login. Their visits are tagged internal so GA4's Internal Traffic data filter
    // drops them; Clarity and the Ads config are skipped.
    const IS_STAFF = /(?:^|;\s*)q_staff=1(?:;|$)/.test(document.cookie || "");

    // Own-device opt-out (Philip 9 Dec 2026): open https://quickler.co/?notrack=1 once on a device and this
    // browser is remembered in localStorage (q_notrack). GA4 is switched off, Clarity and the Ads tag never load,
    // and the visit beacon (js/visit-beacon.js) and Cloudflare tag skip it. ?notrack=0 undoes it. Nothing is shown.
    let IS_NOTRACK = false;
    try {
        const nt = new URLSearchParams(location.search).get("notrack");
        if (nt === "1") window.localStorage.setItem("q_notrack", "1");
        else if (nt === "0") window.localStorage.removeItem("q_notrack");
        if (nt === "1" || nt === "0") {
            const u = new URL(location.href);
            u.searchParams.delete("notrack");
            history.replaceState(null, "", u.pathname + u.search + u.hash);
        }
        IS_NOTRACK = window.localStorage.getItem("q_notrack") === "1";
    } catch (error) {
        IS_NOTRACK = false;
    }

    // --- Google Consent Mode v2 ---
    // GA loads for EVERY visitor immediately, but starts in a cookieless,
    // anonymised state (analytics_storage denied). In that state GA sends
    // aggregate, non-identifying pings only — no cookie, no device ID — which
    // is lawful under UK PECR without a banner click. When the visitor clicks
    // "Yes", we upgrade analytics_storage to granted and GA starts full,
    // cookie-based tracking (and Clarity loads). This gives us traffic data
    // from everyone, and full analytics from those who consent.
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };

    function loadGtagScript() {
        if (window.__quicklerGtagScript) return;
        const script = document.createElement("script");
        script.async = true;
        // One script tag, loaded under the ADS id. A single gtag.js load serves
        // every id later named in a gtag("config") call, so Ads needs no second
        // file -- but Google's "is my tag installed" checker reads the id in
        // THIS url, and reported the tag missing while we loaded under G-...
        // (2026-10-02). GA is still configured below and is unaffected.
        script.src = "https://www.googletagmanager.com/gtag/js?id=" + ADS_ID;
        document.head.appendChild(script);
        window.__quicklerGtagScript = true;
    }

    function initConsentMode() {
        if (window.__quicklerConsentInit) return;
        const prior = getConsent();
        // Default everything to denied EXCEPT we still want anonymous pings.
        window.gtag("consent", "default", {
            ad_storage: "denied",
            ad_user_data: "denied",
            ad_personalization: "denied",
            analytics_storage: prior === "granted" ? "granted" : "denied",
            wait_for_update: 500
        });
        if (IS_NOTRACK) {
            // Google's own opt-out switch: no hits are sent for these ids.
            window["ga-disable-" + GA_ID] = true;
            window["ga-disable-" + ADS_ID] = true;
            window.__quicklerConsentInit = true;
            return;
        }
        window.gtag("js", new Date());
        // url_passthrough + ads_data_redaction keep measurement working without
        // cookies while consent is denied.
        window.gtag("set", "url_passthrough", true);
        window.gtag("set", "ads_data_redaction", true);
        // Without Yes the code that identifies one of our emails (utm_term) and the email version (utm_content)
        // are left out of the address Google gets (23 Dec 2026, W-V-A-1). Every other part is kept.
        // The page before is cleaned the same way, or the next page would still hand the code over.
        if (prior !== "granted") {
            [["page_location", location.href], ["page_referrer", document.referrer]].forEach(function (pair) {
                if (!/[?&]utm_(?:term|content)=/.test(pair[1])) return;
                try {
                    const seen = new URL(pair[1]);
                    seen.searchParams.delete("utm_term");
                    seen.searchParams.delete("utm_content");
                    window.gtag("set", pair[0], seen.href);
                } catch (error) {}
            });
        }
        window.gtag("config", GA_ID, IS_STAFF ? { anonymize_ip: true, traffic_type: "internal" } : { anonymize_ip: true });
        // Ads runs in the same cookieless state until consent: ad_storage and
        // ad_personalization are denied in the default block above, and
        // ads_data_redaction strips ad identifiers from those pings.
        if (!IS_STAFF) window.gtag("config", ADS_ID);
        // The gtag.js download (about 350 KB) and its evaluation (the page's biggest
        // main-thread cost) wait for the first touch, scroll, key or click, or 4 s after
        // load, whichever comes first, so they never compete with the first view.
        // Events queue in dataLayer meanwhile, so nothing is lost.
        const startGtag = function () {
            if (startGtag.done) return;
            startGtag.done = true;
            ["pointerdown", "keydown", "scroll", "touchstart"].forEach(function (t) {
                window.removeEventListener(t, startGtag, true);
            });
            loadGtagScript();
        };
        const armGtag = function () {
            ["pointerdown", "keydown", "scroll", "touchstart"].forEach(function (t) {
                window.addEventListener(t, startGtag, { capture: true, passive: true, once: true });
            });
            setTimeout(startGtag, 4000);
        };
        if (document.readyState === "complete") armGtag();
        else window.addEventListener("load", armGtag, { once: true });
        if (prior === "granted") loadClarity();
        window.__quicklerConsentInit = true;
    }

    function getConsent() {
        try {
            const fromStorage = window.localStorage.getItem(CONSENT_KEY);
            if (fromStorage) return fromStorage;
        } catch (error) {
            // fall through to the shared cookie
        }
        // Shared .quickler.co cookie - lets a choice made on any subdomain count here.
        try {
            const match = document.cookie.match(
                new RegExp("(?:^|; )" + CONSENT_KEY + "=([^;]*)")
            );
            return match ? decodeURIComponent(match[1]) : null;
        } catch (error) {
            return null;
        }
    }

    // js/analytics-events.js asks this before it stores anything.
    window.quicklerCookiesAllowed = function () { return getConsent() === "granted"; };

    function setConsent(value) {
        try {
            window.localStorage.setItem(CONSENT_KEY, value);
        } catch (error) {
            // localStorage may be unavailable; the cookie below still carries consent.
        }
        // Also write a cookie scoped to the parent domain so the choice is shared
        // with app.quickler.co / lab.quickler.co. The app reads this and never
        // shows its own banner. One accept here counts everywhere.
        try {
            const oneYear = 365 * 24 * 60 * 60;
            document.cookie =
                CONSENT_KEY + "=" + value +
                "; path=/; domain=.quickler.co; max-age=" + oneYear +
                "; SameSite=Lax; Secure";
        } catch (error) {
            return;
        }
    }

    // Called when the visitor clicks "Yes". GA is already running (cookieless);
    // this upgrades it to full cookie-based tracking and loads Clarity.
    function grantAnalytics() {
        window.gtag("consent", "update", {
            analytics_storage: "granted",
            // Ads consent is granted by the same click. The banner asks about
            // analytics cookies in general; if that wording ever needs to name
            // advertising separately, split this into a second signal rather
            // than granting it silently here.
            ad_storage: "granted",
            ad_user_data: "granted",
            ad_personalization: "granted"
        });
        loadClarity();
    }

    // Microsoft Clarity — heatmaps, click maps, and session recordings.
    // Only loads behind the same consent gate as GA, and only if CLARITY_ID is set.
    function loadClarity() {
        if (!CLARITY_ID || IS_STAFF || IS_NOTRACK) return;
        if (window.clarity) return;
        (function (c, l, a, r, i, t, y) {
            c[a] = c[a] || function () {
                (c[a].q = c[a].q || []).push(arguments);
            };
            t = l.createElement(r);
            t.async = 1;
            t.src = "https://www.clarity.ms/tag/" + i;
            y = l.getElementsByTagName(r)[0];
            y.parentNode.insertBefore(t, y);
        })(window, document, "clarity", "script", CLARITY_ID);
    }

    // While the box is open, the same height is added under the page, so the last links and buttons can be
    // scrolled clear of it (23 Dec 2026, W-T-W-2). --cookie-room also tells a sticky side list to stop above it.
    let roomWatch = null;
    function holdRoom(banner) {
        const root = document.documentElement;
        const set = function () {
            const room = banner ? Math.max(0, Math.ceil(window.innerHeight - banner.getBoundingClientRect().top)) : 0;
            root.style.paddingBottom = room ? room + "px" : "";
            if (room) root.style.setProperty("--cookie-room", room + "px");
            else root.style.removeProperty("--cookie-room");
        };
        if (roomWatch) { roomWatch(); roomWatch = null; }
        set();
        if (!banner) return;
        const sizes = window.ResizeObserver ? new ResizeObserver(set) : null;
        if (sizes) sizes.observe(banner);
        window.addEventListener("resize", set);
        roomWatch = function () {
            if (sizes) sizes.disconnect();
            window.removeEventListener("resize", set);
        };
    }

    function removeBanner() {
        holdRoom(null);
        const existing = document.getElementById(BANNER_ID);
        if (existing) existing.remove();
    }

    // Banner words by page language (4 Dec 2026); English is the fallback.
    const BANNER_WORDS = {
        en: ["Cookies", "Allow analytics cookies to help us improve the site? Anonymous usage stats are collected either way.", "Privacy", "Yes", "No"],
        fr: ["Cookies", "Autoriser les cookies d'analyse pour nous aider à améliorer le site ? Des statistiques d'usage anonymes sont collectées dans tous les cas.", "Confidentialité", "Oui", "Non"],
        de: ["Cookies", "Analyse-Cookies erlauben, damit wir die Website verbessern können? Anonyme Nutzungsstatistiken werden in jedem Fall erfasst.", "Datenschutz", "Ja", "Nein"],
        it: ["Cookie", "Consentire i cookie di analisi per aiutarci a migliorare il sito? Statistiche d'uso anonime vengono comunque raccolte.", "Privacy", "Sì", "No"],
        es: ["Cookies", "¿Permitir las cookies de analítica para ayudarnos a mejorar el sitio? De todos modos se recogen estadísticas de uso anónimas.", "Privacidad", "Sí", "No"],
        pt: ["Cookies", "Permitir cookies de análise para nos ajudar a melhorar o site? Recolhemos sempre estatísticas de utilização anónimas.", "Privacidade", "Sim", "Não"],
        nl: ["Cookies", "Analytische cookies toestaan, zodat wij de site kunnen verbeteren? Anonieme gebruiksstatistieken worden in elk geval verzameld.", "Privacy", "Ja", "Nee"],
        pl: ["Cookies", "Zezwolić na analityczne pliki cookie, aby pomóc nam ulepszać stronę? Anonimowe statystyki użycia są zbierane w każdym przypadku.", "Prywatność", "Tak", "Nie"],
        ro: ["Cookie-uri", "Permiteți cookie-urile de analiză pentru a ne ajuta să îmbunătățim site-ul? Statisticile anonime de utilizare sunt colectate oricum.", "Confidențialitate", "Da", "Nu"],
        cs: ["Cookies", "Povolit analytické cookies, abychom mohli web zlepšovat? Anonymní statistiky používání se sbírají v každém případě.", "Soukromí", "Ano", "Ne"],
        sv: ["Cookies", "Tillåta analyscookies så att vi kan förbättra webbplatsen? Anonym användningsstatistik samlas in i vilket fall.", "Integritet", "Ja", "Nej"],
        el: ["Cookies", "Να επιτραπούν τα cookies ανάλυσης για να μας βοηθήσουν να βελτιώσουμε τον ιστότοπο; Ανώνυμα στατιστικά χρήσης συλλέγονται σε κάθε περίπτωση.", "Απόρρητο", "Ναι", "Όχι"],
        hu: ["Sütik", "Engedélyezi az elemző sütiket, hogy segítsen jobbá tenni az oldalt? Névtelen használati statisztikákat így is gyűjtünk.", "Adatvédelem", "Igen", "Nem"],
        da: ["Cookies", "Tillad analysecookies, så vi kan forbedre siden? Anonym brugsstatistik indsamles under alle omstændigheder.", "Privatliv", "Ja", "Nej"],
        fi: ["Evästeet", "Sallitaanko analytiikkaevästeet, jotta voimme parantaa sivustoa? Anonyymia käyttötilastoa kerätään joka tapauksessa.", "Tietosuoja", "Kyllä", "Ei"],
        sk: ["Cookies", "Povoliť analytické cookies, aby sme mohli zlepšovať stránku? Anonymné štatistiky používania sa zbierajú v každom prípade.", "Súkromie", "Áno", "Nie"],
        lt: ["Slapukai", "Leisti analitinius slapukus, kad padėtumėte mums tobulinti svetainę? Anoniminė naudojimo statistika renkama bet kuriuo atveju.", "Privatumas", "Taip", "Ne"],
        sl: ["Piškotki", "Dovolite analitične piškotke, da nam pomagate izboljšati spletno mesto? Anonimna statistika uporabe se zbira v vsakem primeru.", "Zasebnost", "Da", "Ne"],
        lv: ["Sīkdatnes", "Vai atļaut analītikas sīkdatnes, lai palīdzētu mums uzlabot vietni? Anonīma lietojuma statistika tiek vākta jebkurā gadījumā.", "Privātums", "Jā", "Nē"],
        et: ["Küpsised", "Kas lubada analüütikaküpsised, et aidata meil saiti paremaks muuta? Anonüümset kasutusstatistikat kogutakse igal juhul.", "Privaatsus", "Jah", "Ei"],
        mt: ["Cookies", "Nippermettu cookies analitiċi biex jgħinuna intejbu s-sit? Statistika anonima dwar l-użu tinġabar fi kwalunkwe każ.", "Privatezza", "Iva", "Le"],
        ga: ["Fianáin", "An gceadaítear fianáin anailísíochta chun cabhrú linn an suíomh a fheabhsú? Bailítear staitisticí úsáide gan ainm ar aon nós.", "Príobháideacht", "Tá", "Níl"],
        bg: ["Бисквитки", "Разрешавате ли бисквитки за анализ, за да ни помогнете да подобрим сайта? Анонимна статистика за използването се събира и в двата случая.", "Поверителност", "Да", "Не"],
        hr: ["Kolačići", "Dopuštate li kolačiće za analitiku kako bismo poboljšali stranicu? Anonimna statistika korištenja prikuplja se u oba slučaja.", "Privatnost", "Da", "Ne"]
    };

    function openBanner() {
        removeBanner();
        const bw = BANNER_WORDS[(document.documentElement.lang || "en").slice(0, 2).toLowerCase()] || BANNER_WORDS.en;

        const banner = document.createElement("div");
        banner.id = BANNER_ID;
        banner.className = "cookie-banner";
        banner.setAttribute("role", "region");
        banner.setAttribute("aria-label", bw[0]);
        banner.innerHTML = `
            <div class="cookie-banner-text">
                <strong class="cookie-banner-title">${bw[0]}</strong>
                <p class="cookie-banner-copy">${bw[1]} <a href="/pages/privacy.html">${bw[2]}</a>.</p>
            </div>
            <div class="cookie-banner-actions">
                <button type="button" class="cookie-button cookie-button-accept" data-cookie-action="accept">${bw[3]}</button>
                <button type="button" class="cookie-button cookie-button-decline" data-cookie-action="decline">${bw[4]}</button>
            </div>
        `;

        document.body.appendChild(banner);
        holdRoom(banner);

        banner.addEventListener("click", function (event) {
            const button = event.target.closest("[data-cookie-action]");
            if (!button) return;

            const action = button.getAttribute("data-cookie-action");
            if (action === "accept") {
                setConsent("granted");
                grantAnalytics();
                removeBanner();
            } else if (action === "decline") {
                setConsent("denied");
                // A Yes taken back: tell Google and Clarity at once, not on the next page.
                window.gtag("consent", "update", {
                    analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied"
                });
                if (window.clarity) window.clarity("consent", false);
                try { sessionStorage.removeItem("q_depth"); } catch (error) {}
                removeBanner();
            }
        });
    }

    function initNavigation() {
        const navs = document.querySelectorAll("nav");
        navs.forEach(function (nav) {
            const toggle = nav.querySelector(".nav-toggle");
            const menu = nav.querySelector(".nav-menu");
            if (!toggle || !menu) return;

            toggle.removeAttribute("onclick");

            if (!menu.id) {
                navMenuIdCounter += 1;
                menu.id = "primary-nav-menu-" + navMenuIdCounter;
            }

            toggle.setAttribute("aria-controls", menu.id);

            function syncState() {
                const isOpen = nav.classList.contains("nav-open");
                toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
                const d = toggle.dataset;
                toggle.setAttribute("aria-label", isOpen ? (d.labelClose || "Close menu") : (d.labelOpen || "Open menu"));
                if (d.textMenu && d.textClose) toggle.textContent = isOpen ? d.textClose : d.textMenu;
                document.body.classList.toggle("nav-page-open", isOpen);
            }

            function closeMenu() {
                nav.classList.remove("nav-open");
                syncState();
            }

            toggle.addEventListener("click", function () {
                nav.classList.toggle("nav-open");
                syncState();
            });

            document.addEventListener("click", function (event) {
                if (!event.target.closest("nav")) {
                    closeMenu();
                }
            });

            document.addEventListener("keydown", function (event) {
                if (event.key === "Escape") {
                    closeMenu();
                }
            });

            menu.querySelectorAll("a").forEach(function (link) {
                link.addEventListener("click", closeMenu);
                const href = link.getAttribute("href") || "";
                const current = window.location.pathname.replace(/\/+$/, "") || "/";
                const target = href.replace(/^https?:\/\/[^/]+/, "").replace(/\/+$/, "") || "/";
                if (target === current) {
                    link.setAttribute("aria-current", "page");
                }
            });

            syncState();
        });
    }

    // Start Consent Mode on every load: GA runs immediately (cookieless if no
    // prior grant, full if previously granted). The banner only handles the
    // upgrade from denied -> granted.
    initConsentMode();

    // iPhone and iPad: on a page with no touch listener Safari's engine drops the first tap, so the menu
    // button needed two. An empty listener is enough (device run 23 Dec 2026).
    document.addEventListener("touchstart", function () {}, { passive: true });

    document.addEventListener("DOMContentLoaded", function () {
        initNavigation();

        if (!getConsent()) {
            openBanner();
        }

        document.addEventListener("click", function (event) {
            const trigger = event.target.closest("[data-cookie-settings]");
            if (!trigger) return;
            event.preventDefault();
            openBanner();
        });
    });
})();

// Skip link target: pages without their own #main-content use the first <main>, or the content right after the nav.
document.addEventListener("DOMContentLoaded", function () {
    var link = document.querySelector(".skip-link");
    if (!link) {
        link = document.createElement("a");
        link.className = "skip-link";
        link.textContent = "Skip to main content";
        link.setAttribute("href", "#main-content");
        document.body.insertBefore(link, document.body.firstChild);
    }
    var t = document.getElementById("main-content") || document.querySelector("main");
    if (!t) { var n = document.querySelector("nav"); t = n && n.nextElementSibling; }
    if (!t) { link.remove(); return; }
    if (!t.id) t.id = "main-content";
    link.setAttribute("href", "#" + t.id);
    if (!t.hasAttribute("tabindex")) t.setAttribute("tabindex", "-1");
});
