# board.kernex.sbs

A photo board: one long strip of paper that scrolls sideways. Static HTML, no build step.

- `index.html` is generated. Don't edit it by hand.
- `img/` holds the photos (webp, metadata stripped). `*.woff2` are the handwriting fonts.
- `src/` is the generator:
  - `mkflow.py`: layout, section titles and the notes (lines from utkkarsh.substack.com)
  - `strip.tmpl.html`: styles, the colour dial and the scroll script
  - `dims.txt`: photo sizes
  - `faces.json`: face centres, used to keep faces in frame when a photo is cropped

Rebuild after changing anything in `src/`:

    python3 src/mkflow.py src/dims.txt src/strip.tmpl.html index.html src/faces.json
