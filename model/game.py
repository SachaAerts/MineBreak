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

    def reveal_case(self, row, col):
        if not self.has_started:
            # TODO: Faire la logique pour révéler une case
            # TODO: Générer les mines et les chiffres
            self.has_started = True
            return

        # Appeler la fonction pour reveal une case
