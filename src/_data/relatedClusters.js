// Topical clusters for internal linking. Each cluster is a family of related
// workflow pages; the story layout auto-injects a "Related workflows" cards
// block linking a page to a few siblings in its cluster. This spreads internal
// link equity (PageRank) and tells Google which pages form a topic group -- the
// single biggest on-page lever for a young site whose pages were previously
// islands with zero cross-links.
//
// Keyed by page fileSlug (filename without .njk). A page only gets a block if
// its slug appears in exactly one cluster here. Titles are the human label
// shown on the card; kept short. Add a page to a cluster to wire it in.

const clusters = {
  electrical: {
    label: "Electrical compliance",
    pages: [
      ["eicr-software-uk", "EICR software"],
      ["eicr-checklist-uk", "EICR checklist"],
      ["eicr-codes-explained-uk", "EICR codes explained"],
      ["eicr-certificate-template-uk", "EICR certificate template"],
      ["eicr-rental-property-uk", "EICR for rentals"],
      ["eicr-from-whatsapp", "EICR from WhatsApp"],
      ["pat-testing-software-uk", "PAT testing software"],
      ["epc-assessor-report-app-uk", "EPC assessor app"],
      ["ev-charger-installation-report-uk", "EV charger reports"],
      ["solar-pv-commissioning-report-uk", "Solar PV commissioning"],
      ["battery-storage-inspection-report-uk", "Battery storage reports"],
    ],
  },
  gas: {
    label: "Gas safety",
    pages: [
      ["cp12-gas-safety-software-uk", "CP12 software"],
      ["cp12-report-template-uk", "CP12 template"],
      ["cp12-gas-safety-whatsapp", "CP12 from WhatsApp"],
      ["gas-engineer-field-reporting", "Gas engineer reporting"],
      ["heat-pump-commissioning-checklist-uk", "Heat pump commissioning"],
      ["hvac-commissioning-form-template-uk", "HVAC commissioning form"],
    ],
  },
  fleet: {
    label: "Fleet and vehicle checks",
    pages: [
      ["van-check-app-uk", "Van check app"],
      ["van-defect-report-uk", "Van defect report"],
      ["van-safety-check-template", "Van safety template"],
      ["dvsa-walkaround-check-free-template-uk", "DVSA walkaround check"],
    ],
  },
  care: {
    label: "Care and CQC",
    pages: [
      ["care-home-compliance-software-uk", "Care home compliance software"],
      ["audit-management-system-care-homes-uk", "Audit management system for care"],
      ["best-care-home-audit-software-uk", "Best care home audit software"],
      ["care-home-compliance-case-study-uk", "Care compliance case study"],
      ["care-home-audit-software-uk", "Care home audit software"],
      ["care-home-compliance-checklist-monthly-uk", "Monthly compliance checklist"],
      ["cqc-compliance-audit-checklist-uk", "CQC audit checklist"],
      ["cqc-compliance-software-england", "CQC compliance software"],
      ["care-home-health-safety-audit-uk", "Care home H&S audit"],
      ["safeguarding-audit-care-home-uk", "Safeguarding audit"],
      ["accident-incident-riddor-care-home-uk", "RIDDOR in care"],
      ["care-plan-audit-review-uk", "Care plan audit"],
      ["staff-training-supervision-matrix-care-uk", "Training & supervision matrix"],
      ["manager-walk-round-paperwork-uk", "Manager walk-round paperwork"],
      ["ipc-audit-care-home-uk", "IPC audit"],
      ["care-home-kitchen-food-hygiene-audit-uk", "Kitchen food hygiene audit"],
      ["hiqa-compliance-software-ireland", "HIQA compliance (Ireland)"],
      ["care-inspectorate-wales-compliance-software", "CIW compliance (Wales)"],
      ["rqia-compliance-software-northern-ireland", "RQIA compliance (NI)"],
      ["cqc-mock-inspection-small-care-home-uk", "CQC mock for a small home"],
    ],
  },
  construction: {
    label: "Construction and site safety",
    pages: [
      ["construction-site-inspection-report-uk", "Site inspection report"],
      ["site-inspection-app-uk", "Site inspection app"],
      ["construction-phase-plan-template-uk", "Construction phase plan template"],
      ["rams-template-uk", "RAMS template"],
      ["snagging-app-uk", "Snagging app"],
      ["construction-daily-report-app-uk", "Daily site report"],
      ["site-safety-inspection-uk", "Site safety inspection"],
      ["near-miss-reporting-construction-uk", "Near-miss reporting"],
      ["h-and-s-site-walkround-checklist-uk", "H&S site walkround"],
      ["how-to-write-site-inspection-report-uk", "Writing a site report"],
      ["excavation-inspection-checklist-uk", "Excavation inspection"],
      ["ladder-inspection-checklist-uk", "Ladder inspection"],
    ],
  },
  survey: {
    label: "Surveying and property",
    pages: [
      ["building-survey-report-app-uk", "Building survey app"],
      ["surveyor-site-report-software-uk", "Surveyor report software"],
      ["dilapidations-schedule-of-condition-uk", "Dilapidations"],
      ["property-maintenance-inspection-report-uk", "Property maintenance"],
      ["flood-risk-survey-app-uk", "Flood risk survey"],
    ],
  },
  insurance: {
    label: "Insurance surveys",
    pages: [
      ["insurance-risk-survey-report-uk", "Insurance risk survey"],
      ["insurance-survey-software-uk", "Insurance survey software"],
      ["fire-risk-assessment-insurance-uk", "Fire risk assessment"],
      ["plant-machinery-insurance-inspection-uk", "Plant machinery insurance"],
      ["property-risk-assessment-insurance-uk", "Property risk assessment"],
      ["loss-adjuster-site-report-app-uk", "Loss adjuster reports"],
    ],
  },
  retail: {
    label: "Retail and hospitality",
    pages: [
      ["retail-store-audit-app-uk", "Retail store audit"],
      ["retail-health-safety-inspection-uk", "Retail H&S inspection"],
      ["retail-fire-safety-check-uk", "Retail fire safety"],
      ["merchandising-compliance-audit-uk", "Merchandising audit"],
      ["opening-closing-checklist-app-uk", "Opening/closing checklist"],
      ["hotel-room-inspection-app-uk", "Hotel room inspection"],
      ["pub-cellar-safety-checklist-uk", "Pub cellar safety"],
    ],
  },
  food: {
    label: "Food safety",
    pages: [
      ["food-safety-audit-app-uk", "Food safety audit"],
      ["food-retail-hygiene-audit-uk", "Food retail hygiene"],
      ["haccp-checklist-app-uk", "HACCP checklist"],
    ],
  },
  plant: {
    label: "Plant and machinery",
    pages: [
      ["forklift-inspection-checklist-uk", "Forklift inspection"],
      ["machine-safety-inspection-checklist-uk", "Machine safety"],
      ["conveyor-inspection-checklist-uk", "Conveyor inspection"],
      ["rigging-inspection-report-uk", "Rigging inspection"],
      ["permit-to-work-system-app-uk", "Permit to work"],
      ["confined-space-entry-log-app-uk", "Confined space log"],
      ["racking-inspection-checklist-uk", "Racking inspection"],
    ],
  },
  quarry: {
    label: "Quarry and extractives",
    pages: [
      ["quarry-inspection-software-uk", "Quarry inspection"],
      ["quarry-plant-inspection-checklist-uk", "Quarry plant checklist"],
      ["mines-quarries-safety-audit-uk", "Mines and quarries audit"],
      ["tip-tailings-inspection-report-uk", "Tip and tailings"],
    ],
  },
  school: {
    label: "Schools and premises",
    pages: [
      ["school-premises-inspection-software-uk", "School premises inspection"],
      ["school-health-safety-audit-uk", "School H&S audit"],
      ["safeguarding-audit-template-schools-early-years-uk", "Safeguarding audit template"],
      ["school-fire-safety-record-uk", "School fire safety"],
      ["asbestos-management-check-schools-uk", "School asbestos check"],
      ["legionella-water-check-schools-uk", "School legionella check"],
      ["legionella-risk-assessment-template-landlords-uk", "Landlord legionella assessment"],
      ["playground-equipment-inspection-uk", "Playground inspection"],
      ["school-caretaker-daily-checks-uk", "Caretaker daily checks"],
    ],
  },
  telecoms: {
    label: "Telecoms and data",
    pages: [
      ["telecoms-inspection-software-uk", "Telecoms inspection"],
      ["antenna-rf-safety-audit-uk", "Antenna RF safety"],
      ["mast-tower-inspection-checklist-uk", "Mast and tower inspection"],
      ["structured-cabling-test-report-uk", "Structured cabling test"],
      ["fibre-installation-sign-off-app-uk", "Fibre installation sign-off"],
      ["comms-room-inspection-checklist-uk", "Comms room inspection"],
      ["data-centre-audit-software-uk", "Data centre audit"],
      ["cctv-access-control-inspection-uk", "CCTV and access control"],
      ["it-asset-audit-app-uk", "IT asset audit"],
    ],
  },
  environment: {
    label: "Environment and quality",
    pages: [
      ["environmental-inspection-software-uk", "Environmental inspection"],
      ["environmental-permit-compliance-audit-uk", "Environmental permit audit"],
      ["iso-14001-audit-checklist-uk", "ISO 14001 audit"],
      ["carbon-energy-audit-app-uk", "Carbon and energy audit"],
      ["waste-duty-of-care-audit-uk", "Waste duty of care"],
      ["spill-response-inspection-report-uk", "Spill response"],
      ["capa-corrective-action-tracking-uk", "CAPA tracking"],
      ["layered-process-audit-app-uk", "Layered process audit"],
      ["layered-process-audit-checklist-uk", "Layered process audit checklist"],
      ["factory-audit-software-uk", "Factory audit"],
      ["5s-workplace-audit-app-uk", "5S workplace audit"],
    ],
  },
  farm: {
    label: "Farm and rural",
    pages: [
      ["farm-risk-assessment-app-uk", "Farm risk assessment"],
      ["farm-safety-inspection-app-uk", "Farm safety inspection"],
      ["farm-machinery-inspection-checklist-uk", "Farm machinery check"],
      ["livestock-transport-check-uk", "Livestock transport"],
      ["slurry-store-inspection-uk", "Slurry store inspection"],
      ["red-tractor-assurance-records-uk", "Red Tractor records"],
    ],
  },
  fire: {
    label: "Fire safety",
    pages: [
      ["fire-safety-checklist-business-uk", "Fire safety checklist"],
      ["fire-risk-assessment-software-uk", "Fire risk assessment app"],
      ["weekly-fire-alarm-test-log-uk", "Weekly fire alarm test log"],
      ["fire-door-inspection-checklist-uk", "Fire door inspection"],
      ["retail-fire-safety-check-uk", "Retail fire safety"],
      ["school-fire-safety-record-uk", "School fire safety"],
      ["nursery-fire-drill-evacuation-log-uk", "Nursery fire drill log"],
    ],
  },
  alternatives: {
    label: "Compare and switch",
    pages: [
      ["iauditor-alternative-uk", "iAuditor alternative"],
      ["safetyculture-alternative-uk", "SafetyCulture alternative"],
      ["mitti-alternative-uk", "Mitti alternative"],
      ["goaudits-alternative-uk", "GoAudits alternative"],
      ["fluix-alternative-uk", "Fluix alternative"],
      ["truecontext-alternative-uk", "TrueContext alternative"],
      ["jotform-alternative-uk", "Jotform alternative"],
      ["fulcrumapp-alternative-uk", "Fulcrum alternative"],
      ["lumiform-alternative-uk", "Lumiform alternative"],
      ["fleetcheck-alternative-uk", "FleetCheck alternative"],
      ["simpro-alternative-uk", "SimPro alternative"],
      ["joblogic-alternative-uk", "Joblogic alternative"],
      ["fergus-alternative-uk", "Fergus alternative"],
      ["fieldwire-alternative-uk", "Fieldwire alternative"],
      ["fleetping-alternative-uk", "FleetPing alternative"],
      ["popprobe-alternative-uk", "POPProbe alternative"],
      ["clue-alternative-uk", "Clue alternative"],
      ["iauditor-cost-uk", "iAuditor cost"],
      ["how-to-replace-iauditor-uk", "Replace iAuditor"],
      ["no-subscription-compliance", "Only pay for the phone numbers doing checks"],
    ],
  },
  scotland: {
    label: "Care Inspectorate (Scotland)",
    pages: [
      ["care-home-compliance-software-scotland", "Care home compliance (Scotland)"],
      ["care-inspectorate-compliance-software-scotland", "Care Inspectorate compliance software"],
      ["care-inspectorate-self-evaluation-scotland", "Care Inspectorate self-evaluation"],
      ["care-inspectorate-mock-inspection-checklist-scotland", "Mock inspection checklist"],
      ["care-at-home-housing-support-audit-scotland", "Care at home and housing support"],
      ["care-inspectorate-self-evaluation-template-scotland", "Self-evaluation template"],
      ["care-inspectorate-grades-explained-scotland", "Grades 1 to 6 explained"],
      ["care-inspectorate-annual-return-scotland", "Annual return"],
      ["care-inspectorate-complaints-notifications-scotland", "Complaints and notifications"],
      ["care-inspectorate-elc-inspection-checklist-scotland", "ELC inspection checklist"],
    ],
  },
  essays: {
    label: "Essays",
    pages: [
      ["the-report-written-from-memory", "The report written from memory"],
      ["what-an-inspection-is-really-testing", "What an inspection is really testing"],
      ["why-the-app-doesnt-get-opened", "Why the app doesn't get opened"],
      ["five-regulators-one-job-british-isles", "Five regulators, one job"],
    ],
  },
  coshh: {
    label: "COSHH",
    pages: [
      ["coshh-risk-assessment-field-teams-uk", "COSHH guide for field teams"],
      ["coshh-assessment-from-safety-data-sheet-uk", "COSHH from a safety data sheet"],
      ["coshh-register-construction-site-uk", "COSHH register for construction"],
      ["coshh-assessment-template-word-pdf-uk", "COSHH template: Word, PDF or voice"],
      ["coshh-risk-assessment-example-uk", "COSHH risk assessment example"],
      ["coshh-cleaning-firms-uk", "COSHH for cleaning firms"],
      ["coshh-care-homes-schools-uk", "COSHH in care homes and schools"],
      ["coshh-assessment-review-how-often-uk", "How often to review COSHH"],
    ],
  },
  general: {
    label: "Field compliance",
    pages: [
      ["inspection-software-uk-sme", "Inspection software for SMEs"],
      ["field-reporting-software-uk", "Field reporting software"],
      ["inspection-report-software-uk", "Inspection report software"],
      ["compliance-audit-software-uk", "Compliance audit software"],
      ["health-and-safety-audit-software-uk", "Health and safety audit software"],
      ["compliance-software-uk-trades", "Compliance software for trades"],
      ["inspection-report-template-uk", "Inspection report template"],
      ["inspection-checklist-software-any-trade", "Checklist software"],
      ["risk-assessment-software-uk-sme", "Risk assessment software"],
      ["rams-template-uk", "RAMS template"],
      ["risk-assessment-matrix-template-uk", "Risk assessment matrix template"],
      ["lone-worker-check-in-software-uk", "Lone worker check-in"],
      ["contractor-compliance-audit-uk", "Contractor compliance"],
      ["internal-audit-checklist-app-uk", "Internal audit checklist"],
      ["facilities-management-inspection-software-uk", "Facilities management"],
      ["voice-notes-site-reports-uk", "Voice-note reporting"],
      ["uk-compliance-inspection-frequency-guide", "Inspection frequency guide"],
      ["hse-inspection-checklist-uk", "HSE inspection checklist"],
      ["workplace-health-safety-checklist-uk", "Workplace H&S checklist"],
      ["dse-workstation-assessment-checklist-uk", "DSE workstation assessment"],
    ],
  },
};

// Invert to a slug -> {clusterLabel, related:[{href,title}]} lookup, capping
// related links at 5 per page (enough for equity flow, not a link farm).
module.exports = function () {
  const bySlug = {};
  for (const key of Object.keys(clusters)) {
    const { label, pages } = clusters[key];
    for (const [slug] of pages) {
      const related = pages
        .filter(([s]) => s !== slug)
        .slice(0, 5)
        .map(([s, title]) => ({ href: `/pages/${s}.html`, title }));
      if (related.length) bySlug[slug] = { label, related };
    }
  }
  return bySlug;
};
