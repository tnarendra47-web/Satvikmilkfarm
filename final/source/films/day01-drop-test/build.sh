#!/bin/sh
LIB=/root/lemo-opuscar; P=$(cd "$(dirname "$0")" && pwd); set -e
cd "$LIB" && node core/render/events.mjs "$P" --size 1080x1920
cd "$P" && "$LIB/.venv/bin/python" mix.py "$LIB"
cd "$LIB" && node core/render/video.mjs "$P" --size 1080x1920 --fps 30 --workers 4 --out "$P/out/video.mp4"
node core/render/still.mjs "$P" 5 --size 1080x1350 --q post=1 --prefix post_
cd "$P" && ffmpeg -y -loglevel error -i out/video.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -shortest -movflags +faststart day01-drop-test.mp4
