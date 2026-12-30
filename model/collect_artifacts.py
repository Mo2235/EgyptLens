"""EgyptLens: يجمع قطع المتاحف المصرية وصورها المفتوحة من Wikidata و Wikimedia Commons.

التشغيل:
  pip install requests
  python collect_artifacts.py                 # قائمة وإحصائيات فقط
  python collect_artifacts.py --download      # ينزل الصور كمان
"""
import argparse, csv, html, re, sys, time
from pathlib import Path
import requests

WIKIDATA = "https://www.wikidata.org/w/api.php"
SPARQL = "https://query.wikidata.org/sparql"
COMMONS = "https://commons.wikimedia.org/w/api.php"
# اكتب إيميلك هنا، ويكيميديا بتطلبه
HEADERS = {"User-Agent": "EgyptLens/0.1 (student project; your-email@example.com)"}
MUSEUMS = ["Egyptian Museum Cairo", "Grand Egyptian Museum",
           "National Museum of Egyptian Civilization", "Luxor Museum"]
session = requests.Session()
session.headers.update(HEADERS)


def get_json(url, params, tries=5):
    for i in range(tries):
        r = session.get(url, params=params, timeout=90)
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(5 * (i + 1))
            continue
        r.raise_for_status()
        time.sleep(0.3)
        return r.json()
    sys.exit(f"السيرفر مش بيرد: {url}")


def find_museum(name):
    data = get_json(WIKIDATA, {"action": "query", "list": "search", "srsearch": name,
                               "srlimit": 1, "format": "json"})
    hits = data["query"]["search"]
    if not hits:
        print(f"! مش لاقي المتحف: {name}")
        return None
    qid = hits[0]["title"]
    info = get_json(WIKIDATA, {"action": "wbgetentities", "ids": qid, "languages": "en",
                               "props": "labels|descriptions", "format": "json"})["entities"][qid]
    label = info.get("labels", {}).get("en", {}).get("value", "?")
    desc = info.get("descriptions", {}).get("en", {}).get("value", "")
    print(f"  {name} -> {qid}: {label} ({desc})")
    return qid


def find_artifacts(qids):
    values = " ".join(f"wd:{q}" for q in qids)
    query = f"""
    SELECT ?item ?museumLabel ?en ?ar ?cat WHERE {{
      VALUES ?museum {{ {values} }}
      ?item wdt:P195|wdt:P276 ?museum .
      FILTER NOT EXISTS {{ ?item wdt:P31 wd:Q5 }}
      OPTIONAL {{ ?item rdfs:label ?en FILTER(LANG(?en)="en") }}
      OPTIONAL {{ ?item rdfs:label ?ar FILTER(LANG(?ar)="ar") }}
      OPTIONAL {{ ?item wdt:P373 ?cat }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
    }}"""
    rows = get_json(SPARQL, {"query": query, "format": "json"})["results"]["bindings"]
    items = {}
    for row in rows:
        qid = row["item"]["value"].rsplit("/", 1)[-1]
        val = lambda k: row.get(k, {}).get("value", "")
        items.setdefault(qid, {"id": qid, "name_en": val("en"), "name_ar": val("ar"),
                               "museum": val("museumLabel"), "category": val("cat")})
    return list(items.values())


def is_open(license_name):
    l = license_name.lower()
    if "nc" in re.split(r"[\s-]+", l) or "nd" in re.split(r"[\s-]+", l):
        return False
    return l.startswith(("cc0", "cc by", "public domain", "pd"))


def clean(text):
    return html.unescape(re.sub(r"<[^>]+>", "", text)).strip()


def category_images(category, limit):
    params = {"action": "query", "generator": "categorymembers", "gcmtitle": f"Category:{category}",
              "gcmtype": "file", "gcmlimit": 50, "prop": "imageinfo",
              "iiprop": "url|extmetadata|mime", "iiurlwidth": 800, "format": "json"}
    images, cont = [], {}
    while len(images) < limit:
        data = get_json(COMMONS, {**params, **cont})
        for page in data.get("query", {}).get("pages", {}).values():
            info = (page.get("imageinfo") or [{}])[0]
            meta = info.get("extmetadata", {})
            lic = meta.get("LicenseShortName", {}).get("value", "")
            if info.get("mime") in ("image/jpeg", "image/png") and is_open(lic):
                images.append({"url": info.get("thumburl") or info["url"], "license": lic,
                               "author": clean(meta.get("Artist", {}).get("value", "")),
                               "source": info.get("descriptionurl", "")})
        if "continue" not in data:
            break
        cont = data["continue"]
    return images[:limit]


def status(n):
    return "ready" if n >= 30 else "few_images" if n >= 5 else "search_only"


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--max-images", type=int, default=60)
    ap.add_argument("--out", default="dataset")
    args, _ = ap.parse_known_args()  # يشتغل كمان جوه خانة Colab
    out = Path(args.out)
    out.mkdir(exist_ok=True)

    print("المتاحف (راجع إن كل واحد صح):")
    qids = [q for q in map(find_museum, MUSEUMS) if q]
    items = find_artifacts(qids)
    print(f"لقيت {len(items)} عنصر")

    all_images = []
    for i, item in enumerate(items, 1):
        imgs = category_images(item["category"], args.max_images) if item["category"] else []
        item["images"], item["status"] = len(imgs), status(len(imgs))
        all_images += [{"artifact_id": item["id"], **img} for img in imgs]
        print(f"[{i}/{len(items)}] {item['name_en'] or item['id']}: {len(imgs)}")

    items.sort(key=lambda x: -x["images"])
    write_csv(out / "artifacts.csv", items,
              ["id", "name_en", "name_ar", "museum", "category", "images", "status"])
    write_csv(out / "images.csv", all_images,
              ["artifact_id", "url", "license", "author", "source"])

    if args.download:
        counts = {}
        for img in all_images:
            aid = img["artifact_id"]
            counts[aid] = counts.get(aid, 0) + 1
            ext = ".png" if img["url"].lower().endswith(".png") else ".jpg"
            path = out / "images" / aid / f"{counts[aid]:03d}{ext}"
            if path.exists():
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            r = session.get(img["url"], timeout=90)
            if r.ok:
                path.write_bytes(r.content)
            else:
                print(f"! فشل {r.status_code}: {img['url']}")
            time.sleep(1)

    for s in ("ready", "few_images", "search_only"):
        print(s, sum(x["status"] == s for x in items))


if __name__ == "__main__":
    main()
