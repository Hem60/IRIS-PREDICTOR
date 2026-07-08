# Iris Species Predictor & MLOps Pipeline

A complete, production-ready MLOps pipeline featuring a trained machine learning model served via a Flask API, a gorgeous interactive dark-mode frontend, automated containerization, and fully configured CI/CD.

Developed using Python (scikit-learn, Flask, pytest), Docker, GitHub Actions, and Render.

---

## 🌟 Features

* **Machine Learning Model:** RandomForest classifier trained on the classic Iris dataset, achieving ~96%+ test accuracy.
* **Interactive Frontend:** A stunning, responsive dark-mode UI with glassmorphic cards, sliders for feature inputs, and real-time auto-predictions as you drag the sliders.
* **REST API:** Exposed `/health` and `/predict` endpoints served via production WSGI (Gunicorn).
* **Automated CI/CD:** GitHub Actions workflow that automatically runs unit tests on every push, builds a Docker container, trains the model *inside* the container for reproducibility, and pushes the image to GitHub Container Registry (GHCR).
* **Cloud Deployment:** Production configuration for a one-click deployment using Render Blueprints (`render.yaml`).

---

## 📁 Repository Structure

| File / Folder | Description |
|---|---|
| `app.py` | Flask API serving the inference endpoints and the frontend page |
| `static/index.html` | Rich, responsive frontend user interface (HTML/CSS/JS) |
| `model.py` | Core machine learning training and loading utilities |
| `train_model.py` | CLI entry point to train and save the model (`model.pkl`) |
| `test_app.py` | Automated testing suite using `pytest` to verify API and model predictions |
| `Dockerfile` | Builds the self-contained container image, training the model during build |
| `.github/workflows/ci.yml` | GitHub Actions CI/CD configuration (runs tests, builds, and pushes to GHCR) |
| `render.yaml` | Render Blueprint configuration for automated cloud deployment |
| `requirements.txt` | Pinned python package dependencies |

---

## 🚀 Local Setup & Testing

### 1. Set Up Virtual Environment

To avoid dependency conflicts, create and activate a Python virtual environment:

* **On Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
  .venv\Scripts\Activate.ps1
  ```
* **On Windows (Command Prompt):**
  ```cmd
  python -m venv .venv
  .venv\Scripts\activate.bat
  ```
* **On macOS/Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Automated Tests
Execute the test suite locally to verify the model and API logic:
```bash
pytest -v
```

### 4. Train the Model Locally
Generate the model pickle file (`model.pkl`):
```bash
python train_model.py
```

### 5. Run the Local Server
```bash
python app.py
```
Visit **`http://localhost:8080`** in your browser to interact with the sliders and see live predictions!

---

## 🐳 Docker Testing (Optional)

If you have Docker installed locally, you can build and run the container production setup:

```bash
# Build the Docker image (automatically trains the model during build)
docker build -t iris-predictor .

# Run the container
docker run -p 8080:8080 iris-predictor
```
Open `http://localhost:8080` to view the app running inside the container.

---

## 🔄 CI/CD & Deployment

### GitHub Actions (CI)
On every push to the `main` branch, `.github/workflows/ci.yml` triggers automatically:
1. Sets up Python and installs dependencies.
2. Runs the `pytest` test suite.
3. If all tests pass, it logs into the **GitHub Container Registry (GHCR)**.
4. Dynamically downcases the repository owner name (preventing uppercase username errors) and pushes the built Docker image to `ghcr.io/`<your-username>`/mlops-pipeline:latest`.

### Deploying to Render (CD)
This project is configured to deploy for free on Render:
1. Go to [Render](https://render.com/) and click **New +** -> **Blueprint**.
2. Select this repository.
3. Render will read `render.yaml` and spin up your Web Service automatically on the free tier.
4. Your app will be live at `https://<your-app-name>.onrender.com`.

---

## 📡 API Endpoints

### 1. Health Check
* **Method:** `GET`
* **URL:** `/health`
* **Response:**
  ```json
  {
    "status": "ok"
  }
  ```

### 2. Predict Species
* **Method:** `POST`
* **URL:** `/predict`
* **Headers:** `Content-Type: application/json`
* **Request Body:**
  ```json
  {
    "features": [5.1, 3.5, 1.4, 0.2]
  }
  ```
  *(Features represent: `[sepal_length, sepal_width, petal_length, petal_width]`)*
* **Response:**
  ```json
  {
    "label": "setosa",
    "prediction": 0
  }
  ```
  *(Labels can be: `setosa` (0), `versicolor` (1), or `virginica` (2))*
