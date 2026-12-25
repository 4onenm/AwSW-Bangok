#!/bin/sh
# Maintenance check: flag Python/Ren'Py-style logical operators (&& / ||)
# used in place of and / or. Scans .rpy, .rpym and .py files.
# Exits non-zero if any offenders are found.

cd "$(dirname "$0")/.." || exit 1

matches=$(grep -rnE '&&|\|\|' \
    --include='*.rpy' --include='*.py' \
    --exclude-dir=.git --exclude-dir=__pycache__ --exclude-dir=.vscode \
    --exclude-dir=dev_wiki .)

if [ -n "$matches" ]; then
    printf '%s\n' "$matches"
    printf "Use 'and'/'or' instead of '&&'/'||' in Python/Ren'Py code.\n" >&2
    exit 1
fi

echo "No && or || found. All clear!"
