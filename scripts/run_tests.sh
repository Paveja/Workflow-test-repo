#!/usr/bin/env bash
# Runs the unit tests (stdlib unittest, nothing to install).
# Fails on a fresh checkout because of the known bug in app/calc.py.
# Test cases 32 and 35.
python3 -m unittest discover -s tests -t . -v
