import io, math
from pathlib import Path
from fastapi.responses import FileResponse
from datetime import timedelta
import bcrypt, jwt
from fastapi import BackgroundTasks, Depends, FastAPI, File, HTTPException, Query, UploadFile
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from PIL import Image
from pydantic import BaseModel, Field
from sqlalchemy import delete, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
import model
import reset
from content import CONTENT, EXTRA, FULL, SITES_AR
from security import PROD, SECRET, limit, log, setup
from db import Artifact, Favorite, Feedback, Scan, Site, User, engine, init_db, now

Image.MAX_IMAGE_PIXELS = 25_000_000
DUMMY_HASH = bcrypt.hashpw(b"dummy", bcrypt.gensalt())
oauth = OAuth2PasswordBearer(tokenUrl="login")
app = FastAPI(title="EgyptLens API", docs_url=None if PROD else "/docs",
              redoc_url=None, openapi_url=None if PROD else "/openapi.json")
setup(app)
init_db()

@app.get("/", include_in_schema=False)
def web():
    return FileResponse(Path(__file__).with_name("web.html"))

def db():
    with Session(engine) as s:
        yield s

def current_user(token: str = Depends(oauth), s: Session = Depends(db)):
    try:
        uid = int(jwt.decode(token, SECRET, algorithms=["HS256"], options={"require": ["exp", "sub"]})["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        raise HTTPException(401, "Invalid or expired token")
    user = s.get(User, uid)
    if not user:
        raise HTTPException(401, "Account not found")
    return user

def view(a, s, lang="en"):
    site = s.get(Site, a.site_id) if a.site_id else None
    return {"id": a.id, "name": (a.name_ar if lang == "ar" else "") or a.name_en,
            "history": (a.history_ar if lang == "ar" else "") or a.history_en,
            "sources": a.sources, "site": (SITES_AR.get(site.name, site.name) if lang == "ar" else site.name) if site else None}

def extra(aid, s, lang):
    e = EXTRA.get(aid)
    if not e:
        return {"sections": [], "related": []}
    return {"sections": [{"title": title, "items": [{"q": q, "a": a} for q, a in rows]}
                         for title, rows in e["ar" if lang == "ar" else "en"]],
            "related": [view(x, s, lang) for i in e["related"] if (x := s.get(Artifact, i))]}

def get_artifact(aid, s):
    a = s.get(Artifact, aid)
    if not a:
        raise HTTPException(404, "Artifact not found")
    return a

class Register(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=254)
    password: str = Field(min_length=8, max_length=64)

class Report(BaseModel):
    report: str = Field(min_length=3, max_length=2000)

@app.post("/register", status_code=201, dependencies=[limit(5, 3600)])
def register(body: Register, s: Session = Depends(db)):
    pw = body.password.encode()
    if len(pw) > 72:
        raise HTTPException(422, "Password too long")
    s.add(User(email=body.email.lower(), password_hash=bcrypt.hashpw(pw, bcrypt.gensalt()).decode()))
    try:
        s.commit()
    except IntegrityError:
        raise HTTPException(409, "Email already registered")
    return {"message": "accountCreated"}

@app.post("/login", dependencies=[limit(10, 300)])
def login(form: OAuth2PasswordRequestForm = Depends(), s: Session = Depends(db)):
    user = s.scalar(select(User).where(User.email == form.username.lower()))
    pw = form.password.encode()
    stored = user.password_hash.encode() if user else DUMMY_HASH  # نفس الوقت حتى لو الإيميل مش موجود
    ok = len(pw) <= 72 and bcrypt.checkpw(pw, stored)
    if not user or not ok:
        log.warning("failed_login")
        raise HTTPException(401, "Wrong email or password")
    token = jwt.encode({"sub": str(user.id), "exp": now() + timedelta(minutes=30)}, SECRET, "HS256")
    return {"access_token": token, "token_type": "bearer"}

class Forgot(BaseModel):
    email: str = Field(max_length=254)

class Reset(Forgot):
    code: str = Field(pattern=r"^\d{6}$")
    password: str = Field(min_length=8, max_length=64)

@app.post("/forgot", dependencies=[limit(3, 900)])
def forgot(body: Forgot, tasks: BackgroundTasks, s: Session = Depends(db)):
    if not reset.configured():
        raise HTTPException(503, "Email is not set up on the server")
    email = body.email.strip().lower()
    if s.scalar(select(User).where(User.email == email)):
        tasks.add_task(reset.send, email, reset.new_code(email))
    return {"message": "codeSentIfRegistered"}  # نفس الرد سواء الإيميل موجود أو لأ

@app.post("/reset", dependencies=[limit(10, 900)])
def reset_password(body: Reset, s: Session = Depends(db)):
    email, pw = body.email.strip().lower(), body.password.encode()
    user = s.scalar(select(User).where(User.email == email))
    if len(pw) > 72 or not user or not reset.check(email, body.code):
        raise HTTPException(400, "Wrong or expired code")
    user.password_hash = bcrypt.hashpw(pw, bcrypt.gensalt()).decode()
    s.commit()
    return {"message": "passwordChanged"}

@app.delete("/me", status_code=204)
def delete_account(user: User = Depends(current_user), s: Session = Depends(db)):
    for table in (Favorite, Scan, Feedback):
        s.execute(delete(table).where(table.user_id == user.id))
    s.execute(delete(User).where(User.id == user.id))
    log.info("account_deleted user=%s", user.id)
    s.commit()

@app.get("/artifacts")
def search(q: str = Query("", max_length=100), lang: str = "en", offset: int = Query(0, ge=0, le=10000),
           limit: int = Query(20, ge=1, le=100), s: Session = Depends(db)):
    stmt = select(Artifact).order_by(Artifact.name_en).offset(offset).limit(limit)
    if q:
        stmt = stmt.where(or_(Artifact.name_en.icontains(q, autoescape=True), Artifact.name_ar.contains(q, autoescape=True)))
    return [view(a, s, lang) for a in s.scalars(stmt)]

@app.get("/artifacts/{aid}")
def artifact(aid: str, lang: str = "en", s: Session = Depends(db)):
    return {**view(get_artifact(aid, s), s, lang), **extra(aid, s, lang)}

@app.post("/identify", dependencies=[limit(20, 60)])
def identify(file: UploadFile = File(...), lang: str = "en",
             user: User = Depends(current_user), s: Session = Depends(db)):
    data = file.file.read(8_000_001)
    if len(data) > 8_000_000:
        raise HTTPException(413, "Image too large")
    try:
        image = Image.open(io.BytesIO(data), formats=["JPEG", "PNG", "WEBP"]).convert("RGB")
    except Exception:
        raise HTTPException(400, "Not a valid image")
    matches = [(s.get(Artifact, i), score) for i, score in model.identify(image)]
    matches = [(a, score) for a, score in matches if a]
    if not matches or matches[0][1] < model.THRESHOLD:
        return {"recognized": False, "matches": []}
    confident = matches[0][1] >= model.CONFIDENT
    if confident:
        s.add(Scan(user_id=user.id, artifact_id=matches[0][0].id))
        s.commit()
    return {"recognized": True, "confident": confident,
            "matches": [{**view(a, s, lang), "score": round(x, 3)} for a, x in matches]}

@app.get("/history")
def history(lang: str = "en", user: User = Depends(current_user), s: Session = Depends(db)):
    stmt = select(Scan).where(Scan.user_id == user.id).order_by(Scan.scanned_at.desc()).limit(50)
    return [view(s.get(Artifact, x.artifact_id), s, lang) for x in s.scalars(stmt)]

@app.get("/journey")
def journey(site: str = Query(max_length=60), minutes: int = Query(60, ge=15, le=480), lang: str = "en",
            user: User = Depends(current_user), s: Session = Depends(db)):
    place = s.scalar(select(Site).where(Site.name == site))
    if not place:
        raise HTTPException(404, "Site not found")
    seen = set(s.scalars(select(Scan.artifact_id).where(Scan.user_id == user.id)))
    rank = list(dict.fromkeys([*FULL, *CONTENT]))  # الأشهر الأول
    items = [a for i in rank if (a := s.get(Artifact, i)) and a.site_id == place.id][:max(1, minutes // 6)]
    return [{**view(a, s, lang), "seen": a.id in seen} for a in items]

@app.post("/seen/{aid}", status_code=204)
def mark_seen(aid: str, user: User = Depends(current_user), s: Session = Depends(db)):
    get_artifact(aid, s)
    s.add(Scan(user_id=user.id, artifact_id=aid))
    s.commit()

@app.get("/favorites")
def favorites(lang: str = "en", user: User = Depends(current_user), s: Session = Depends(db)):
    stmt = select(Favorite).where(Favorite.user_id == user.id)
    return [view(s.get(Artifact, x.artifact_id), s, lang) for x in s.scalars(stmt)]

@app.put("/favorites/{aid}", status_code=204)
def save_favorite(aid: str, user: User = Depends(current_user), s: Session = Depends(db)):
    get_artifact(aid, s)
    s.add(Favorite(user_id=user.id, artifact_id=aid))
    try:
        s.commit()
    except IntegrityError:
        s.rollback()

@app.delete("/favorites/{aid}", status_code=204)
def remove_favorite(aid: str, user: User = Depends(current_user), s: Session = Depends(db)):
    s.execute(delete(Favorite).where(Favorite.user_id == user.id, Favorite.artifact_id == aid))
    s.commit()

@app.post("/artifacts/{aid}/feedback", status_code=201, dependencies=[limit(10, 3600)])
def feedback(aid: str, body: Report, user: User = Depends(current_user), s: Session = Depends(db)):
    get_artifact(aid, s)
    s.add(Feedback(user_id=user.id, artifact_id=aid, report=body.report))
    s.commit()
    return {"message": "feedbackReceived"}

@app.get("/sites/nearby")
def nearby(lat: float = Query(ge=-90, le=90), lon: float = Query(ge=-180, le=180),
           s: Session = Depends(db)):
    def km(p):
        a, b = math.radians(lat), math.radians(p.latitude)
        h = (math.sin((b - a) / 2) ** 2 +
             math.cos(a) * math.cos(b) * math.sin(math.radians(p.longitude - lon) / 2) ** 2)
        return 12742 * math.asin(math.sqrt(h))
    return sorted(({"name": p.name, "km": round(km(p), 1)} for p in s.scalars(select(Site))),
                  key=lambda x: x["km"])
