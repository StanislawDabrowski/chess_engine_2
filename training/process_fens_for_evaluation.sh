#!/bin/bash
set -euo pipefail

if [ $# -ne 2 ]; then
    echo "usage: $0 INPUT_FILE OUTPUT_FILE" >&2
    exit 1
fi

INPUT_FILE="$1"
OUTPUT_FILE="$2"

LC_ALL=C cut -d' ' -f1-4 "$INPUT_FILE" | LC_ALL=C sort -u -S 4G -T . --parallel=4 > "$OUTPUT_FILE"


#cut precesses each line, keeping only first 4 splits, with splits done over ' '
#sort with -u sorts the lines, removing duplicates (-u)
#-S 4g sets the RAM buffer to 4GB
#-T . sets the localization of temp files to . instead of default /tmp because /tmp is often RAM
#LC_ALL=C changes collation to C, which is faster and more accurate. C compares raw bytes not words/natural language
