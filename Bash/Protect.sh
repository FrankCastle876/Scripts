#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: protect <script.sh|script.py>"
    exit 1
fi

SOURCE="$1"
NAME="$(basename "$SOURCE")"
NAME="${NAME%.*}"

mkdir -p build

case "$SOURCE" in
    *.py)
        python3 -m nuitka \
            --mode=onefile \
            --python-flag=no_docstrings \
            --output-dir=build \
            --output-filename="$NAME" \
            "$SOURCE"
        ;;
    *.sh)
        shc -f "$SOURCE" -o "build/$NAME"

        # Remove generated C build artifact
        rm -f "${SOURCE}.x.c"
        ;;
    *)
        echo "Unsupported file type"
        exit 1
        ;;
esac

echo
echo "Build complete: build/$NAME"
echo "Original source remains untouched."
