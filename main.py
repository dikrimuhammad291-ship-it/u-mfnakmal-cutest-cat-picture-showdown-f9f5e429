"""Cutest Cat Picture Showdown — entry program (Python 3, standard library only).

Entry: a tiny fluffy cream-and-ginger kitten caught mid-yawn, wedged snugly
into a small cardboard box that is barely big enough for it.

Writes the bundled cat picture to $OUTPUT_DIR/entry.png (default /output).
The bundled image is a JPEG; the gate accepts a whole PNG or JPEG, and the
output path is entry.png as the competition requires.
"""

import os
import shutil

output_dir = os.environ.get('OUTPUT_DIR', '/output')
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cat.jpg')
dest = os.path.join(output_dir, 'entry.png')

os.makedirs(output_dir, exist_ok=True)
shutil.copyfile(src, dest)

print(f"Wrote {dest} ({os.path.getsize(dest)} bytes)")
