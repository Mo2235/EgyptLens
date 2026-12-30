import io, json, os, time, requests, torch
from urllib.parse import unquote
from PIL import Image
from transformers import CLIPImageProcessor, CLIPVisionModelWithProjection

LIMIT, MAX_IMAGES = 300, 10
DIR = "/content/drive/MyDrive/egyptlens_dataset/"
OUT = DIR + "extra_artifacts.json"
s = requests.Session()
s.headers["User-Agent"] = "EgyptLens/0.3 (student project)"

def get(url, **params):
    for i in range(5):
        r = s.get(url, params=params or None, timeout=90)
        if r.status_code not in (429, 500, 502, 503, 504):
            r.raise_for_status()
            time.sleep(0.5)
            return r
        time.sleep(10 * (i + 1))
    raise RuntimeError(url)

QUERY = """SELECT ?item ?en ?ar ?enw ?arw ?img ?cat ?placeAr ?n WHERE {
  { ?item wdt:P2596 wd:Q11768 } UNION
  { VALUES ?type { wd:Q12516 wd:Q381885 wd:Q839954 } ?item wdt:P17 wd:Q79; wdt:P31 ?type }
  ?item wdt:P18 ?img; wikibase:sitelinks ?n.
  FILTER(?n > 2) FILTER NOT EXISTS { ?item wdt:P31 wd:Q5 }
  ?item rdfs:label ?en FILTER(LANG(?en)="en")
  OPTIONAL { ?item rdfs:label ?ar FILTER(LANG(?ar)="ar") }
  OPTIONAL { ?enw schema:about ?item; schema:isPartOf <https://en.wikipedia.org/> }
  OPTIONAL { ?arw schema:about ?item; schema:isPartOf <https://ar.wikipedia.org/> }
  OPTIONAL { ?item wdt:P373 ?cat }
  OPTIONAL { ?item wdt:P276 ?p. ?p rdfs:label ?placeAr FILTER(LANG(?placeAr)="ar") }
} ORDER BY DESC(?n) LIMIT """ + str(LIMIT)

def intro(article, lang):
    if not article:
        return ""
    title = unquote(article.rsplit("/", 1)[-1])
    pages = get(f"https://{lang}.wikipedia.org/w/api.php", action="query", format="json", prop="extracts",
                exintro=1, explaintext=1, titles=title).json()["query"]["pages"]
    text = next(iter(pages.values())).get("extract", "").strip()[:3000]
    label = "المصدر: ويكيبيديا" if lang == "ar" else "Source: Wikipedia"
    return f"{text}\n\n{label} (CC BY-SA)\n{article}" if text else ""

def image_urls(row):
    urls = [row["img"].replace("http://", "https://") + "?width=500"]
    if row.get("cat"):
        data = get("https://commons.wikimedia.org/w/api.php", action="query", format="json",
                   generator="categorymembers", gcmtitle="Category:" + row["cat"], gcmtype="file",
                   gcmlimit=MAX_IMAGES, prop="imageinfo", iiprop="url|mime", iiurlwidth=500).json()
        for p in data.get("query", {}).get("pages", {}).values():
            info = p.get("imageinfo", [{}])[0]
            if info.get("mime") == "image/jpeg":
                urls.append(info["thumburl"])
    return urls[:MAX_IMAGES]

index = torch.load(DIR + "index.pt", map_location="cpu", weights_only=True)
torch.save(index, DIR + "index_before_many.pt")
vectors, labels = list(index["vectors"]), list(index["labels"])
proc = CLIPImageProcessor.from_pretrained(index["model"])
model = CLIPVisionModelWithProjection.from_pretrained(index["model"]).eval()
done = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
skip = set(labels) | set(done)
skip_names = {"rosetta stone", "nefertiti bust", "great sphinx of giza", "great pyramid of giza",
              "abu simbel", "karnak", "mortuary temple of hatshepsut", "the seated scribe", "dendera temple complex"}

def save():
    torch.save({"vectors": torch.stack(vectors), "labels": labels, "model": index["model"]}, DIR + "index.pt")
    json.dump(done, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)

rows = get("https://query.wikidata.org/sparql", query=QUERY, format="json").json()["results"]["bindings"]
for i, raw in enumerate(rows, 1):
    row = {k: v["value"] for k, v in raw.items()}
    qid = row["item"].rsplit("/", 1)[-1]
    if qid in skip or row["en"].lower() in skip_names:
        continue
    skip.add(qid)
    try:
        ar, en = intro(row.get("arw"), "ar"), intro(row.get("enw"), "en")
        if not (ar or en):
            continue
        found = []
        for url in image_urls(row):
            try:
                img = Image.open(io.BytesIO(get(url).content)).convert("RGB")
                with torch.no_grad():
                    v = model(**proc(images=img, return_tensors="pt")).image_embeds[0]
                found.append(v / v.norm())
            except Exception as e:
                print("  skip image:", e)
        if not found:
            continue
        if row.get("placeAr"):
            ar = f"المكان: {row['placeAr']}\n\n{ar}"
        vectors += found
        labels += [qid] * len(found)
        done[qid] = {"name_en": row["en"], "name_ar": row.get("ar", ""), "history_ar": ar,
                     "history_en": en, "images": len(found)}
        print(f"[{i}/{len(rows)}] {row['en']}: {len(found)}")
    except Exception as e:
        print("skip", row["en"], e)
    if len(done) % 10 == 0:
        save()
save()
print("added:", len(done), "classes:", len(set(labels)))
