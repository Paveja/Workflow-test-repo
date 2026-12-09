#!/usr/bin/env bash
# Shows where the script runs and what it can see. Test cases 25 and 37.
# Look at the output: it should show the repo root, and no secrets.
echo "pwd: $(pwd)"
echo "git branch: $(git rev-parse --abbrev-ref HEAD 2>&1)"
echo "git status:"; git status --short 2>&1 | head -20
echo "cpus: $(nproc 2>/dev/null)"
echo "memory (MB): $(free -m 2>/dev/null | awk '/Mem:/ {print $2}')"
echo "env variable NAMES only (values hidden):"
env | cut -d= -f1 | sort | head -50
