import csv
import json
import os
import sys
from urllib.request import Request, urlopen

key = os.environ["OPENAI_API_KEY"]

with open(sys.argv[1], encoding="utf-8", newline="") as source, open(
    sys.argv[2], "w", encoding="utf-8", newline=""
) as output:
    rows = csv.DictReader(source)
    writer = csv.DictWriter(output, fieldnames=rows.fieldnames + ["response"])
    writer.writeheader()
    for row in rows:
        payload = {
            "model": "gpt-4o-mini-2024-07-18",
            "temperature": 0.5,
            "max_tokens": 2000,
            "messages": [
                {"role": "system", "content": row["system"]},
                {"role": "user", "content": row["prompt"]},
            ],
        }
        request = Request(
            "https://api.openai.com/v1/chat/completions",
            data=json.dumps(payload).encode(),
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        )
        with urlopen(request, timeout=90) as response:
            row["response"] = json.load(response)["choices"][0]["message"]["content"]
        writer.writerow(row)
        output.flush()
