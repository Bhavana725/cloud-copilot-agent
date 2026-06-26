import re
import json
from pathlib import Path

INPUT = Path("data/extracted")
OUTPUT = Path("data/clean")

OUTPUT.mkdir(exist_ok=True)

timestamp_pattern = r"\d{8}\s\d{2}:\d{2}:\d{2}"

records = []


def normalize(text):

    text = re.sub(
        r"[\x00-\x1F\x7F-\x9F]",
        " ",
        text
    )

    text = re.sub(
        r"[^\x20-\x7E]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


for file in INPUT.glob("*.txt"):

    try:

        raw = file.read_text(
            errors="ignore"
        )

        positions = [
            m.start()
            for m in re.finditer(
                timestamp_pattern,
                raw
            )
        ]

        for i in range(
            len(positions)-1
        ):

            event = raw[
                positions[i]:
                positions[i+1]
            ]

            event = normalize(
                event
            )

            if (
                len(event) > 40
                and "QUERY" in event
                or "CONNECT" in event
                or "DISCONNECT" in event
            ):

                records.append({
                    "event": event
                })

    except Exception:
        pass


with open(
    OUTPUT/"events_clean.json",
    "w"
) as f:

    json.dump(
        records,
        f,
        indent=2
    )

print(
    "clean events:",
    len(records)
)
