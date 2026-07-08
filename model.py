"""
Model training and loading utilities.

Kept separate from app.py and train_model.py so both the API
and the test suite can import the same load_model() function.
"""
import joblib
from pathlib import Path
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

MODEL_PATH = Path(__file__).parent / "model.pkl"


def train_model():
    """Train a simple classifier and save it to disk. Deterministic (fixed seed)."""
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    acc = clf.score(X_test, y_test)
    print(f"Trained model. Test accuracy: {acc:.4f}")

    joblib.dump(clf, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")
    return clf, acc


def load_model():
    """Load the trained model from disk. Trains it first if missing."""
    if not MODEL_PATH.exists():
        train_model()
    return joblib.load(MODEL_PATH)
