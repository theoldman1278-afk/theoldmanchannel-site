#!/bin/sh
# Store images for the site: tools/store_imgs.sh <mod.zip> <inner .dds> <out .webp>
# (needs ImageMagick with DDS support)
set -e
t=$(mktemp -d); unzip -oq "$1" "$2" -d "$t"; mkdir -p "$(dirname "$3")"
convert "$t/$2" -resize 512x512 -quality 86 "$3"; rm -rf "$t"
