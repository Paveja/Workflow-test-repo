#!/usr/bin/env bash
# Writes a marker file. Pair with check_marker.sh in a LATER Script node to see
# whether files persist between nodes (test case 36).
date -u +"%Y-%m-%dT%H:%M:%SZ" > .workflow_marker
echo "marker written: $(cat .workflow_marker)"
