import csv
from pathlib import Path

from expense_tracker.models import Movement


EXPORT_FILE = Path("exports") / "movimientos.csv"


def export_to_csv(movements: list[Movement], path: Path = EXPORT_FILE) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "tipo", "fecha", "descripcion", "categoria", "monto"])

        for item in movements:
            writer.writerow(
                [
                    item.id,
                    item.kind,
                    item.date,
                    item.description,
                    item.category,
                    f"{item.amount:.2f}",
                ]
            )

    return path
