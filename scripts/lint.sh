#!/usr/bin/env bash
# Tiny lint with no dependencies: every Python file must compile and have no
# trailing whitespace. Test case 34.
status=0
while IFS= read -r f; do
  python3 -m py_compile "$f" || status=1
  if grep -nE '[[:space:]]+$' "$f" >/dev/null; then
    echo "lint: trailing whitespace in $f" >&2
    status=1
  fi
done < <(find app tests -name '*.py')
[ "$status" -eq 0 ] && echo "lint: clean"
exit $status
