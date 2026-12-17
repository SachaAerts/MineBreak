from model.dataclass.case_board import CaseBoard
from model.dataclass.difficulty import Difficulty

class Board:
    def __init__(self, difficulty: Difficulty):
        self.cols = difficulty.cols
        self.rows = difficulty.rows
        self.game_board = [[CaseBoard() for _ in range(self.cols)] for _ in range(self.rows)]

    # TODO: Faire un algo qui permet de générer les mines et les chiffres dans le board