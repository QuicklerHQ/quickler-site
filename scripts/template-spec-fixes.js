// Editorial fixes applied to the Check specs when src/_data/templateSpecs is built (4 Dec 2026 review).
// Each fix asserts that it matched, so a changed source spec shows up as an error, not a silent skip.
const find = (spec, label) => {
  for (const s of spec.sections) { const i = s.questions.findIndex((q) => q.label === label); if (i >= 0) return { s, i, q: s.questions[i] }; }
  throw new Error(`${spec.slug}: question not found: ${label}`);
};
const rename = (spec, from, to) => { find(spec, from).q.label = to; };
const Q = (label, type, options) => ({ label, type, options: options || [], help: "", source: "" });
const replace = (spec, label, list) => { const f = find(spec, label); f.s.questions.splice(f.i, 1, ...list); };
const sec = (spec, title) => { const s = spec.sections.find((x) => x.title === title); if (!s) throw new Error(`${spec.slug}: section not found: ${title}`); return s; };

const FIXES = {
  "safe-work-method-statement-swms-au"(spec) {
    spec.law = {
      name: "Model WHS Regulations, regs 291 and 299 to 303, as in the Work Health and Safety Regulation 2011 (Qld). In Victoria: Occupational Health and Safety Regulations 2017, and the WorkSafe Victoria page on safe work method statements.",
      sources: [...spec.law.sources, "https://www.legislation.vic.gov.au/in-force/statutory-rules/occupational-health-and-safety-regulations-2017"],
    };
    replace(spec, "Person conducting the business or undertaking and who is preparing the SWMS", [
      Q("Person conducting the business or undertaking (PCBU)", "text"), Q("Who is preparing the SWMS", "text")]);
    const f = find(spec, "Which high risk construction work applies (reg 291)");
    const yn = {
      "Fall of more than 2 m": "Does the work include a fall of more than 2 m?",
      "Trench or shaft deeper than 1.5 m": "Does the work include a trench or shaft deeper than 1.5 m?",
      "Energised electrical services": "Does the work involve energised electrical services?",
      "Powered mobile plant area": "Does the work take place in an area with powered mobile plant?",
      "Traffic corridor": "Does the work take place in or near a traffic corridor?",
      "Confined space": "Does the work include a confined space?",
      "Asbestos": "Does the work involve asbestos?",
      "Demolition or temporary support": "Does the work include demolition or temporary support of structures?",
    };
    replace(spec, f.q.label, [...f.q.options.filter((o) => yn[o]).map((o) => Q(yn[o], "yes_no")),
      Q("Any other high risk construction work (describe)", "text")]);
    replace(spec, "Notes and photos of any breach or change", [Q("Notes on any breach or change", "text"), Q("Photo of any breach or change", "photo")]);
  },
  "whs-risk-assessment-risk-register-au"(spec) {
    spec.law = {
      name: "Model WHS Regulations, regs 34 to 38, and WHS Act, ss 17 to 19 and 47 to 49, as in the Queensland texts. Safe Work Australia model code of practice: How to manage work health and safety risks. In Victoria: Occupational Health and Safety Act 2004 and Occupational Health and Safety Regulations 2017.",
      sources: [...spec.law.sources, "https://www.safeworkaustralia.gov.au/law-and-regulation/codes-practice",
        "https://www.legislation.vic.gov.au/in-force/acts/occupational-health-and-safety-act-2004",
        "https://www.legislation.vic.gov.au/in-force/statutory-rules/occupational-health-and-safety-regulations-2017"],
    };
  },
  "wsh-risk-assessment-risk-management-regulations-sg"(spec) {
    spec.law.name = "Workplace Safety and Health (Risk Management) Regulations (Rg 8), regs 2 to 8, in the version in force from 1 January 2025. Ministry of Manpower (MOM) page on risk management.";
  },
  "rie-risico-inventarisatie-en-evaluatie"(spec) {
    const q1 = find(spec, "Hoe ernstig zijn de gevolgen?").q;
    q1.options = q1.options.map((o) => (o === "Middel" ? "Gemiddeld" : o));
    const q2 = find(spec, "Welke toetsroute geldt?").q;
    q2.options = q2.options.map((o) => (o.startsWith("Maximaal 40 uur") ? "Totaal niet meer dan 40 arbeidsuren per week" : o));
  },
  "ppe-hazard-assessment-certification-us"(spec) {
    spec.sections = spec.sections.filter((s) => s.title !== "Hazard categories found");
    const s = sec(spec, "Sources observed");
    s.title = "Hazards in the workplace";
    s.questions = [
      Q("Is there an impact hazard (sources of motion such as machinery, moving particles or collisions, or falling or dropped objects)?", "yes_no"),
      Q("Is there a penetration hazard (sharp objects that could pierce feet or cut hands)?", "yes_no"),
      Q("Is there a compression hazard (rolling or pinching objects, roll-over)?", "yes_no"),
      Q("Is there a chemical hazard (chemical exposures)?", "yes_no"),
      Q("Is there a heat hazard (sources of high temperature)?", "yes_no"),
      Q("Is there a harmful dust hazard (sources of harmful dust)?", "yes_no"),
      Q("Is there a light radiation hazard (welding, cutting, furnaces)?", "yes_no"),
      Q("Is there an electrical hazard?", "yes_no"),
      Q("Has injury and accident data been reviewed?", "yes_no"),
      Q("Photo of each hazard", "photo"),
    ];
    rename(spec, "Any defective or damaged PPE in use?", "Free of defective or damaged PPE in use?");
  },
  "forklift-daily-inspection-checklist-us"(spec) {
    rename(spec, "Fluid leaks under or on the truck", "Free of fluid leaks under or on the truck?");
    rename(spec, "Any unusual noise or vibration?", "Free of unusual noise or vibration?");
    rename(spec, "Condition found that adversely affects safety?", "Free of any condition that adversely affects safety?");
  },
  "scaffold-inspection-competent-person-us"(spec) {
    rename(spec, "Any damaged, bent or missing components?", "Free of damaged, bent or missing components?");
  },
  "lockout-tagout-periodic-inspection-us"(spec) {
    rename(spec, "Retraining needed?", "Is everyone following the procedure correctly, with no retraining needed?");
  },
  "fire-extinguisher-monthly-annual-checks-us"(spec) {
    spec.name = "Fire extinguisher monthly and annual checks";
    rename(spec, "Dry chemical stored pressure on a 12-year test: date last emptied and maintained",
      "Stored-pressure dry chemical extinguisher that needs a 12-year hydrostatic test: date it was last emptied and maintained (every 6 years)");
  },
  "lone-worker-check-in-software-uk"(spec) {
    rename(spec, "Any incident or near miss, including abuse or violence, since the last record?", "Free of any incident or near miss, including abuse or violence, since the last record?");
  },
  "legionella-water-check-schools-uk"(spec) {
    rename(spec, "Any outlet that is too cool, stagnant or not working?", "Free of outlets that are too cool, stagnant or not working?");
  },
  "cqc-compliance-audit-checklist-uk"(spec) {
    rename(spec, "Are there any wet floors, obstructions or unsafe areas?", "Free of wet floors, obstructions and unsafe areas?");
  },
};
module.exports = (spec) => { if (FIXES[spec.slug]) FIXES[spec.slug](spec); return spec; };
