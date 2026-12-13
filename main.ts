// The Plant Is a Hat Now — entry for "One Image: The Cat Is Innocent".
//
// The picture is an original flat-shape illustration drawn
// programmatically with Python PIL (see draw.py, kept in this repo for
// provenance) and committed here as entry.png.  At grade time this
// program simply copies that committed asset to the output directory:
// no network, no dependencies beyond the Node standard library.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const asset = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const destination = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(asset, destination);

// Best-effort local copy so a manual run leaves a visible artefact;
// never write beside the program itself, and never fail the grade
// over this convenience copy.
try {
  const localDir = join(process.cwd(), "output");
  if (localDir !== outDir) {
    mkdirSync(localDir, { recursive: true });
    copyFileSync(asset, join(localDir, "entry.png"));
  }
} catch {
  // Ignored: the graded copy above is the one that counts.
}

// The asset is committed, so every run writes byte-identical output:
// the same 1024x1024 PNG the author inspected before submitting.
console.log(`wrote ${destination}`);
