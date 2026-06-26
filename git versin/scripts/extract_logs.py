import gzip
from pathlib import Path
import shutil

ROOT = Path("../data/botsv3_data_set/var/lib/splunk/botsv3/db")
OUT = Path("../data/extracted")

OUT.mkdir(exist_ok=True)

count = 0

for file in ROOT.rglob("journal.gz"):

    try:
        out_file = OUT / f"log_{count}.txt"

        with gzip.open(file, "rb") as src:
            with open(out_file, "wb") as dst:
                shutil.copyfileobj(src, dst)

        count += 1

    except Exception as e:
        print("skip", file, e)

print(f"Extracted {count} logs")
