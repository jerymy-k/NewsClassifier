import json
from pathlib import Path

def get_path(folder_name: str, create: bool = True) -> Path:

    """Return the absolute path of a project folder, e.g. 'models' or 'data/processed'.

    Works from anywhere (notebooks/, app/, project root).
    If create=True, the folder is created when it doesn't exist yet.
    """
    ROOT_DIR   = Path(__file__).resolve().parent.parent
    path = ROOT_DIR / folder_name
    if create:
        path.mkdir(parents=True, exist_ok=True)
    return path

MODELS_DIR = get_path("models")
DATA_DIR   = get_path("data/processed")

with open(MODELS_DIR / "config.json", encoding="utf-8") as f:
    _config = json.load(f)

MAX_LENGTH    = _config["max_length"]
VOCAB_SIZE    = _config["vocab_size"]
NUM_CLASSES   = _config["num_classes"]
ID2LABEL      = {int(k): v for k, v in _config["id2label"].items()}

EMBEDDING_DIM = 100
RANDOM_STATE  = 42
