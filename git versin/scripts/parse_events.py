import json
import re
from pathlib import Path

INPUT = "data/clean/events_clean.json"
OUTPUT = "data/clean/incidents.json"

def parse(line):

    parts = [
        x.strip()
        for x in line.split(",")
    ]

    if len(parts) < 8:
        return None

    try:

        return {

            "timestamp": parts[0],

            "host": parts[1],

            "user": parts[2],

            "source_ip": parts[3],

            "session_id": parts[5],

            "action": parts[6],

            "resource": parts[7],

            "details":
            ",".join(
                parts[8:]
            )

        }

    except:

        return None

with open(INPUT) as f:

    data = json.load(f)


parsed = []

for row in data:

    event = parse(
        row["event"]
    )

    if event:

        parsed.append(
            event
        )


with open(
    OUTPUT,
    "w"
) as f:

    json.dump(
        parsed,
        f,
        indent=2
    )


print(
    "structured:",
    len(parsed)
)
