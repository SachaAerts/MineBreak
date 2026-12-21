from dataclasses import dataclass

@dataclass(frozen=False)
class CaseBoard:
    is_around_first_case_selected: bool = False
    number_of_mines_in_area: int = 0
    is_trap: bool = False
    is_hidden: bool = True
    row = -1
    col = -1