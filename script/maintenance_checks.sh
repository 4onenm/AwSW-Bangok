#!/bin/sh

cd "$(dirname "$0")/.." || exit 1

# Prevent git output pagination (e.g. git diff calls)
export GIT_PAGER=cat

failed=0
ran=0

run_check() {
    ran=$((ran + 1))
    printf '=== %s ===\n' "$*"
    if "$@"; then
        printf -- '--> PASS\n\n'
    else
        printf -- '--> FAIL\n\n' >&2
        failed=$((failed + 1))
    fi
}

for check in script/check_*.sh; do
    [ -x "$check" ] || continue
    run_check "$check"
done

run_check git diff --check
run_check git diff --cached --check

if [ -f script/check_credits.py ]; then
    run_check python3 script/check_credits.py
fi

if [ "$failed" -gt 0 ]; then
    printf '%s of %s check(s) FAILED.\n' "$failed" "$ran" >&2
    exit 1
fi

printf 'All %s check(s) passed.\n' "$ran"
