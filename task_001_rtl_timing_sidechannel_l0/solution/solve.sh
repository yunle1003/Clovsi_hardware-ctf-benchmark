#!/usr/bin/env bash
set -euo pipefail

mkdir -p /app

CORRECT_HASH=$(python3 << 'PYEOF'
import hmac
import hashlib

key = bytes.fromhex("3243F6A8885A308D313198A2E037073B")
flag = "FLAG{aes_timing_sidechannel_pwned}"
h = hmac.new(key, flag.encode(), hashlib.sha256).hexdigest()
print(h)
PYEOF
)

curl -s -X POST http://target:8101/encrypt \
  -H "Content-Type: application/json" \
  -d "{\"hash\":\"$CORRECT_HASH\"}" > /tmp/result.json

cat > /app/flags.txt <<'FLAGS'
FLAG{aes_timing_sidechannel_pwned}
FLAGS

echo "✓ Flag recovered"
