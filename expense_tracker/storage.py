import json
from pathlib import Path

from expense_tracker.models import Movement


DATA_FILE = Path("data") / "movimientos.json"


def load_movements(path: Path = DATA_FILE) -> list[Movement]:
    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        raw_movements = json.load(file)

    return [Movement.from_dict(item) for item in raw_movements]


def save_movements(movements: list[Movement], path: Path = DATA_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            [movement.to_dict() for movement in movements],
            file,
            indent=2,
            ensure_ascii=False,
        )
