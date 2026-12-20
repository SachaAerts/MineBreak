from dataclasses import dataclass

@dataclass(frozen=True)
class Mine:
    row: int
    col: int