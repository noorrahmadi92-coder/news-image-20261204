// Entry program for the 4 December 2026 news image (Node 22).
//
// The graded picture lives in this repository as entry.png. All this
// program does is hand that exact file to the grader: it reads the PNG,
// checks the header and the 1 MiB cap, then copies it into the directory
// the grader names through MAKEFUN_OUTPUT_DIR. It draws nothing, reaches
// no network, opens no other file and launches no other program, so the
// grader's two runs write identical bytes.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const PNG_MAGIC = Buffer.from("89504e470d0a1a0a", "hex");
const MAX_BYTES = 1_048_576;

const targetDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!targetDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

const sourceFile = new URL("./entry.png", import.meta.url);
const picture = readFileSync(sourceFile);

if (!picture.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
if (picture.length > MAX_BYTES) {
  throw new Error("entry.png exceeds the 1 MiB limit");
}

mkdirSync(targetDir, { recursive: true });
copyFileSync(sourceFile, join(targetDir, "entry.png"));
