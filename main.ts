// news-image-20261206: the entry program.
//
// The front page for Sunday 6 December 2026 (entry.png, drawn by draw_news.py
// in this repo) is copied to /output/entry.png. The copy is byte-for-byte
// deterministic: the program reads no network, no clock and no randomness, so
// two runs write identical bytes. Outside the grader's container,
// MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { closeSync, copyFileSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

// The gate's limits: a whole PNG of at most 1 MiB and 1024 by 1024 pixels.
// Refusals are reported on stderr so a local run shows them before submit;
// the copy still happens either way.
for (const line of pictureRefusals(SRC)) console.error(line);
copyFileSync(SRC, DEST);

function pictureRefusals(file: URL): string[] {
  const out: string[] = [];
  const fd = openSync(file, 'r');
  try {
    const bytes = fstatSync(fd).size;
    if (bytes > 1048576) out.push(`picture cap: ${bytes.toLocaleString('en-US')} bytes > 1 MiB`);
    const head = Buffer.alloc(Math.min(bytes, 64));
    readSync(fd, head, 0, head.length, 0);
    const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
    if (!head.subarray(0, 8).equals(pngMagic)) {
      out.push('picture: not a PNG');
    } else {
      const width = head.readUInt32BE(16);
      const height = head.readUInt32BE(20);
      if (width > 1024 || height > 1024) {
        out.push(`picture: ${width}x${height} > 1024x1024`);
      }
    }
  } finally {
    closeSync(fd);
  }
  return out;
}
