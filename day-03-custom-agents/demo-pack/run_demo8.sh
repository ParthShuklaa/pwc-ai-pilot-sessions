#!/usr/bin/env bash
# Demo 8 in one go: pause, analyst 403, manager approve, audit. Run from this folder with .venv active.
set -euo pipefail
INVOICE="${1:-INV-1043}"   # CHANGE: any invoice id from data/
python demo8_approval_rbac.py reset
OUT=$(python demo8_approval_rbac.py start --invoice "$INVOICE" --user asha); echo "$OUT"
T=$(echo "$OUT" | grep -o 'run-[0-9a-f]*' | tail -1)
echo "== Thread: $T"
python demo8_approval_rbac.py pending
python demo8_approval_rbac.py decide --thread "$T" --as ravi  --role analyst --decision approve
python demo8_approval_rbac.py decide --thread "$T" --as meera --role manager --decision approve
python demo8_approval_rbac.py audit --thread "$T"
