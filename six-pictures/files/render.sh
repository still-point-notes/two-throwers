set -eu
python draw.py
python geometry.py
for f in 0*.svg;do inkscape "$f" -w 1800 -o "${f%.svg}.png"; done
