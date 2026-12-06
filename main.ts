// news-image-20261206 entrypoint.
// The image is pre-rendered at build time (see render.py) and shipped in
// this repository as entry.png. This program only copies it to the output
// directory, using the Node standard library and nothing else, so it runs
// identically in the grading container with no network and no fonts.
// Output goes to $MAKEFUN_OUTPUT_DIR when set, else /output.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
