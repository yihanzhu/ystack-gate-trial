#!/bin/bash
# Runs every check. CI runs it on each push.
set -euo pipefail
python3 -m unittest -v
