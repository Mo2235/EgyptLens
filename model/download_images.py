import time
from pathlib import Path
import pandas as pd
import requests

IDS = ['Q9048095', 'Q130609110', 'Q368138', 'Q754378', 'Q50299500', 'Q136723428', 'Q126031389', 'Q6140995', 'Q1347779', 'Q3349925', 'Q28670005', 'Q30881023', 'Q489354', 'Q6076694', 'Q21082769', 'Q130250337', 'Q130492322', 'Q28670007', 'Q41871970', 'Q48801858', 'Q126031406', 'Q67508087', 'Q1054563', 'Q125611734', 'Q126031393', 'Q67400580', 'Q55633932', 'Q63876260', 'Q125997749']
OUT = Path("dataset/images")
s = requests.Session()
s.headers["User-Agent"] = "EgyptLens/0.1 (student project; your-email@example.com)"
df = pd.read_csv("dataset/images.csv", encoding="utf-8-sig")
df = df[df.artifact_id.isin(IDS)]
failed = 0
for i, (aid, url) in enumerate(zip(df.artifact_id, df.url), 1):
    path = OUT / aid / (str(i) + (".png" if url.lower().endswith(".png") else ".jpg"))
    if path.exists():
        continue
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(4):
        r = s.get(url, timeout=90)
        if r.ok:
            path.write_bytes(r.content)
            break
        time.sleep(10 * (attempt + 1))
    else:
        failed += 1
    print(f"{i}/{len(df)}", end="\r")
    time.sleep(1)
print("downloaded:", len(list(OUT.glob("*/*"))), "failed:", failed)
