from dataclasses import dataclass

@dataclass(frozen=True)
class Difficulty:
    name: str
    rows: int
    cols: int
    mines: int

    @property
    def size_label(self):
        return f"{self.rows} × {self.cols}"


DIFFICULTIES = (
    Difficulty("Débutant", 9, 9, 10),
    Difficulty("Intermédiaire", 16, 16, 40),
    Difficulty("Expert", 16, 30, 99),
)
