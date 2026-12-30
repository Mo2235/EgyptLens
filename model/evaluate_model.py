from pathlib import Path
import pandas as pd
import torch
from PIL import Image
from transformers import CLIPImageProcessor, CLIPVisionModelWithProjection

NAME = "openai/clip-vit-base-patch32"
device = "cuda" if torch.cuda.is_available() else "cpu"
processor = CLIPImageProcessor.from_pretrained(NAME)
model = CLIPVisionModelWithProjection.from_pretrained(NAME).to(device).eval()

paths, labels, vectors = [], [], []
for p in sorted(Path("dataset/images").glob("*/*")):
    try:
        image = Image.open(p).convert("RGB")
    except Exception as e:
        print("skip", p, e)
        continue
    inputs = processor(images=image, return_tensors="pt").to(device)
    with torch.no_grad():
        v = model(**inputs).image_embeds[0]
    vectors.append((v / v.norm()).cpu())
    paths.append(str(p))
    labels.append(p.parent.name)

X = torch.stack(vectors)
sim = X @ X.T
sim.fill_diagonal_(-2)  # الصورة متتقارنش بنفسها

top1, top3, rows = 0, 0, []
for i, truth in enumerate(labels):
    ranked = []
    for j in sim[i].argsort(descending=True).tolist():
        if labels[j] not in ranked:
            ranked.append(labels[j])
        if len(ranked) == 3:
            break
    top1 += ranked[0] == truth
    top3 += truth in ranked
    rows.append({"image": paths[i], "truth": truth, "predicted": ranked[0],
                 "score": float(sim[i].max())})

names = pd.read_csv("dataset/artifacts.csv", encoding="utf-8-sig").set_index("id").name_en
res = pd.DataFrame(rows)
res["correct"] = res.truth == res.predicted
res.to_csv("dataset/results.csv", index=False)
torch.save({"vectors": X, "labels": labels, "model": NAME}, "dataset/index.pt")

per = res.groupby("truth").correct.agg(["mean", "count"]).sort_values("mean")
per.index = [str(names.get(i, i))[:50] for i in per.index]
print(per.round(2).to_string())
print(f"\nimages: {len(res)}  top-1: {top1/len(res):.1%}  top-3: {top3/len(res):.1%}")
