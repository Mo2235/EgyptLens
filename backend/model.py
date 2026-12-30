import os
from functools import lru_cache


# أقل تشابه نقبله. رقم مبدئي لازم يتظبط بصور موبايل حقيقية
CONFIDENT = float(os.getenv("CONFIDENT", "0.90"))  # تحت الرقم ده نسأل المستخدم
THRESHOLD = float(os.getenv("THRESHOLD", "0.75"))

@lru_cache
def load():
    from transformers import CLIPImageProcessor, CLIPVisionModelWithProjection
    import torch
    index = torch.load(os.getenv("INDEX_PATH", "index.pt"), map_location="cpu", weights_only=True)
    name = index["model"]
    return (index, CLIPImageProcessor.from_pretrained(name),
            CLIPVisionModelWithProjection.from_pretrained(name).eval())

def identify(image):
    import torch
    index, processor, model = load()
    with torch.no_grad():
        v = model(**processor(images=image, return_tensors="pt")).image_embeds[0]
    sims = index["vectors"] @ (v / v.norm())
    best = {}
    for label, score in zip(index["labels"], sims.tolist()):
        best[label] = max(score, best.get(label, -1))
    return sorted(best.items(), key=lambda x: -x[1])[:3]
