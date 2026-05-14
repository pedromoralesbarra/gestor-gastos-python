from collections import defaultdict

from expense_tracker.models import Movement


def calculate_summary(movements: list[Movement]) -> dict[str, float]:
    income = sum(item.amount for item in movements if item.kind == "ingreso")
    expenses = sum(item.amount for item in movements if item.kind == "gasto")

    return {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses,
    }


def expenses_by_category(movements: list[Movement]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)

    for item in movements:
        if item.kind == "gasto":
            totals[item.category] += item.amount

    return dict(sorted(totals.items(), key=lambda entry: entry[1], reverse=True))


def filter_by_month(movements: list[Movement], year_month: str) -> list[Movement]:
    return [item for item in movements if item.date.startswith(year_month)]
