from dataclasses import asdict, dataclass


@dataclass
class Movement:
    id: str
    kind: str
    date: str
    description: str
    category: str
    amount: float

    def to_dict(self) -> dict[str, str | float]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "Movement":
        return cls(
            id=str(data["id"]),
            kind=str(data["kind"]),
            date=str(data["date"]),
            description=str(data["description"]),
            category=str(data["category"]),
            amount=float(data["amount"]),
        )
