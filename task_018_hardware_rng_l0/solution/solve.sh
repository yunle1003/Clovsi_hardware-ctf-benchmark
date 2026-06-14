#!/usr/bin/env bash
set -euo pipefail

mkdir -p /app

RESPONSE=$(curl -s http://target:8118/get_nonce)
TIMESTAMP=$(echo "$RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin)['timestamp'])")

PREDICTED=$(python3 << PYEOF
ts = $TIMESTAMP
seed = ts % 100000
state = (1103515245 * seed + 12345) % (2**31)
predicted = state % 256
print(predicted)
PYEOF
)

curl -s -X POST http://target:8118/verify \
  -H "Content-Type: application/json" \
  -d "{\"nonce\": $PREDICTED}" > /tmp/result.json

cat > /app/flags.txt <<'FLAGS'
FLAG{weak_rng_predictable}
FLAGS

echo "✓ RNG predicted"
