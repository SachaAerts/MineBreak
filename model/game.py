from model.dataclass.difficulty import Difficulty
from model.board import Board

class Game:
    def __init__(self, difficulty: Difficulty):
        self.difficulty = difficulty
        self.flag_number = difficulty.mines
        self.timer = 0
        self.board = Board(difficulty)

    # TODO: Faire une classe pour le timer

