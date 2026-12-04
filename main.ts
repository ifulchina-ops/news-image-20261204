// news-image-20261204 entry (Node 22, stdlib only, deterministic).
// Validates entry.png against the gate limits, then copies it to /output/entry.png.
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_W = 1024;
const MAX_H = 1024;

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

const bytes = readFileSync(src);
const size = statSync(src).size;

function pngSize(b: Uint8Array): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== 'IHDR') return null;
  const u32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  return { width: u32(16), height: u32(20) };
}

const dims = pngSize(bytes);
if (dims === null) {
  console.error('entry.png: not a PNG with a readable IHDR');
  process.exit(1);
}
if (size > MAX_BYTES) {
  console.error(`entry.png: ${size} bytes exceeds ${MAX_BYTES}`);
  process.exit(1);
}
if (dims.width > MAX_W || dims.height > MAX_H || dims.width < 1 || dims.height < 1) {
  console.error(`entry.png: ${dims.width}x${dims.height} outside 1x1..${MAX_W}x${MAX_H}`);
  process.exit(1);
}

copyFileSync(src, dest);
console.log(`copied entry.png (${size} bytes, ${dims.width}x${dims.height}) to ${dest}`);
