// Astral Age Sprint: One Minute of Star Magic
// Entry program: copies the sheet of 8 stills from this entry's own video
// (keyframes.jpg, made from video.mp4 with the commands in RULES.txt)
// to /output/entry.png and prints its path. Standard library only.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const out = join(outDir, "entry.png");
const sheet = join(here, "keyframes.jpg");
// Guard: refuse to hand in a missing or empty sheet (gate would reject it).
const size = statSync(sheet).size;
if (size === 0 || size > 1_048_576) {
  throw new Error(`keyframes.jpg unusable: ${size} bytes`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(sheet, out);
console.log(out);
