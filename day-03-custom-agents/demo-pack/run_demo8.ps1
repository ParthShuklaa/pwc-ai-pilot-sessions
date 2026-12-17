# Demo 8 in one go: pause, analyst 403, manager approve, audit. Run from this folder with .venv active.
param([string]$Invoice = "INV-1043")   # CHANGE: any invoice id from data/
python demo8_approval_rbac.py reset
$out = python demo8_approval_rbac.py start --invoice $Invoice --user asha; $out
$T = ([regex]::Matches(($out -join "`n"), 'run-[0-9a-f]+') | Select-Object -Last 1).Value
"== Thread: $T"
python demo8_approval_rbac.py pending
python demo8_approval_rbac.py decide --thread $T --as ravi  --role analyst --decision approve
python demo8_approval_rbac.py decide --thread $T --as meera --role manager --decision approve
python demo8_approval_rbac.py audit --thread $T
