import csv, json, os
from datetime import datetime, timezone
from content import CONTENT, NEW
from sqlalchemy import ForeignKey, String, Text, UniqueConstraint, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

# SQLite للتجربة. لـ PostgreSQL: DATABASE_URL=postgresql://user:pass@host/egyptlens
URL = os.getenv("DATABASE_URL", "sqlite:///egyptlens.db")
engine = create_engine(URL)
now = lambda: datetime.now(timezone.utc)

class Base(DeclarativeBase):
    pass

class Site(Base):
    __tablename__ = "sites"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    latitude: Mapped[float]
    longitude: Mapped[float]

class Artifact(Base):
    __tablename__ = "artifacts"
    id: Mapped[str] = mapped_column(String(20), primary_key=True)  # Wikidata ID
    name_en: Mapped[str] = mapped_column(Text, default="")
    name_ar: Mapped[str] = mapped_column(Text, default="")
    history_en: Mapped[str] = mapped_column(Text, default="")
    history_ar: Mapped[str] = mapped_column(Text, default="")
    sources: Mapped[str] = mapped_column(Text, default="")
    site_id: Mapped[int | None] = mapped_column(ForeignKey("sites.id"))

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"sqlite_autoincrement": True}  # رقم المستخدم الممسوح ميتعادش
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(100))

class Favorite(Base):
    __tablename__ = "favorites"
    __table_args__ = (UniqueConstraint("user_id", "artifact_id"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    artifact_id: Mapped[str] = mapped_column(ForeignKey("artifacts.id"))
    saved_at: Mapped[datetime] = mapped_column(default=now)

class Scan(Base):
    __tablename__ = "scans"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    artifact_id: Mapped[str] = mapped_column(ForeignKey("artifacts.id"))
    scanned_at: Mapped[datetime] = mapped_column(default=now)

class Feedback(Base):
    __tablename__ = "feedback"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    artifact_id: Mapped[str] = mapped_column(ForeignKey("artifacts.id"))
    report: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(default=now)

# إحداثيات تقريبية، راجعوها
SITES = {"Grand Egyptian Museum": (29.994, 31.119), "Egyptian Museum": (30.048, 31.234),
         "Luxor Museum": (25.708, 32.643)}

def add_content():
    with Session(engine) as s:
        for aid, (name_ar, ar, en) in CONTENT.items():
            a = s.get(Artifact, aid)
            if a:
                a.name_ar, a.history_ar, a.history_en = name_ar, ar, en
        coords = {"British Museum": (51.519, -0.127), "Neues Museum Berlin": (52.520, 13.398), "Louvre": (48.861, 2.336),
                  "Giza": (29.977, 31.132), "Abu Simbel": (22.337, 31.626), "Luxor": (25.719, 32.657),
                  "Dendera": (26.142, 32.670), "Egyptian Museum": (30.048, 31.234)}
        for aid, (name_ar, name_en, place, ar, en) in NEW.items():
            if s.get(Artifact, aid):
                continue
            site = s.query(Site).filter_by(name=place).first()
            if not site:
                site = Site(name=place, latitude=coords[place][0], longitude=coords[place][1])
                s.add(site)
                s.flush()
            s.add(Artifact(id=aid, name_en=name_en, name_ar=name_ar, history_ar=ar, history_en=en, site_id=site.id))
        path = os.getenv("EXTRA_PATH", "extra_artifacts.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                for aid, d in json.load(f).items():
                    if not s.get(Artifact, aid):
                        s.add(Artifact(id=aid, name_en=d["name_en"], name_ar=d["name_ar"], history_ar=d["history_ar"],
                                       history_en=d["history_en"], sources=f"https://www.wikidata.org/wiki/{aid}"))
        s.commit()

def init_db(path="artifacts_clean.csv"):
    Base.metadata.create_all(engine)
    seed(path)
    add_content()

def seed(path):
    with Session(engine) as s:
        if s.query(Artifact).first():
            return
        sites = {n: Site(name=n, latitude=a, longitude=b) for n, (a, b) in SITES.items()}
        s.add_all(sites.values())
        s.flush()
        with open(path, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                site = sites.get(r["museum"])
                s.add(Artifact(id=r["id"], name_en=r["name_en"], name_ar=r["name_ar"],
                               sources=f"https://www.wikidata.org/wiki/{r['id']}",
                               site_id=site.id if site else None))
        s.commit()
