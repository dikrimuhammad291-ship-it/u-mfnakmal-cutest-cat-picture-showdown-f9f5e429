// Cutest Cat Picture Showdown — entry program (Node.js, no dependencies).
//
// Writes the bundled AI-generated cat picture to $OUTPUT_DIR/entry.png
// (default /output). The bundled image is a JPEG; the gate accepts a whole
// PNG or JPEG, and the output path is entry.png as the competition requires.

const fs = require('node:fs');
const path = require('node:path');

const outputDir = process.env.OUTPUT_DIR || '/output';
const src = path.join(__dirname, 'cat.jpg');
const dest = path.join(outputDir, 'entry.png');

fs.mkdirSync(outputDir, { recursive: true });
fs.copyFileSync(src, dest);

console.log(`Wrote ${dest} (${fs.statSync(dest).size} bytes)`);
