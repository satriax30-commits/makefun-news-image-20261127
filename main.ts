// Entry for news-image-20261127: "Friday 27 November 2026: 10 dated stories,
// 6 regions — Kuwait drone strike kills 2 Italians; Thanksgiving storm halts
// Macy's parade; UK migration lowest since 1997".
//
// The poster itself is entry.png, drawn locally with draw_poster.py (PIL, no
// network, no clock). This program only carries it to the grader's output
// directory, byte for byte, so the two graded runs are identical.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

// PNG magic bytes; the gate tells PNG apart from JPEG by these first bytes.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = new URL('./entry.png', import.meta.url);

if (!existsSync(source)) {
  throw new Error('entry.png is missing beside main.ts');
}

const bytes = readFileSync(source);
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB gate`);
}
if (!bytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error('entry.png does not start with a PNG signature');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}

mkdirSync(outDir, { recursive: true });
const target = join(outDir, 'entry.png');
copyFileSync(source, target);

// Read the copy back: the graded runs must write exactly these bytes.
const written = readFileSync(target);
if (!written.equals(bytes)) {
  throw new Error('entry.png copy does not match the source bytes');
}
