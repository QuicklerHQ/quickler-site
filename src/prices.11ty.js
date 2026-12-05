// Machine-readable price list for billing (Website chat, 5 Dec 2026): the exact monthly and yearly
// figure the site shows in each currency, built from the one setting (src/_data/pricing.js) and the
// committed rates (src/_data/fxrates.json) by the same code as every page (tools/price.js).
const P = require("../tools/price.js");
module.exports = class {
  data() { return { permalink: "/prices.json", eleventyExcludeFromCollections: true }; }
  render() {
    const curs = Object.keys(P.fx.rates).filter((c) => P.monthIn(c) != null).sort();
    const prices = { GBP: { month: P.setting.gbp_month, year: P.setting.gbp_year } };
    for (const c of curs) if (c !== "GBP") prices[c] = { month: P.monthIn(c), year: P.baseIn(c, "year") };
    return JSON.stringify({
      setting_gbp: { month: P.setting.gbp_month, year: P.setting.gbp_year },
      rates_date: P.fx.date, rates_source: P.fx.source,
      rule: "month = gbp_month x rate, rounded half-up to the largest of 1,5,10,50,100,500,1000,5000,10000,50000 that is at most 1.5% of it; year = month x 10",
      prices }, null, 1) + "\n";
  }
};
