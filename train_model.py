"""
Entry point for training. Run this once locally to generate model.pkl,
and it's also run automatically inside the Docker build.
"""
from model import train_model

if __name__ == "__main__":
    train_model()
