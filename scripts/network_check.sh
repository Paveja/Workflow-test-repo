#!/usr/bin/env bash
# Checks outbound network access from the sandbox. Test case 37.
for url in https://github.com https://pypi.org https://example.com; do
  code=$(curl -s -o /dev/null -m 5 -w '%{http_code}' "$url" || echo "no-response")
  echo "$url -> $code"
done
