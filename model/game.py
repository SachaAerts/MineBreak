from model.dataclass.difficulty import Difficulty
from model.board import Board
from model.timer import Timer

class Game:
    def __init__(self, difficulty: Difficulty):
        self.difficulty = difficulty
        self.flag_number = difficulty.mines
        self.timer = Timer()
        self.board = Board(difficulty)
        self.has_started = False

