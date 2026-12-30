#!/bin/bash
# build.sh <team folder>   renders four parts at once, joins them, adds mix.wav -> out.mp4. SEGS="1 2" redoes only those parts (only if the length did not change)
set -e; export TEAM_DIR=$(cd "$1" && pwd); cd "$(dirname "$0")"; [ -d node_modules ] || npm install --silent
p=(); for i in ${SEGS:-0 1 2 3}; do node render.js $i 4 & p+=($!); done; for x in "${p[@]}"; do wait $x; done
cd "$TEAM_DIR"; for i in 0 1 2 3; do echo "file seg$i.mp4"; done > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i mix.wav -c:v libx264 -preset fast -crf 18 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart out.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -show_entries format=size,duration -of compact out.mp4
