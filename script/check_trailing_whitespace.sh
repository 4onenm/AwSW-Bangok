#!/bin/sh
# Maintenance check: flag trailing whitespace (spaces/tabs at end of line)
# in .rpy, .rpym and .py files.
#
# Usage:
#   check_trailing_whitespace.sh          report violations, exit 1 if any
#   check_trailing_whitespace.sh --fix    strip trailing whitespace in place
#
# Note: trailing spaces inside dialogue strings are technically part of the
# text; stripping them is almost always desirable, but review the diff once.

cd "$(dirname "$0")/.." || exit 1

GREP_OPTS="-rnE --include=*.rpy --include=*.rpym --include=*.py --exclude-dir=.git --exclude-dir=__pycache__"

if [ "$1" = "--fix" ]; then
    files=$(grep -rlE '[ \t]+$' $GREP_OPTS .)
    if [ -n "$files" ]; then
        printf '%s\n' "$files" | xargs sed -i 's/[ \t]*$//'
        printf 'Stripped trailing whitespace in:\n%s\n' "$files"
    fi
    echo "No trailing whitespace remains. All clear!"
    exit 0
fi

matches=$(grep -rnE '[ \t]+$' $GREP_OPTS . || true)

if [ -n "$matches" ]; then
    printf '%s\n' "$matches"
    count=$(printf '%s\n' "$matches" | wc -l)
    printf '\n%s line(s) with trailing whitespace. Re-run with --fix to strip.\n' "$count" >&2
    exit 1
fi

echo "No trailing whitespace found. All clear!"
