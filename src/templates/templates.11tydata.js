// Template-library pages: each page is one item of templateLib (alias t); its front matter is computed from t.fm.
const pick = (k) => (d) => (d.t && d.t.fm ? d.t.fm[k] : undefined);
module.exports = {
  layout: "layouts/story.njk",
  appMode: "share",
  bodyClass: "page-story",
  eleventyComputed: {
    share: pick("share"), hero: pick("hero"), articlePanels: pick("articlePanels"),
    relatedLinks: pick("relatedLinks"), altLinks: pick("altLinks"), seo: pick("seo"),
  },
};
