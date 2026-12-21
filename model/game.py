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
            self.has_started = True
            self.board.generate_board(self.difficulty.mines, row, col)
            return self.board.reveal_case(self.board.game_board[row][col])

        return self.board.reveal_case(self.board.game_board[row][col])

    # TODO: Faire la condition de victoire et de défaite
    # TODO: Faire un bouton de pause
    # TODO: Faire un bouton pour accéder aux paramètres
