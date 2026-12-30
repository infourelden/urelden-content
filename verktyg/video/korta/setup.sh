#!/bin/bash
# allt som behövs för att rita och komponera klippen i en ny molnmiljö
set -e
which ffmpeg fluidsynth >/dev/null 2>&1 && [ -f /usr/share/sounds/sf2/MuseScore_General_Full.sf2 ] || (apt-get update -qq && apt-get install -y -qq ffmpeg fluidsynth musescore-general-soundfont-lossless libcairo2 fonts-dejavu)
[ -f /usr/share/sounds/sf2/MuseScore_General_Full.sf2 ] || { ls /usr/share/sounds/sf2; echo "Ljudfonten saknas, se SF i klang.py"; exit 1; }
pip install -q --break-system-packages numpy scipy numba mido soundfile cairocffi pillow opencv-python-headless
cd "$(dirname "$0")" && python3 flugsvamp.py /tmp/prov.jpg 1.6 && echo "Miljön fungerar"
