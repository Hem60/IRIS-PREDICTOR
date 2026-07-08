"""
Flask inference API.

Endpoints:
  GET  /health   -> liveness check (used by Render/Railway + tests)
  POST /predict  -> {"features": [5.1, 3.5, 1.4, 0.2]} -> {"prediction": 0, "label": "setosa"}
"""
import os
from flask import Flask, request, jsonify
from model import load_model

app = Flask(__name__, static_folder="static")
model = load_model()

IRIS_LABELS = ["setosa", "versicolor", "virginica"]


@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.get("/health")
def health():
    return jsonify(status="ok"), 200


@app.post("/predict")
def predict():
    data = request.get_json(silent=True)
    if not data or "features" not in data:
        return jsonify(error="Missing 'features' in request body"), 400

    features = data["features"]
    if not isinstance(features, list) or len(features) != 4:
        return jsonify(error="'features' must be a list of 4 floats"), 400

    try:
        features = [float(x) for x in features]
    except (TypeError, ValueError):
        return jsonify(error="'features' must all be numeric"), 400

    pred = int(model.predict([features])[0])
    return jsonify(prediction=pred, label=IRIS_LABELS[pred]), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
