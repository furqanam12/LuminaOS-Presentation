import {
  existsSync,
  mkdirSync,
  mkdtempSync,
  readdirSync,
  readFileSync,
  writeFileSync,
} from "node:fs";
import { homedir, tmpdir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const usage =
  "usage: node verify-deck.mjs <deck.html> <out-dir> [--slides <n>] [--themes <dark,light>] [--notes <slide>]";
const args = process.argv.slice(2);
const valueFlags = new Set(["--slides", "--themes", "--notes"]);
const positional = args.filter((arg, i) => !arg.startsWith("--") && !valueFlags.has(args[i - 1]));
const option = (name) => {
  const i = args.indexOf(name);
  return i === -1 ? undefined : args[i + 1];
};
const [file, outDir] = positional;
if (file === undefined || outDir === undefined) {
  process.stderr.write(usage + "\n");
  process.exit(2);
}

const chromium = [
  "/usr/local/bin/chromium",
  "/usr/bin/chromium",
  "/usr/bin/chromium-browser",
  "/usr/bin/google-chrome",
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
].find((p) => existsSync(p));
if (chromium === undefined) {
  process.stderr.write("No Chromium found on this machine\n");
  process.exit(1);
}

const playwrightPath = [
  process.cwd(),
  ...(existsSync("/workspace") ? readdirSync("/workspace", { withFileTypes: true }) : [])
    .filter((e) => e.isDirectory())
    .map((e) => join("/workspace", e.name)),
  join(homedir(), ".capy/work"),
]
  .map((root) => join(root, "node_modules/playwright-core/index.mjs"))
  .find((candidate) => existsSync(candidate));
if (playwrightPath === undefined) {
  process.stderr.write(
    "No playwright-core found under cwd, /workspace/*, or ~/.capy/work; cannot verify exact 1920x1080 viewport\n",
  );
  process.exit(1);
}

const html = readFileSync(file, "utf8");
const pinnedMatch = /<html[^>]*\sdata-theme=["']?(light|dark)/i.exec(html);
const defaultThemes = pinnedMatch ? [pinnedMatch[1].toLowerCase()] : ["dark", "light"];
const themes = (option("--themes") ?? defaultThemes.join(","))
  .split(",")
  .map((t) => t.trim())
  .filter(Boolean);
const requestedSlides = option("--slides") ? Number(option("--slides")) : undefined;
const notesSlide = option("--notes") ? Number(option("--notes")) : undefined;
const hasFontFace = /@font-face\s*\{/i.test(html);

mkdirSync(outDir, { recursive: true });
const workDir = mkdtempSync(join(tmpdir(), "capy-deck-check-"));

const stampTheme = (source, theme) => {
  if (/<html[^>]*\sdata-theme=/i.test(source)) {
    return source.replace(/(<html[^>]*\sdata-theme=["']?)(light|dark)(["']?)/i, `$1${theme}$3`);
  }
  return source.replace(/<html(\s[^>]*)?>/i, (m) => m.replace(/>$/, ` data-theme="${theme}">`));
};

const settle = async (page) => {
  await page.evaluate(async () => {
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    const imgs = Array.from(document.querySelectorAll("img"));
    await Promise.all(
      imgs.map((img) =>
        typeof img.decode === "function" ? img.decode().catch(() => {}) : Promise.resolve(),
      ),
    );
    await new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
  });
};

const { chromium: launcher } = await import(pathToFileURL(playwrightPath).href);
const browser = await launcher.launch({ executablePath: chromium, args: ["--no-sandbox"] });
const failures = [];
const warnings = [];

for (const theme of themes) {
  const themedPath = join(workDir, `deck-${theme}.html`);
  writeFileSync(themedPath, stampTheme(html, theme));
  const page = await browser.newPage({
    viewport: { width: 1920, height: 1080 },
    deviceScaleFactor: 1,
  });
  const errors = [];
  const external = [];
  page.on("pageerror", (error) => errors.push(error.message));
  page.on("console", (message) => {
    if (message.type() === "error") errors.push(message.text());
  });
  page.on("request", (req) => {
    const url = req.url();
    if (!/^(file:|data:|blob:|about:)/.test(url)) external.push(url);
  });

  await page.goto(`file://${themedPath}#1`, { waitUntil: "load" });
  await page.waitForTimeout(300);
  await settle(page);

  const detectedSlides = await page.evaluate(() => {
    const byClass = document.querySelectorAll(".slide, [data-slide], section[data-index]").length;
    const counter = document.body.innerText.match(/\b1\s*\/\s*(\d+)\b/);
    const byCounter = counter ? Number(counter[1]) : 0;
    return Math.max(byClass, byCounter, 1);
  });
  const totalSlides = requestedSlides ?? detectedSlides;
  if (!Number.isFinite(totalSlides) || totalSlides < 1) {
    failures.push(`[${theme}] could not determine slide count (pass --slides <n>)`);
    await page.close();
    continue;
  }

  const cdp = await page.context().newCDPSession(page);
  await cdp.send("DOM.enable");
  await cdp.send("CSS.enable");

  const seenHashes = new Set();
  const customFontsSeen = new Set();
  const systemFontsSeen = new Set();

  for (let i = 1; i <= totalSlides; i++) {
    if (i > 1) {
      const key = i % 2 === 0 ? "ArrowRight" : "PageDown";
      for (let p = 0; p < 8; p++) {
        const h = await page.evaluate(() => location.hash || "#1");
        if (h === "#" + i) break;
        await page.keyboard.press(key);
        await page.waitForTimeout(220);
      }
      await settle(page);
    }
    const currentHash = await page.evaluate(() => location.hash || "#1");
    seenHashes.add(currentHash);

    const shotPath = join(outDir, `${theme}-slide-${String(i).padStart(2, "0")}.png`);
    await page.screenshot({ path: shotPath });

    const metrics = await page.evaluate(() => {
      const vw = window.innerWidth;
      const vh = window.innerHeight;
      const clipped = [];
      for (const el of document.querySelectorAll("h1,h2,h3,p,li,td,th,svg,img")) {
        const st = getComputedStyle(el);
        if (st.display === "none" || st.visibility === "hidden" || st.opacity === "0") continue;
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        if (r.right > vw + 2 || r.bottom > vh + 2 || r.left < -2 || r.top < -2) {
          clipped.push(
            `${el.tagName.toLowerCase()} (${Math.round(r.left)},${Math.round(r.top)} -> ${Math.round(r.right)},${Math.round(r.bottom)})`,
          );
          if (clipped.length >= 3) break;
        }
      }
      const fonts = Array.from(document.fonts).map((f) => ({
        family: f.family,
        status: f.status,
      }));
      return { vw, vh, clipped, fonts };
    });

    if (metrics.vw !== 1920 || metrics.vh !== 1080) {
      failures.push(`[${theme} slide ${i}] viewport ${metrics.vw}x${metrics.vh} != 1920x1080`);
    }
    if (metrics.clipped.length > 0) {
      warnings.push(
        `[${theme} slide ${i}] elements outside 1920x1080: ${metrics.clipped.join("; ")}`,
      );
    }
    const failedFonts = metrics.fonts.filter((f) => f.status === "error");
    if (failedFonts.length > 0) {
      failures.push(
        `[${theme} slide ${i}] failed fonts: ${failedFonts.map((f) => f.family).join(", ")}`,
      );
    }

    if (customFontsSeen.size === 0 || i <= 2) {
      await page.evaluate(() => {
        for (const old of document.querySelectorAll("[data-capy-font-probe]"))
          old.removeAttribute("data-capy-font-probe");
        let count = 0;
        for (const el of document.querySelectorAll("h1, h2, h3, p, li, td, th, code, span")) {
          const st = getComputedStyle(el);
          if (st.display === "none" || st.visibility === "hidden" || st.opacity === "0") continue;
          const r = el.getBoundingClientRect();
          if (r.width === 0 || r.height === 0) continue;
          if (!el.textContent || !el.textContent.trim()) continue;
          el.setAttribute("data-capy-font-probe", "1");
          count++;
          if (count >= 12) break;
        }
      });
      const { root } = await cdp.send("DOM.getDocument", { depth: -1 });
      const { nodeIds } = await cdp.send("DOM.querySelectorAll", {
        nodeId: root.nodeId,
        selector: "[data-capy-font-probe]",
      });
      for (const nodeId of nodeIds) {
        const res = await cdp
          .send("CSS.getPlatformFontsForNode", { nodeId })
          .catch(() => ({ fonts: [] }));
        for (const f of res.fonts ?? []) {
          if (f.isCustomFont) customFontsSeen.add(f.familyName);
          else systemFontsSeen.add(f.familyName);
        }
      }
    }

    if (notesSlide === i) {
      await page.keyboard.press("KeyN");
      await page.waitForTimeout(180);
      await page.screenshot({
        path: join(outDir, `${theme}-notes-slide-${String(i).padStart(2, "0")}.png`),
      });
      await page.keyboard.press("Escape");
      await page.waitForTimeout(120);
    }
  }

  if (totalSlides > 1) {
    for (let p = 0; p < 8; p++) {
      await page.keyboard.press("PageUp");
      await page.waitForTimeout(140);
      const h = await page.evaluate(() => location.hash);
      if (h !== "#" + totalSlides) break;
    }
    const afterPageUp = await page.evaluate(() => location.hash);
    await page.keyboard.press("Home");
    await page.waitForTimeout(120);
    const afterHome = await page.evaluate(() => location.hash);
    await page.keyboard.press("PageDown");
    await page.waitForTimeout(120);
    const afterPageDown = await page.evaluate(() => location.hash);
    if (afterPageDown === "#1" || afterPageDown === "") {
      warnings.push(`[${theme}] PageDown did not advance from #1`);
    }
    await page.keyboard.press("End");
    await page.waitForTimeout(120);
    const afterEnd = await page.evaluate(() => location.hash);
    for (let p = 0; p < 8; p++) {
      await page.keyboard.press("ArrowLeft");
      await page.waitForTimeout(140);
      const h = await page.evaluate(() => location.hash);
      if (h !== "#" + totalSlides) break;
    }
    const afterLeft = await page.evaluate(() => location.hash);
    if (seenHashes.size < totalSlides) {
      failures.push(
        `[${theme}] keyboard walk reached ${seenHashes.size}/${totalSlides} unique hashes (${[...seenHashes].join(", ")})`,
      );
    }
    if (afterHome !== "#1" && afterHome !== "") {
      warnings.push(`[${theme}] Home key landed on ${afterHome} instead of #1`);
    }
    if (afterEnd !== `#${totalSlides}`) {
      warnings.push(`[${theme}] End key landed on ${afterEnd} instead of #${totalSlides}`);
    }
    if (afterPageUp === `#${totalSlides}` || afterLeft === `#${totalSlides}`) {
      warnings.push(`[${theme}] PageUp/ArrowLeft did not step back from #${totalSlides}`);
    }
  }

  if (hasFontFace && customFontsSeen.size === 0) {
    failures.push(
      `[${theme}] @font-face declared but no custom font rendered (platform fonts: ${[...systemFontsSeen].join(", ") || "none"})`,
    );
  }
  if (errors.length > 0) {
    failures.push(`[${theme}] console/page errors: ${errors.join(" | ")}`);
  }
  if (external.length > 0) {
    failures.push(`[${theme}] external network requests blocked/detected: ${external.join(", ")}`);
  }

  process.stdout.write(
    `[${theme}] rendered ${totalSlides} slides to ${outDir} (1920x1080, custom fonts: ${[...customFontsSeen].join(", ") || "none"}, system fonts: ${[...systemFontsSeen].join(", ") || "none"})\n`,
  );
  await page.close();
}

await browser.close();

if (warnings.length > 0) {
  process.stderr.write("Deck warnings:\n  " + warnings.join("\n  ") + "\n");
}
if (failures.length > 0) {
  process.stderr.write("Deck verification failed:\n  " + failures.join("\n  ") + "\n");
  process.exit(1);
}
