// The public template library (Philip 4 Dec 2026 23:01). Every Check spec in src/_data/templateSpecs/
// (built by scripts/build-template-specs.js) becomes: a page, a .json and a .md copy, an entry in its
// language's index, a link from its guide, and a line in llms.txt / llms-full.txt.
// Per language folder: en /templates/, nl /nl/sjablonen/, es /es/plantillas/, it /it/modelli/.
const fs = require("fs");
const path = require("path");

const ORIGIN = "https://quickler.co";
const DAY = "2026-12-04";
const dir = path.join(__dirname, "templateSpecs");
const pagesRoot = path.join(__dirname, "..");

const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const jsq = (o) => JSON.stringify(o);

const LANGS = {
  en: {
    base: "/templates/", hreflang: "en", locale: "en_GB",
    guideUrl: (s) => `/pages/${s}.html`, guideFile: (s) => `src/pages/${s}.njk`,
    types: { yes_no: "Yes, No or N/A", text: "Text", number: "Number", choice: "Choose one", photo: "Photo" },
    intro: "In short", eyebrow: "Template · Checklists", day: "Updated 4 Dec 2026", ledeQ: "What it is", panelsLabel: "The questions",
    q: "Question", a: "Answer", w: "What to look for", src: "Source",
    title: (n) => `${n}: free template, with copy for AI`,
    desc: (n, q, s, c) => `The full ${n} template: ${q} questions in ${s} sections, with the answer type for each. Free to copy as a page, Markdown or JSON, with credit.`,
    heading: (n) => `${n}: the full template, question by question.`,
    lede: (n, q, s, c) => `This is Quickler's ${n} template: ${q} questions in ${s} section${s === 1 ? "" : "s"}. For each question it gives the answer type. Teams in ${c} can copy it as it is or use it as the starting point for their own.`,
    ruleHead: "The rule it comes from", ruleEyebrow: "The rule",
    copyHead: "Copy this template", copyEyebrow: "Copy",
    copyText: (md, js, lic) => `Plain copies of this template: <a href="${md}">Markdown checklist</a> and <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Free to copy and adapt with credit and a link to https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "The guide behind this template",
    indexLabel: "All templates", indexBlurb: "Every Quickler template in English",
    countries: { GB: "United Kingdom", US: "United States", AU: "Australia", SG: "Singapore" },
    countriesIn: { GB: "the United Kingdom", US: "the United States", AU: "Australia", SG: "Singapore" },
    qCount: (n) => `${n} question${n === 1 ? "" : "s"}`, tCount: (n) => `${n} template${n === 1 ? "" : "s"}`,
    idxTitle: "Free inspection and audit templates, with copies for AI | Quickler",
    idxDesc: (n) => `${n} free inspection, audit and risk assessment templates, question by question, each with a Markdown and a JSON copy to use or copy with credit.`,
    idxHeading: "Free inspection and audit templates.", idxEyebrow: "Templates",
    idxLede: (n) => `${n} templates, each with the full question list, the answer type for each question, and plain Markdown and JSON copies. Free to copy and adapt with credit and a link to quickler.co.`,
    idxCount: (q) => `${q} questions`, idxCrumb: "Templates", idxSub: "Free to copy with credit",
    toc: "Catalogue as JSON", copyAll: (u) => `The whole list as data: <a href="${u}">catalogue.json</a>.`,
  },
  nl: {
    base: "/nl/sjablonen/", hreflang: "nl-nl", locale: "nl_NL",
    guideUrl: (s) => `/nl/${s}/`, guideFile: (s) => `src/nl/${s}.njk`,
    types: { yes_no: "Ja, Nee of N.v.t.", text: "Tekst", number: "Getal", choice: "Kies één", photo: "Foto" },
    intro: "Kort samengevat", eyebrow: "Sjabloon · Arbo", day: "Bijgewerkt op 4 december 2026", ledeQ: "Wat het is", panelsLabel: "De vragen",
    q: "Vraag", a: "Antwoord", w: "Waar u op let", src: "Bron",
    title: (n) => `${n}: gratis sjabloon, met kopie voor AI`,
    desc: (n, q, s) => `Het volledige sjabloon ${n}: ${q} vragen in ${s} onderdelen, met bij elke vraag het antwoordtype. Gratis te kopiëren als pagina, Markdown of JSON, met bronvermelding.`,
    heading: (n) => `${n}: het volledige sjabloon, vraag voor vraag.`,
    lede: (n, q, s) => `Dit is het sjabloon van Quickler voor ${n}: ${q} vragen in ${s} onderde${s === 1 ? "el" : "len"}. Bij elke vraag staat het antwoordtype. U kunt het zo overnemen of als startpunt voor uw eigen versie gebruiken.`,
    ruleHead: "De regel waar het op rust", ruleEyebrow: "De regel",
    copyHead: "Kopieer dit sjabloon", copyEyebrow: "Kopie",
    copyText: (md, js, lic) => `Kale kopieën van dit sjabloon: <a href="${md}">Markdown-checklist</a> en <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Vrij te kopiëren en aan te passen met bronvermelding en een link naar https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "De gids bij dit sjabloon",
    indexLabel: "Alle sjablonen", indexBlurb: "Alle Quickler-sjablonen in het Nederlands",
    countries: { NL: "Nederland" },
    qCount: (n) => `${n} ${n === 1 ? "vraag" : "vragen"}`, tCount: (n) => `${n} ${n === 1 ? "sjabloon" : "sjablonen"}`,
    idxTitle: "Gratis sjablonen voor inspecties en audits, met kopieën voor AI | Quickler",
    idxDesc: (n) => `${n} gratis sjablonen voor rondgangen en risicoanalyses, vraag voor vraag, elk met een Markdown- en een JSON-kopie.`,
    idxHeading: "Gratis sjablonen voor inspecties en audits.", idxEyebrow: "Sjablonen",
    idxLede: (n) => `${n} sjablonen met de volledige vragenlijst, het antwoordtype per vraag en kale Markdown- en JSON-kopieën. Vrij te kopiëren en aan te passen met bronvermelding en een link naar quickler.co.`,
    idxCount: (q) => `${q} vragen`, idxCrumb: "Sjablonen", idxSub: "Vrij te kopiëren met bronvermelding",
    copyAll: (u) => `De hele lijst als data: <a href="${u}">catalogue.json</a>.`,
  },
  es: {
    base: "/es/plantillas/", hreflang: "es-es", locale: "es_ES",
    guideUrl: (s) => `/es/${s}/`, guideFile: (s) => `src/es/${s}.njk`,
    types: { yes_no: "Sí, No o N/A", text: "Texto", number: "Número", choice: "Elija una", photo: "Foto" },
    intro: "En resumen", eyebrow: "Plantilla · PRL", day: "Actualizado el 4 de diciembre de 2026", ledeQ: "Qué es", panelsLabel: "Las preguntas",
    q: "Pregunta", a: "Respuesta", w: "Qué contiene", src: "Fuente",
    title: (n) => `${n}: plantilla gratuita, con copia para IA`,
    desc: (n, q, s) => `La plantilla completa de ${n}: ${q} puntos en ${s} apartados, con el tipo de respuesta de cada uno. Gratis para copiar como página, Markdown o JSON, citando la fuente.`,
    heading: (n) => `${n}: la plantilla completa, punto por punto.`,
    lede: (n, q, s) => `Esta es la plantilla de Quickler para ${n}: ${q} puntos en ${s} apartado${s === 1 ? "" : "s"}. Cada punto indica el tipo de respuesta. Puede copiarla tal cual o usarla como punto de partida para la suya.`,
    ruleHead: "La norma de la que parte", ruleEyebrow: "La norma",
    copyHead: "Copie esta plantilla", copyEyebrow: "Copia",
    copyText: (md, js, lic) => `Copias sencillas de esta plantilla: <a href="${md}">lista en Markdown</a> y <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Libre para copiar y adaptar citando la fuente y con un enlace a https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "La guía que acompaña a esta plantilla",
    indexLabel: "Todas las plantillas", indexBlurb: "Todas las plantillas de Quickler en español",
    countries: { ES: "España" },
    qCount: (n) => `${n} ${n === 1 ? "punto" : "puntos"}`, tCount: (n) => `${n} ${n === 1 ? "plantilla" : "plantillas"}`,
    idxTitle: "Plantillas gratuitas de inspección y auditoría, con copias para IA | Quickler",
    idxDesc: (n) => `${n} plantillas gratuitas, punto por punto, cada una con copia en Markdown y en JSON.`,
    idxHeading: "Plantillas gratuitas de inspección y auditoría.", idxEyebrow: "Plantillas",
    idxLede: (n) => `${n} plantillas con la lista completa de puntos, el tipo de respuesta de cada uno y copias sencillas en Markdown y JSON. Libres para copiar y adaptar citando la fuente y con un enlace a quickler.co.`,
    idxCount: (q) => `${q} puntos`, idxCrumb: "Plantillas", idxSub: "Libre para copiar citando la fuente",
    copyAll: (u) => `Toda la lista como datos: <a href="${u}">catalogue.json</a>.`,
  },
  it: {
    base: "/it/modelli/", hreflang: "it-it", locale: "it_IT",
    guideUrl: (s) => `/it/${s}/`, guideFile: (s) => `src/it/${s}.njk`,
    types: { yes_no: "Sì, No o N/A", text: "Testo", number: "Numero", choice: "Scegli una", photo: "Foto" },
    intro: "In sintesi", eyebrow: "Modello · Sicurezza", day: "Aggiornato il 4 dicembre 2026", ledeQ: "Che cos'è", panelsLabel: "Le voci",
    q: "Voce", a: "Risposta", w: "Cosa contiene", src: "Fonte",
    title: (n) => `${n}: modello gratuito, con copia per l'IA`,
    desc: (n, q, s) => `Il modello completo per ${n}: ${q} voci in ${s} sezioni, con il tipo di risposta di ciascuna. Libero da copiare come pagina, Markdown o JSON, citando la fonte.`,
    heading: (n) => `${n}: il modello completo, voce per voce.`,
    lede: (n, q, s) => `Questo è il modello di Quickler per ${n}: ${q} voci in ${s} second${s === 1 ? "a sezione" : "e sezioni"}. Ogni voce indica il tipo di risposta. Potete copiarlo così com'è o usarlo come punto di partenza per il vostro.`,
    ruleHead: "La norma da cui parte", ruleEyebrow: "La norma",
    copyHead: "Copiate questo modello", copyEyebrow: "Copia",
    copyText: (md, js, lic) => `Copie semplici di questo modello: <a href="${md}">elenco in Markdown</a> e <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Libero da copiare e adattare citando la fonte e con un link a https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "La guida che accompagna questo modello",
    indexLabel: "Tutti i modelli", indexBlurb: "Tutti i modelli Quickler in italiano",
    countries: { IT: "Italia" },
    qCount: (n) => `${n} ${n === 1 ? "voce" : "voci"}`, tCount: (n) => `${n} ${n === 1 ? "modello" : "modelli"}`,
    idxTitle: "Modelli gratuiti per ispezioni e audit, con copie per l'IA | Quickler",
    idxDesc: (n) => n === 1 ? "1 modello gratuito, voce per voce, con copia in Markdown e JSON." : `${n} modelli gratuiti, voce per voce, ciascuno con copia in Markdown e JSON.`,
    idxHeading: "Modelli gratuiti per ispezioni e audit.", idxEyebrow: "Modelli",
    idxLede: (n) => n === 1 ? "Un modello con l'elenco completo delle voci, il tipo di risposta di ciascuna e copie semplici in Markdown e JSON. Libero da copiare e adattare citando la fonte e con un link a quickler.co." : `${n} modelli con l'elenco completo delle voci, il tipo di risposta di ciascuna e copie semplici in Markdown e JSON. Liberi da copiare e adattare citando la fonte e con un link a quickler.co.`,
    idxCount: (q) => `${q} voci`, idxCrumb: "Modelli", idxSub: "Libero da copiare citando la fonte",
    copyAll: (u) => `L'intero elenco come dati: <a href="${u}">catalogue.json</a>.`,
  },
  de: {
    base: "/de/vorlagen/", hreflang: "de-de", locale: "de_DE", guideLink: false,
    guideUrl: (s) => `/de/${s}/`, guideFile: (s) => `src/de/${s}.njk`,
    types: { yes_no: "Ja, Nein oder N/A", text: "Text", number: "Zahl", choice: "Auswahl", photo: "Foto" },
    intro: "Kurz gesagt", eyebrow: "Vorlage · Arbeitsschutz", day: "Aktualisiert am 11. Dezember 2026", ledeQ: "Was es ist", panelsLabel: "Die Fragen",
    q: "Frage", a: "Antwort", w: "Worauf Sie achten", src: "Quelle",
    title: (n) => `${n}: kostenlose Vorlage, mit Kopie für KI`,
    desc: (n, q, s) => `Die vollständige Vorlage „${n}“: ${q} Fragen in ${s} Abschnitten, mit der Antwortart zu jeder Frage. Kostenlos als Seite, Markdown oder JSON zu kopieren, mit Quellenangabe.`,
    heading: (n) => `${n}: die vollständige Vorlage, Frage für Frage.`,
    lede: (n, q, s) => `Dies ist die Quickler-Vorlage „${n}“: ${q} Fragen in ${s} Abschnitt${s === 1 ? "" : "en"}. Zu jeder Frage steht die Antwortart. Sie können sie so übernehmen oder als Ausgangspunkt für Ihre eigene Version nutzen.`,
    ruleHead: "Die Regel, auf der sie beruht", ruleEyebrow: "Die Regel",
    copyHead: "Diese Vorlage kopieren", copyEyebrow: "Kopie",
    copyText: (md, js, lic) => `Einfache Kopien dieser Vorlage: <a href="${md}">Markdown-Checkliste</a> und <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Frei zu kopieren und anzupassen, mit Quellenangabe und einem Link auf https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "Der Leitfaden zu dieser Vorlage",
    indexLabel: "Alle Vorlagen", indexBlurb: "Alle Quickler-Vorlagen auf Deutsch",
    countries: { DE: "Deutschland" },
    qCount: (n) => `${n} ${n === 1 ? "Frage" : "Fragen"}`, tCount: (n) => `${n} ${n === 1 ? "Vorlage" : "Vorlagen"}`,
    idxTitle: "Kostenlose Vorlagen für Inspektionen und Audits, mit Kopien für KI | Quickler",
    idxDesc: (n) => `${n} kostenlose Vorlagen für Rundgänge und Gefährdungsbeurteilungen, Frage für Frage, jede mit einer Markdown- und einer JSON-Kopie.`,
    idxHeading: "Kostenlose Vorlagen für Inspektionen und Audits.", idxEyebrow: "Vorlagen",
    idxLede: (n) => `${n} Vorlagen mit der vollständigen Fragenliste, der Antwortart zu jeder Frage und einfachen Markdown- und JSON-Kopien. Frei zu kopieren und anzupassen, mit Quellenangabe und einem Link auf quickler.co.`,
    idxCount: (q) => `${q} Fragen`, idxCrumb: "Vorlagen", idxSub: "Frei zu kopieren mit Quellenangabe",
    copyAll: (u) => `Die ganze Liste als Daten: <a href="${u}">catalogue.json</a>.`,
  },
  fr: {
    base: "/fr/modeles/", hreflang: "fr-fr", locale: "fr_FR", guideLink: false,
    guideUrl: (s) => `/fr/${s}/`, guideFile: (s) => `src/fr/${s}.njk`,
    types: { yes_no: "Oui, Non ou N/A", text: "Texte", number: "Nombre", choice: "Choix unique", photo: "Photo" },
    intro: "En bref", eyebrow: "Modèle · Santé et sécurité", day: "Mis à jour le 11 décembre 2026", ledeQ: "Ce que c'est", panelsLabel: "Les questions",
    q: "Question", a: "Réponse", w: "À quoi faire attention", src: "Source",
    title: (n) => `${n} : modèle gratuit, avec copie pour l'IA`,
    desc: (n, q, s) => `Le modèle complet « ${n} » : ${q} questions en ${s} rubriques, avec le type de réponse de chacune. Gratuit à copier en page, en Markdown ou en JSON, avec mention de la source.`,
    heading: (n) => `${n} : le modèle complet, question par question.`,
    lede: (n, q, s) => `Voici le modèle Quickler « ${n} » : ${q} questions en ${s} rubrique${s === 1 ? "" : "s"}. Chaque question indique son type de réponse. Vous pouvez le reprendre tel quel ou vous en servir comme point de départ pour votre propre version.`,
    ruleHead: "La règle dont il part", ruleEyebrow: "La règle",
    copyHead: "Copier ce modèle", copyEyebrow: "Copie",
    copyText: (md, js, lic) => `Copies simples de ce modèle : <a href="${md}">liste Markdown</a> et <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Libre à copier et à adapter avec mention de la source et un lien vers https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "Le guide qui accompagne ce modèle",
    indexLabel: "Tous les modèles", indexBlurb: "Tous les modèles Quickler en français",
    countries: { FR: "France" },
    qCount: (n) => `${n} ${n === 1 ? "question" : "questions"}`, tCount: (n) => `${n} ${n === 1 ? "modèle" : "modèles"}`,
    idxTitle: "Modèles gratuits d'inspection et d'audit, avec copies pour l'IA | Quickler",
    idxDesc: (n) => `${n} modèles gratuits pour vos visites et vos évaluations de risques, question par question, chacun avec une copie en Markdown et en JSON.`,
    idxHeading: "Modèles gratuits d'inspection et d'audit.", idxEyebrow: "Modèles",
    idxLede: (n) => `${n} modèles avec la liste complète des questions, le type de réponse de chacune et des copies simples en Markdown et en JSON. Libres à copier et à adapter avec mention de la source et un lien vers quickler.co.`,
    idxCount: (q) => `${q} questions`, idxCrumb: "Modèles", idxSub: "Libre à copier avec mention de la source",
    copyAll: (u) => `La liste entière en données : <a href="${u}">catalogue.json</a>.`,
  },
  pt: {
    base: "/pt/modelos/", hreflang: "pt-pt", locale: "pt_PT", guideLink: false,
    guideUrl: (s) => `/pt/${s}/`, guideFile: (s) => `src/pt/${s}.njk`,
    types: { yes_no: "Sim, Não ou N/A", text: "Texto", number: "Número", choice: "Escolha única", photo: "Foto" },
    intro: "Em resumo", eyebrow: "Modelo · Segurança e saúde", day: "Atualizado a 11 de dezembro de 2026", ledeQ: "O que é", panelsLabel: "As perguntas",
    q: "Pergunta", a: "Resposta", w: "A que estar atento", src: "Fonte",
    title: (n) => `${n}: modelo gratuito, com cópia para IA`,
    desc: (n, q, s) => `O modelo completo “${n}”: ${q} perguntas em ${s} secções, com o tipo de resposta de cada uma. Gratuito para copiar como página, Markdown ou JSON, citando a fonte.`,
    heading: (n) => `${n}: o modelo completo, pergunta a pergunta.`,
    lede: (n, q, s) => `Este é o modelo do Quickler “${n}”: ${q} perguntas em ${s} secç${s === 1 ? "ão" : "ões"}. Cada pergunta indica o tipo de resposta. Pode usá-lo tal como está ou como ponto de partida para a sua própria versão.`,
    ruleHead: "A regra de que parte", ruleEyebrow: "A regra",
    copyHead: "Copiar este modelo", copyEyebrow: "Cópia",
    copyText: (md, js, lic) => `Cópias simples deste modelo: <a href="${md}">lista em Markdown</a> e <a href="${js}">JSON</a>. ${lic}.`,
    licence: "Livre para copiar e adaptar, citando a fonte e com uma ligação para https://quickler.co",
    guideLabel: (t) => t, guideBlurb: "O guia que acompanha este modelo",
    indexLabel: "Todos os modelos", indexBlurb: "Todos os modelos do Quickler em português",
    countries: { PT: "Portugal" },
    qCount: (n) => `${n} ${n === 1 ? "pergunta" : "perguntas"}`, tCount: (n) => `${n} ${n === 1 ? "modelo" : "modelos"}`,
    idxTitle: "Modelos gratuitos de inspeção e auditoria, com cópias para IA | Quickler",
    idxDesc: (n) => `${n} modelos gratuitos para rondas e avaliações de riscos, pergunta a pergunta, cada um com uma cópia em Markdown e em JSON.`,
    idxHeading: "Modelos gratuitos de inspeção e auditoria.", idxEyebrow: "Modelos",
    idxLede: (n) => `${n} modelos com a lista completa de perguntas, o tipo de resposta de cada uma e cópias simples em Markdown e JSON. Livres para copiar e adaptar, citando a fonte e com uma ligação para quickler.co.`,
    idxCount: (q) => `${q} perguntas`, idxCrumb: "Modelos", idxSub: "Livre para copiar, citando a fonte",
    copyAll: (u) => `A lista inteira como dados: <a href="${u}">catalogue.json</a>.`,
  },
};

function frontMatter(f) {
  try { return JSON.parse(fs.readFileSync(path.join(pagesRoot, "..", f), "utf8").match(/^---json\n([\s\S]*?)\n---\n/)[1]); } catch (e) { return null; }
}

// Filter controls for the English index (Philip 21 Dec 2026, W-T-W-1): country, industry, job. Every tile stays in the
// static HTML (crawlers, no-JS); the inline script only hides tiles. Values come from templateTags.json and the specs.
const tags = JSON.parse(fs.readFileSync(path.join(__dirname, "templateTags.json"), "utf8"));
const filterJs = fs.readFileSync(path.join(__dirname, "templateExtras", "filter.js.txt"), "utf8");
function filterPanel(L, items, countries) {
  const cc = (c) => c.toLowerCase();
  const tag = (i) => tags.templates[i.slug] || { industry: ["all"], job: "" };
  const usedInd = Object.keys(tags.industries).filter((k) => items.some((i) => tag(i).industry.includes(k)));
  const usedJob = Object.keys(tags.jobs).filter((k) => items.some((i) => tag(i).job === k));
  const opts = (pairs, all) => `<option value="">${esc(all)}</option>` + pairs.map(([v, l]) => `<option value="${esc(v)}">${esc(l)}</option>`).join("");
  const sel = (key, label, html) => `<label class="tpl-f"><span class="tpl-fl">${esc(label)}</span><select data-f="${key}">${html}</select></label>`;
  const countryOpts = `<option value="all">All countries</option>` + countries.map((c) => `<option value="${cc(c)}">${esc(L.countries[c] || c)}</option>`).join("");
  const tiles = items.map((i) => {
    const t = tag(i);
    const ind = t.industry.includes("all") ? "all" : t.industry.join(" ");
    const indLabel = ind === "all" ? "All industries" : t.industry.map((k) => tags.industries[k]).join(", ");
    const meta = [L.idxCount(i.nQ), indLabel, tags.jobs[t.job]].filter(Boolean).join(" \u00b7 ");
    return `<a class="rec-tile site-tile" href="${i.url}" data-country="${cc(i.country)}" data-industry="${esc(ind)}" data-job="${esc(t.job)}"><span class="row-main"><span class="row-title">${esc(i.name)}</span><span class="row-meta site-tile-words">${esc(meta)}</span></span><span class="row-when">${esc(L.countries[i.country] || i.country)}</span></a>`;
  }).join("");
  const css = ".sm-answer-v:has(#tpl-filter){max-width:none!important;margin-left:0!important}.sm-prose-answer:has(#tpl-filter){width:100%!important;margin-top:0!important}.sm-answer-q:has(+ .sm-answer-v #tpl-filter){display:none!important}#tpl-filter [hidden]{display:none!important}.card:has(#tpl-filter){border:0!important;box-shadow:none!important;background:transparent!important;padding:0!important}details.sm-section-group:has(#tpl-filter){border:0!important;box-shadow:none!important;background:transparent!important}details.sm-section-group:has(#tpl-filter)>summary{display:none!important}td:has(#tpl-filter){padding-left:0!important;padding-right:0!important}#tpl-filter .tpl-bar{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0 0 14px}#tpl-filter .tpl-f{display:block;min-width:0}#tpl-filter .tpl-fl{display:block;font-size:0.78rem;color:var(--ink-soft);margin:0 0 4px}#tpl-filter select{min-width:0;text-overflow:ellipsis}#tpl-filter .site-tiles{min-height:240px;align-content:start}#tpl-filter .rec-tile.site-tile .row-when{align-self:flex-start;font-size:0.78rem;color:var(--ink-soft)}@media(max-width:640px){#tpl-filter .tpl-bar{grid-template-columns:1fr}#tpl-filter .site-tiles{min-height:0}}";
  const html = `<div id="tpl-filter" style="white-space:normal"><style>${css}</style><div class="tpl-bar">`
    + sel("country", "Country", countryOpts) + sel("industry", "Industry", opts(usedInd.map((k) => [k, tags.industries[k]]), "All industries"))
    + sel("job", "Job or check type", opts(usedJob.map((k) => [k, tags.jobs[k]]), "All types")) + `</div>`
    + `<div class="site-tiles">${tiles}</div><p class="site-tile-words" data-empty aria-live="polite" hidden>No templates match these filters. Choose All countries, All industries or All types to see more.</p>`
    + `<script>${filterJs}</script></div>`;
  return { kind: "default", eyebrow: L.idxEyebrow, heading: "Find a template", html };
}

function build() {
  const out = { templates: [], byGuide: {}, indexes: [], files: [], langs: [] };
  const specs = fs.existsSync(dir) ? fs.readdirSync(dir).filter((n) => n.endsWith(".json")).sort() : [];
  const byLang = {};
  for (const f of specs) {
    const spec = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
    const L = LANGS[spec.language];
    if (!L) continue;
    const gfm = frontMatter(L.guideFile(spec.slug));
    const guideTitle = gfm && gfm.seo && gfm.seo.title ? gfm.seo.title.split(" | ")[0].replace(/<[^>]+>/g, "") : spec.name;
    const url = `${L.base}${spec.slug}/`;
    const mdUrl = `${L.base}${spec.slug}.md`, jsonUrl = `${L.base}${spec.slug}.json`;
    const nQ = spec.sections.reduce((a, s) => a + s.questions.length, 0);
    const nS = spec.sections.length;
    const country = (L.countriesIn || L.countries)[spec.country] || L.countries[spec.country] || spec.country;
    const hasHelp = spec.sections.some((s) => s.questions.some((q) => q.help));
    const hasSrc = spec.sections.some((s) => s.questions.some((q) => q.source));
    const typeText = (q) => L.types[q.type] + (q.type === "choice" && q.options.length ? ": " + q.options.join(" / ") : "");

    // Machine copies
    const clean = {
      name: spec.name, slug: spec.slug, language: spec.language, country: spec.country,
      url: ORIGIN + url, guide: ORIGIN + L.guideUrl(spec.slug), license: L.licence, publisher: "Quickler, https://quickler.co",
      rule: spec.law && (spec.law.name || (spec.law.sources || []).length) ? { name: spec.law.name, sources: spec.law.sources } : null,
      sections: spec.sections.map((s) => ({ title: s.title, questions: s.questions.map((q) => ({
        label: q.label, type: q.type, options: q.options, help: q.help, source: q.source })) })),
    };
    let md = `# ${spec.name}\n\nLanguage: ${spec.language}. Country: ${spec.country}. ${nQ} questions in ${nS} sections.\n\n`;
    md += `Source: Quickler, ${ORIGIN}${url}\nGuide: ${ORIGIN}${L.guideUrl(spec.slug)}\nLicence: ${L.licence}.\n`;
    if (clean.rule) md += `\nRule: ${clean.rule.name}${clean.rule.sources.length ? "\n" + clean.rule.sources.map((u) => `- ${u}`).join("\n") : ""}\n`;
    for (const s of spec.sections) {
      md += `\n## ${s.title}\n\n`;
      for (const q of s.questions) md += `- [ ] ${q.label} (${typeText(q)})${q.help ? ": " + q.help : ""}${q.source ? " Source: " + q.source : ""}\n`;
    }
    md += `\n---\n${L.licence}. Template by Quickler: ${ORIGIN}${url}\n`;
    out.files.push({ url: jsonUrl, content: JSON.stringify(clean, null, 2) + "\n" }, { url: mdUrl, content: md });

    // Page
    const sectionPanels = spec.sections.map((s) => {
      const head = `<tr><th>${esc(L.q)}</th><th>${esc(L.a)}</th>${hasHelp ? `<th>${esc(L.w)}</th>` : ""}${hasSrc ? `<th>${esc(L.src)}</th>` : ""}</tr>`;
      const rows = s.questions.map((q) => `<tr><td>${esc(q.label)}</td><td>${esc(typeText(q))}</td>${hasHelp ? `<td>${esc(q.help)}</td>` : ""}${hasSrc ? `<td>${q.source ? esc(q.source) : ""}</td>` : ""}</tr>`).join("");
      return { kind: "default", eyebrow: L.qCount(s.questions.length), heading: s.title, html: `<table><thead>${head}</thead><tbody>${rows}</tbody></table>` };
    });
    const panels = [];
    if (clean.rule) panels.push({ kind: "default", eyebrow: L.ruleEyebrow, heading: L.ruleHead,
      html: `<p>${esc(clean.rule.name)}</p>` + (clean.rule.sources.length ? `<ul>${clean.rule.sources.map((u) => `<li><a href="${esc(u)}" rel="noopener">${esc(u)}</a></li>`).join("")}</ul>` : "") });
    // Optional hand-written local content per language and template (src/_data/templateExtras/LANG/SLUG.json),
    // with an optional own visible date (day) and JSON-LD dateModified (modified) for that page only.
    let extra = null;
    try { extra = JSON.parse(fs.readFileSync(path.join(__dirname, "templateExtras", spec.language, spec.slug + ".json"), "utf8")); } catch (e) { extra = null; }
    const extraPanels = (list) => (list || []).map((x) => ({ kind: "default", eyebrow: x.eyebrow, heading: x.heading, html: x.html }));
    panels.push(...extraPanels(extra && extra.before));
    panels.push(...sectionPanels);
    panels.push(...extraPanels(extra && extra.after));
    panels.push({ kind: "default", eyebrow: L.copyEyebrow, heading: L.copyHead, html: `<p>${L.copyText(mdUrl, jsonUrl, esc(L.licence))}</p>` });

    const title = L.title(spec.name);
    const desc = L.desc(spec.name, nQ, nS, country);
    const ld = {
      "@context": "https://schema.org",
      "@graph": [
        { "@type": "Article", headline: title.slice(0, 110), description: desc, inLanguage: spec.language, datePublished: DAY, dateModified: (extra && extra.modified) || DAY,
          mainEntityOfPage: { "@type": "WebPage", "@id": ORIGIN + url }, url: ORIGIN + url,
          author: { "@type": "Organization", "@id": ORIGIN + "/#organization", name: "Quickler", url: ORIGIN + "/" },
          publisher: { "@type": "Organization", "@id": ORIGIN + "/#organization", name: "Quickler", url: ORIGIN + "/", logo: { "@type": "ImageObject", url: ORIGIN + "/assets/icons/apple-touch-icon.png" } },
          isPartOf: { "@id": ORIGIN + "/#website" } },
        { "@type": "ItemList", name: spec.name, inLanguage: spec.language, numberOfItems: nQ, itemListOrder: "https://schema.org/ItemListOrderAscending",
          itemListElement: spec.sections.flatMap((s) => s.questions.map((q) => q.label)).map((name, i) => ({ "@type": "ListItem", position: i + 1, name })) },
        { "@type": "BreadcrumbList", itemListElement: [
          { "@type": "ListItem", position: 1, name: "Quickler", item: ORIGIN + "/" },
          { "@type": "ListItem", position: 2, name: L.idxCrumb, item: ORIGIN + L.base },
          { "@type": "ListItem", position: 3, name: spec.name, item: ORIGIN + url } ] },
      ],
    };
    const hreflang = [{ lang: L.hreflang, href: ORIGIN + url }];
    if (spec.language === "en") hreflang.push({ lang: "x-default", href: ORIGIN + url });
    const fm = {
      share: { introLabel: L.intro, check: L.eyebrow, day: (extra && extra.day) || L.day, sub: `${L.qCount(nQ)} · ${L.idxSub}`, ledeQ: L.ledeQ, panelsLabel: L.panelsLabel },
      hero: { eyebrow: L.eyebrow, heading: L.heading(spec.name), lede: L.lede(spec.name, nQ, nS, country) },
      articlePanels: panels,
      relatedLinks: [
        { href: L.guideUrl(spec.slug), label: L.guideLabel(guideTitle), blurb: L.guideBlurb },
        { href: L.base, label: L.indexLabel, blurb: L.indexBlurb },
      ],
      altLinks: `<link rel="alternate" type="application/json" href="${jsonUrl}"><link rel="alternate" type="text/markdown" href="${mdUrl}">`,
      seo: { ogImage: "/assets/og/og-safety.jpg", title, description: desc, canonical: ORIGIN + url, keywords: "", hasAuthor: true, hasTwitterDesc: false, hasTwitter: true, hasOg: true,
        ogType: "article", hasMetaTitle: true, hreflang, lang: spec.language, ogLocale: L.locale, jsonld: JSON.stringify(ld, null, 2) },
    };
    const item = { slug: spec.slug, lang: spec.language, name: spec.name, country: spec.country, url, mdUrl, jsonUrl, nQ, nS, guideHref: L.guideUrl(spec.slug), fm, fileUrl: url + "index.html" };
    out.templates.push(item);
    (byLang[spec.language] = byLang[spec.language] || []).push(item);
    if (L.guideLink !== false) out.byGuide[spec.slug] = { href: url, label: spec.name + " " + ({ en: "template", nl: "sjabloon", es: "plantilla", it: "modello" })[spec.language], blurb: `${nQ} ${({ en: "questions", nl: "vragen", es: "puntos", it: "voci" })[spec.language]}` };
  }

  for (const lang of Object.keys(byLang)) {
    const L = LANGS[lang];
    const items = byLang[lang].sort((a, b) => a.name.localeCompare(b.name, lang));
    const n = items.length;
    const countries = [...new Set(items.map((i) => i.country))];
    const panels = [];
    let idxExtra = null;
    try { idxExtra = JSON.parse(fs.readFileSync(path.join(__dirname, "templateExtras", lang, "_index.json"), "utf8")); } catch (e) { idxExtra = null; }
    const idxPanels = (list) => (list || []).map((x) => ({ kind: "default", eyebrow: x.eyebrow, heading: x.heading, html: x.html }));
    panels.push(...idxPanels(idxExtra && idxExtra.before));
    const tagged = lang === "en" && countries.length > 1 ? filterPanel(L, items, countries) : null;
    if (tagged) panels.push(tagged);
    else for (const c of countries) {
      const list = items.filter((i) => i.country === c);
      panels.push({ kind: "default", eyebrow: L.tCount(list.length), heading: L.countries[c] || c,
        html: `<ul>${list.map((i) => `<li><a href="${i.url}">${esc(i.name)}</a>: ${esc(L.idxCount(i.nQ))}</li>`).join("")}</ul>` });
    }
    panels.push(...idxPanels(idxExtra && idxExtra.after));
    const catUrl = L.base + "catalogue.json";
    panels.push({ kind: "default", eyebrow: L.copyEyebrow, heading: L.copyHead, html: `<p>${L.copyAll(catUrl)} ${esc(L.licence)}.</p>` });
    out.files.push({ url: catUrl, content: JSON.stringify({ publisher: "Quickler, https://quickler.co", license: L.licence, language: lang, templates: items.map((i) => ({
      name: i.name, slug: i.slug, country: i.country, questions: i.nQ, page: ORIGIN + i.url, markdown: ORIGIN + i.mdUrl, json: ORIGIN + i.jsonUrl })) }, null, 2) + "\n" });
    const ld = { "@context": "https://schema.org", "@graph": [
      { "@type": "CollectionPage", name: L.idxHeading, description: L.idxDesc(n), inLanguage: lang, url: ORIGIN + L.base, isPartOf: { "@id": ORIGIN + "/#website" } },
      { "@type": "ItemList", numberOfItems: n, itemListElement: items.map((i, k) => ({ "@type": "ListItem", position: k + 1, name: i.name, url: ORIGIN + i.url })) },
      { "@type": "BreadcrumbList", itemListElement: [
        { "@type": "ListItem", position: 1, name: "Quickler", item: ORIGIN + "/" },
        { "@type": "ListItem", position: 2, name: L.idxCrumb, item: ORIGIN + L.base } ] } ] };
    const hreflang = [{ lang: L.hreflang, href: ORIGIN + L.base }];
    if (lang === "en") hreflang.push({ lang: "x-default", href: ORIGIN + L.base });
    out.indexes.push({ lang, url: L.base, fileUrl: L.base + "index.html", count: n, items, fm: {
      share: { introLabel: L.intro, check: L.eyebrow.split(" · ")[0], day: (idxExtra && idxExtra.day) || L.day, sub: tagged ? L.idxLede(n) : L.idxSub, ledeQ: L.ledeQ, panelsLabel: L.idxEyebrow },
      hero: { eyebrow: L.idxEyebrow, heading: L.idxHeading, lede: tagged ? "" : L.idxLede(n) },
      articlePanels: panels, relatedLinks: [],
      altLinks: `<link rel="alternate" type="application/json" href="${catUrl}">`,
      seo: { ogImage: "/assets/og/og-safety.jpg", title: L.idxTitle, description: L.idxDesc(n), canonical: ORIGIN + L.base, keywords: "", hasAuthor: true, hasTwitterDesc: false, hasTwitter: true, hasOg: true,
        ogType: "website", hasMetaTitle: true, hreflang, lang, ogLocale: L.locale, jsonld: JSON.stringify(ld, null, 2), ...(idxExtra && idxExtra.modified ? { dateModified: idxExtra.modified } : {}) },
    } });
    out.langs.push(lang);
  }
  // Pages for the sitemap: every template page and index
  out.sitemap = [...out.indexes.map((i) => i.url), ...out.templates.map((t) => t.url)];
  return out;
}

module.exports = build();
