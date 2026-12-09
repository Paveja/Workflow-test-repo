#!/usr/bin/env bash
# Succeeds only if write_marker.sh ran earlier in the same sandbox (test case 36).
if [ -f .workflow_marker ]; then
  echo "marker found: $(cat .workflow_marker)"
else
  echo "marker NOT found: files did not persist from the earlier node" >&2
  exit 1
fi
