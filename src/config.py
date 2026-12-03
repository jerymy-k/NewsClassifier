import json
from pathlib import Path

ROOT_DIR   = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT_DIR / "models"
DATA_DIR   = ROOT_DIR / "data" / "processed"

with open(MODELS_DIR / "config.json", encoding="utf-8") as f:
    _config = json.load(f)

MAX_LENGTH    = _config["max_length"]
VOCAB_SIZE    = _config["vocab_size"]
NUM_CLASSES   = _config["num_classes"]
ID2LABEL      = {int(k): v for k, v in _config["id2label"].items()}

EMBEDDING_DIM = 100
RANDOM_STATE  = 42