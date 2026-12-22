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
        self.number_of_remaining_valid_cells = (difficulty.rows * difficulty.cols) - difficulty.mines

    def has_player_select_mine(self, row, col):
        return self.board.has_player_select_mine(row, col)

    def reveal_all_mines(self):
        self.board.reveal_all_mines()

    def end_timer(self):
        self.timer.stop()
        return self.timer.elapsed()

    def reveal_case(self, row, col):
        if not self.has_started:
            self.has_started = True
            self.board.generate_board(self.difficulty.mines, row, col)

        number_of_case_revealed_now = self.board.reveal_case(self.board.game_board[row][col])
        self.number_of_remaining_valid_cells -= number_of_case_revealed_now
        return self.board.game_board

    def has_player_win_game(self):
        return self.number_of_remaining_valid_cells == 0

    # TODO: Faire un bouton pour accéder aux paramètres -> Doit mettre pause au chrono

    def is_possible_to_plant_a_flag(self):
        return self.flag_number > 0

    def plant_a_flag(self):
        self.flag_number -= 1

    def take_down_a_flag(self):
        self.flag_number += 1