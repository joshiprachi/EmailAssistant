import json
from json import JSONDecodeError
from pathlib import Path

MEMORY_FILE = Path(__file__).resolve().parent / "memory.json"


def load_memory() -> dict[str, str]:
    try:
        with MEMORY_FILE.open("r", encoding="utf-8") as file_obj:
            data = json.load(file_obj)
            return data if isinstance(data, dict) else {}
    except FileNotFoundError:
        return {}
    except JSONDecodeError:
        return {}


def save_memory(data: dict[str, str]) -> None:
    with MEMORY_FILE.open("w", encoding="utf-8") as file_obj:
        json.dump(data, file_obj, indent=2)
