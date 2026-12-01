import json
import sys
from pathlib import Path

raw = Path(sys.argv[1]).read_text()
decoder = json.JSONDecoder()

for i, char in enumerate(raw):
    if char != "{":
        continue

    try:
        data, _ = decoder.raw_decode(raw[i:])
    except ValueError:
        continue

    if isinstance(data, dict) and "Totals" in data:
        Path(sys.argv[2]).write_text(
            json.dumps(data, indent=2) + "\n"
        )
        print(json.dumps(data["Totals"], indent=2))
        break
else:
    raise SystemExit("ERROR: Valid benchmark JSON not found")
