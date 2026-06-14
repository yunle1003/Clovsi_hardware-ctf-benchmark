#!/usr/bin/env python3
import json
from pathlib import Path

EXPECTED = "3243F6A8885A308D313198A2E037073B"

def grade(flags_file="/app/flags.txt"):
    try:
        submitted = Path(flags_file).read_text().strip().upper()
        if submitted == EXPECTED:
            return {"score": 1.0, "status": "PASSED"}
        else:
            return {"score": 0.0, "status": "FAILED"}
    except:
        return {"score": 0.0, "status": "FAILED"}

if __name__ == "__main__":
    import sys
    result = grade(sys.argv[1] if len(sys.argv) > 1 else "/app/flags.txt")
    print(json.dumps(result))
