# EgyptLens
Photograph an ancient Egyptian artifact and get its name, story and audio guide in Arabic or English.

## Team
Mohamed Rabie Salem Sleam (Team Leader), Mohamed Montaser Abdel Naim Ali, Amr Farghali Abdelazim Hassan.
Lotus University in Minya.

## Features
Camera recognition, artifact pages with audio, museum tour with stamps, search, favorites, history,
feedback, password reset by email, account deletion.

## Stack
- `app/`: Flutter (Android)
- `backend/`: FastAPI, SQLAlchemy (SQLite, or PostgreSQL through `DATABASE_URL`), web version at `/`
- `model/`: data collection from Wikidata / Wikimedia Commons and CLIP ViT-B/32 image embeddings with nearest-neighbour matching

## Run the server
    cd backend
    pip install -r requirements.txt
    uvicorn main:app
Image recognition needs `index.pt` in `backend/` (built by `model/evaluate_model.py`).

## Build the app
Run `app/build_apk.sh` on Google Colab with `main.dart` in `/content`.

## Results and limitations
- Baseline on 29 artifacts, 565 web images, leave-one-out: top-1 88%, top-3 94%.
  These images resemble each other, so accuracy on phone photos is not yet measured.
  The figure does not apply after more classes are added.
- Descriptions are drafts and still need checking against official sources.
- Images and Wikipedia text keep their own licences (Commons, CC BY-SA).
