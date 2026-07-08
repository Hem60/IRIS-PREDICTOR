# Mini MLOps Pipeline

A trained sklearn model (RandomForest on Iris) served via Flask, containerized,
tested and built automatically by GitHub Actions, deployed live on Render.

## What's in here and why

| File | Role |
|---|---|
| `model.py` | trains the RandomForestClassifier, saves/loads `model.pkl` |
| `train_model.py` | thin CLI wrapper, called during the Docker build |
| `app.py` | Flask API: `/health` and `/predict` |
| `test_app.py` | pytest suite hitting the Flask app in-process |
| `requirements.txt` | pinned deps |
| `Dockerfile` | builds a self-contained image (trains the model *inside* the build) |
| `.github/workflows/ci.yml` | on every push: run tests -> if they pass, build & push image to GHCR |
| `render.yaml` | optional Render Blueprint for one-click deploy |

## The pipeline, in order

1. **Local dev** — you write/edit code, run `pytest` locally to confirm it works.
2. **`git push`** to GitHub triggers `.github/workflows/ci.yml`.
3. **CI job `test`** installs deps and runs `pytest`. If any test fails, the pipeline stops here — no image gets built.
4. **CI job `build-and-push`** (only runs if `test` passed, only on pushes to `main`) builds the Docker image and pushes it to **GHCR** (GitHub Container Registry) at `ghcr.io/<your-username>/mlops-pipeline:latest`. Auth uses the automatic `GITHUB_TOKEN` — no secrets to configure.
5. **Render** pulls from your GitHub repo (not from GHCR — simpler to just let Render build the Dockerfile itself) and deploys a live container, redeploying automatically on every push to `main`.

## Step-by-step setup

### 1. Push to GitHub
```bash
cd mlops-pipeline
git init
git add .
git commit -m "Initial commit: model + API + Docker + CI"
git branch -M main
git remote add origin https://github.com/<your-username>/mlops-pipeline.git
git push -u origin main
```
The push alone triggers the Actions workflow — check the "Actions" tab on GitHub to watch tests run, then the image build.

### 2. Make the GHCR image public (one-time, optional)
By default packages pushed to GHCR are private. If you want to `docker pull` it without logging in:
GitHub repo -> **Packages** (right sidebar) -> click the package -> **Package settings** -> **Change visibility** -> Public.
(Not required for Render, since Render builds from your Dockerfile directly — this step only matters if you want the GHCR image itself to be publicly pullable.)

### 3. Deploy to Render (free tier)
- Go to render.com -> **New +** -> **Web Service**.
- Connect your GitHub account, select the `mlops-pipeline` repo.
- Render auto-detects the `Dockerfile`. Set:
  - **Environment**: Docker
  - **Instance Type**: Free
  - Leave build/start commands blank (Dockerfile handles it).
- Click **Create Web Service**. First build takes ~2-3 min (training happens during this build).
- Render gives you a URL like `https://mlops-pipeline.onrender.com`.
- From then on, every `git push` to `main` auto-redeploys (Render watches the repo directly).

**Railway alternative**: railway.app -> New Project -> Deploy from GitHub repo -> it also auto-detects the Dockerfile. Same free-tier flow.

### 4. Verify the live endpoint
```bash
curl https://<your-app>.onrender.com/health

curl -X POST https://<your-app>.onrender.com/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
# -> {"prediction":0,"label":"setosa"}
```

## Local testing (before you push anything)
```bash
pip install -r requirements.txt
pytest -q                      # run the test suite
python train_model.py          # train model.pkl locally
python app.py                  # run dev server on :8080
```

## Local Docker testing (optional, before relying on CI)
```bash
docker build -t mlops-pipeline .
docker run -p 8080:8080 mlops-pipeline
curl http://localhost:8080/health
```

## Notes on scope
- No DVC, no A/B testing, no model registry — intentionally, per the brief. The model is small enough to retrain in <5 seconds during the Docker build, so there's no versioning problem to solve yet.
- If `github.repository_owner` in `ci.yml` contains uppercase letters, GHCR tags require lowercase — either rename or hardcode a lowercase tag.
- Render/Railway free tiers spin down on inactivity; first request after idle may take 30-50s (cold start). That's expected, not a bug.
