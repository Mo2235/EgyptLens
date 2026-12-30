import io, time, requests, torch
from PIL import Image
from transformers import CLIPImageProcessor, CLIPVisionModelWithProjection

PATH = "/content/drive/MyDrive/egyptlens_dataset/index.pt"
NEW = {"N01": "Rosetta Stone British Museum", "N02": "Nefertiti bust Neues Museum",
       "N03": "Great Sphinx of Giza", "N04": "Great Pyramid of Giza Khufu",
       "N05": "Abu Simbel great temple facade", "N06": "Karnak temple hypostyle hall",
       "N07": "Mortuary temple of Hatshepsut Deir el-Bahari", "N08": "The Seated Scribe Louvre",
       "N09": "Statues of Rahotep and Nofret", "N10": "Khafre enthroned statue Cairo",
       "N11": "Menkaure triad statue", "N12": "Dendera Hathor temple facade"}
s = requests.Session()
s.headers["User-Agent"] = "EgyptLens/0.2 (student project)"
index = torch.load(PATH, map_location="cpu", weights_only=True)
torch.save(index, PATH + ".backup")
proc = CLIPImageProcessor.from_pretrained(index["model"])
model = CLIPVisionModelWithProjection.from_pretrained(index["model"]).eval()

keep = [i for i, l in enumerate(index["labels"]) if l not in NEW]
vectors, labels = list(index["vectors"][keep]), [index["labels"][i] for i in keep]
for key, query in NEW.items():
    r = s.get("https://commons.wikimedia.org/w/api.php", timeout=90, params={
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
        "gsrsearch": query + " filetype:bitmap", "gsrlimit": 30,
        "prop": "imageinfo", "iiprop": "url", "iiurlwidth": 800}).json()
    n = 0
    for page in r.get("query", {}).get("pages", {}).values():
        try:
            res = s.get(page["imageinfo"][0]["thumburl"], timeout=90)
            res.raise_for_status()
            img = Image.open(io.BytesIO(res.content)).convert("RGB")
            with torch.no_grad():
                v = model(**proc(images=img, return_tensors="pt")).image_embeds[0]
            vectors.append(v / v.norm()); labels.append(key); n += 1
        except Exception as e:
            print("skip:", e)
        time.sleep(1)
    print(query, n)
torch.save({"vectors": torch.stack(vectors), "labels": labels, "model": index["model"]}, PATH)
print("classes:", len(set(labels)), "images:", len(labels))
