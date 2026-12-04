// News-image entrypoint (Node 22, standard library only).
//
// The picture is committed in this repository. This program only copies it
// into the directory the grader names, after confirming it is a real PNG
// that fits the 1 MiB limit. It draws nothing, reads nothing else, and
// launches no other program.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

const pictureUrl = new URL("./entry.png", import.meta.url);
const data = readFileSync(pictureUrl);

const pngSignature = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);
if (!data.subarray(0, 8).equals(pngSignature)) {
  throw new Error("entry.png is not a PNG file");
}
if (data.length > 1_048_576) {
  throw new Error("entry.png exceeds the 1 MiB limit");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(pictureUrl, join(outDir, "entry.png"));
