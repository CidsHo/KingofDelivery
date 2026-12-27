#!/bin/bash
set -e
# Run after rendering, from v02, once. Uses Intel Open Image Denoise 2.3.3 and ImageMagick.
d=$(mktemp -d ./render.XXXXXX)
for p in "$@"; do
 convert "$p" -alpha off -endian LSB -depth 32 "$d/input.pfm"
 "${OIDN_BIN:-oidnDenoise}" --threads 3 --ldr "$d/input.pfm" --srgb -o "$d/out.pfm" >/dev/null
 convert -endian LSB "$d/out.pfm" -set colorspace sRGB -depth 8 "$p"
done
unlink "$d/input.pfm"
unlink "$d/out.pfm"
rmdir "$d"
