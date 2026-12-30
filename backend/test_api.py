import io, os, tempfile
os.environ["DATABASE_URL"] = "sqlite:///" + tempfile.mktemp()
from fastapi.testclient import TestClient
from PIL import Image
import model
from main import app

c = TestClient(app)
assert c.post("/register", json={"email": "a@b.co", "password": "password123"}).status_code == 201
assert c.post("/register", json={"email": "a@b.co", "password": "password123"}).status_code == 409
assert c.post("/login", data={"username": "a@b.co", "password": "wrong"}).status_code == 401
t = c.post("/login", data={"username": "a@b.co", "password": "password123"}).json()["access_token"]
h = {"Authorization": f"Bearer {t}"}
found = c.get("/artifacts", params={"q": "narmer"}).json()
aid = found[0]["id"]
buf = io.BytesIO()
Image.new("RGB", (10, 10)).save(buf, "PNG")
for score, expected in ((0.9, True), (0.2, False)):
    model.identify = lambda image, score=score: [(aid, score)]
    r = c.post("/identify", headers=h, files={"file": ("x.png", buf.getvalue())}).json()
    assert r["recognized"] is expected
assert len(c.get("/history", headers=h).json()) == 1
for _ in range(2):
    assert c.put(f"/favorites/{aid}", headers=h).status_code == 204
assert len(c.get("/favorites", headers=h).json()) == 1
assert c.post(f"/artifacts/{aid}/feedback", headers=h, json={"report": "wrong date"}).status_code == 201
assert c.get("/sites/nearby", params={"lat": 30, "lon": 31.2}).json()[0]["name"] == "Egyptian Museum"
assert c.delete("/me", headers=h).status_code == 204
assert c.get("/history", headers=h).status_code == 401
from security import hits
for _ in range(11):
    r = c.post("/login", data={"username": "x@y.co", "password": "wrongpass"})
assert r.status_code == 429 and r.headers["x-content-type-options"] == "nosniff"
hits.clear()
assert c.get("/artifacts", params={"q": "%"}).json() == []
assert c.post("/login", content=b"x" * 9_000_001).status_code == 413
assert "EgyptLens" in c.get("/").text
print("ALL TESTS PASSED")
