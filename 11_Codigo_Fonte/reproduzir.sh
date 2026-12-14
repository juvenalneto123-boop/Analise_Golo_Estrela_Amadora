#!/bin/bash
# Linux, FFmpeg com x264, fontes DejaVu, Python 3 (numpy scipy pillow reportlab), Node com @oai/artifact-tool para XLSX
set -e
mkdir -p f out
ffmpeg -loglevel error -y -i upload/*mp4 -vf scale=960:540 -q:v 2 -start_number 0 f/%04d.jpg
ffmpeg -loglevel error -y -i upload/*mp4 -vf scale=1280:720 -c:v libx264 -threads 4 -preset veryfast -crf 20 -c:a aac -movflags +faststart out/original.mp4
python track.py
python scenarios.py
python film.py
python panel.py
python reports.py
python drills.py
node individual.mjs
