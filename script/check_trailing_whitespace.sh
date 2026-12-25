#!/bin/sh
# Maintenance check: flag trailing whitespace (spaces/tabs at end of line)
# in .rpy, .rpym and .py files.
#
# Usage:
#   check_trailing_whitespace.sh          report violations, exit 1 if any
#   check_trailing_whitespace.sh --fix    strip trailing whitespace in place

cd "$(dirname "$0")/.." || exit 1

# Build the character class with a real tab character
TAB=$(printf '\t')
PAT="[ $TAB]+$"
FIX_PAT="[ $TAB]*$"

GREP_OPTS="-rnE --include=*.rpy --include=*.rpym --include=*.py --exclude-dir=.git --exclude-dir=__pycache__"

if [ "$1" = "--fix" ]; then
    files=$(grep -rlE "$PAT" $GREP_OPTS . || true)
    if [ -n "$files" ]; then
        printf '%s\n' "$files" | xargs sed -i "s/$FIX_PAT//"
        printf 'Stripped trailing whitespace in:\n%s\n' "$files"
    else
        echo "Nothing to fix."
    fi
fi

matches=$(grep -rnE "$PAT" $GREP_OPTS . || true)

if [ -n "$matches" ]; then
    printf '%s\n' "$matches"
    count=$(printf '%s\n' "$matches" | wc -l)
    printf '\n%s line(s) with trailing whitespace. Re-run with --fix to strip.\n' "$count" >&2
    exit 1
fi

echo "No trailing whitespace found. All clear!"
