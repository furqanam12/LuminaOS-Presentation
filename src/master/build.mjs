import { readFileSync, writeFileSync, statSync } from "node:fs";
const FONTS = process.env.INTER_FONTS || "fonts/";
let css = "";
for (const w of [400, 500, 600, 700, 800]) {
  const b = readFileSync(FONTS + "inter-latin-" + w + "-normal.woff2").toString("base64");
  css += '@font-face{font-family:"Deck Inter";font-style:normal;font-weight:' + w + ';font-display:block;src:url(data:font/woff2;base64,' + b + ') format("woff2")}\n';
}
let html = readFileSync("deck.src.html", "utf8");
const endurance = readFileSync("endurance.js", "utf8");
html = html.replace("/*FONTS*/", css);
html = html.replace("/*ENDURANCE-DATA*/", endurance);

/* data files -> inline JS vars (single source of truth) */
const DATA = { notes: "NOTES", urdu: "URDU", facts: "FACTS", appendix: "APPENDIX", quiz: "QUIZ", gate: "GATE", apps: "APPS", release: "RELEASE" };
for (const [file, varname] of Object.entries(DATA)) {
  const marker = "/*DATA:" + file + "*/";
  if (!html.includes(marker)) { console.error("missing marker " + marker); process.exit(1); }
  const json = JSON.stringify(JSON.parse(readFileSync("data/" + file + ".json", "utf8")));
  html = html.replace(marker, "var " + varname + " = " + json + ";");
}
if (/\/\*DATA:[a-z]+\*\//.test(html)) { console.error("unreplaced data marker"); process.exit(1); }

const used = new Set();
html = html.replace(/\{\{IMG:([a-z0-9-]+)\}\}/g, (m, name) => {
  used.add(name);
  const b = readFileSync("img/" + name + ".webp").toString("base64");
  return "data:image/webp;base64," + b;
});
writeFileSync("luminaos-master-40.html", html);
console.log("luminaos-master-40.html", statSync("luminaos-master-40.html").size, "bytes; images:", [...used].join(", "));
