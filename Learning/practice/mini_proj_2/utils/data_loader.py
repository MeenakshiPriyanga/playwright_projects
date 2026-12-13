import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_json(file_path):
    with open(PROJECT_ROOT / file_path, "r") as file:
        return json.load(file)
