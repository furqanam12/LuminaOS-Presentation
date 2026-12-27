// Shared browser launcher for the Playwright-based tools.
//
// playwright-core is resolved from node_modules (run `npm install` once) or from
// the PLAYWRIGHT_CORE environment variable. Chrome is taken from CHROME_PATH or
// the usual install locations on Windows, Linux and macOS.
import { existsSync } from "node:fs";
import { pathToFileURL } from "node:url";

const CHROME_CANDIDATES = [
  process.env.CHROME_PATH,
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
  "/usr/bin/chromium-browser",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
].filter(Boolean);

async function loadChromium() {
  const sources = [process.env.PLAYWRIGHT_CORE, "playwright-core"].filter(Boolean);
  for (const source of sources) {
    try {
      const specifier = /^[A-Za-z]:[\\/]/.test(source) ? pathToFileURL(source).href : source;
      const mod = await import(specifier);
      if (mod.chromium) return mod.chromium;
    } catch {
      /* try the next source */
    }
  }
  throw new Error(
    "playwright-core not found. Run `npm install` in the repository root, or set PLAYWRIGHT_CORE to playwright-core/index.mjs.",
  );
}

export const chromium = await loadChromium();

export async function launch(options = {}) {
  const executablePath = CHROME_CANDIDATES.find((p) => existsSync(p));
  if (!executablePath) {
    throw new Error("Chrome not found. Set CHROME_PATH to the Chrome or Chromium executable.");
  }
  return chromium.launch({ executablePath, args: ["--no-sandbox"], ...options });
}
