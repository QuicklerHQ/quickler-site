// Build-time next live demo date, so the static HTML shows a sensible date without JavaScript.
const { nextDemo } = require("../../js/live-demo.js");
module.exports = () => ({
  ...nextDemo(),
  meet: "https://meet.google.com/dok-tttc-nvz",
  phone: "01382 797 737",
  tel: "tel:+441382797737",
});
