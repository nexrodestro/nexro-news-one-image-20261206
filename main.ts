import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The Sunday Gazette — one-page newspaper for Sunday 6 December 2026.
// The page is baked into entry.png at build time (draw.py renders it from
// the researched stories in RESEARCH.md); this program only stages the
// finished page to /output/entry.png. No network, no randomness: the same
// bytes go out every run.
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = "/output";
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
console.log(`wrote ${dst}`);
