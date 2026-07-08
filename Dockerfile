FROM python:3.11-slim

WORKDIR /app

# Install deps first (separate layer -> cached unless requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY model.py train_model.py app.py ./
COPY static/ ./static/

# Train the model INSIDE the image build. This means the image is
# self-contained and reproducible -- no need to commit a .pkl to git.
RUN python train_model.py

# Render/Railway inject PORT at runtime; default to 8080 for local docker run
ENV PORT=8080
EXPOSE 8080

# gunicorn is the production WSGI server (Flask's built-in server is dev-only)
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT} app:app"]
