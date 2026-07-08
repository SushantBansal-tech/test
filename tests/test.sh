#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

if pytest /tests/test_outputs.py -rA; then
  echo 1 > /logs/verifier/reward.txt
  cat > /logs/verifier/ctrf.json <<'EOF'
{"score":1,"passed":true}
EOF
else
  echo 0 > /logs/verifier/reward.txt
  cat > /logs/verifier/ctrf.json <<'EOF'
{"score":0,"passed":false}
EOF
  exit 1
fi
