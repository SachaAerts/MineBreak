import random

from model.dataclass import Mine
from model.dataclass.case_board import CaseBoard
from model.dataclass.difficulty import Difficulty

class Board:
    def __init__(self, difficulty: Difficulty):
        self.cols = difficulty.cols
        self.rows = difficulty.rows
        self.mines = []
        self.game_board = [[CaseBoard() for _ in range(self.cols)] for _ in range(self.rows)]

######################################################## Generating board content ########################################################

    def generate_board(self, number_of_mines, first_case_selected_row, first_case_selected_col):
        self.define_first_case_selected_area(first_case_selected_row, first_case_selected_col)
        self.generate_mines(number_of_mines)

    def define_first_case_selected_area(self, first_case_selected_row, first_case_selected_col):
        for row in range(first_case_selected_row - 1, first_case_selected_row + 1):
            for col in range(first_case_selected_col - 1, first_case_selected_col+ 1):
                self.game_board[row][col].is_around_first_case_selected = True

    def generate_mines(self, number_of_mines):
        i = 0
        while i < number_of_mines - 1:
            random_row = random.randint(0, self.rows - 1)
            random_col = random.randint(0, self.cols - 1)

            if (self.is_case_free_to_create_mine(random_row, random_col) and
                    not self.is_around_first_case_selected(random_row, random_col)):
                continue

            self.game_board[random_row][random_col].is_trap = True
            self.mines.append(Mine(random_row, random_col))
            i += 1

    def generate_numbers(self):
        for mine in self.mines:
            self.add_marker_to_around_mine(mine.row, mine.col)

    def add_marker_to_around_mine(self, mine_row, mine_col):
        for row in range(mine_row - 1, mine_row + 1):
            for col in range(mine_col - 1, mine_col + 1):
                if self.is_case_free_to_create_mine(row, col):
                    self.game_board[row][col].number_of_mines_in_area += 1

    def is_case_free_to_create_mine(self, row, col):
        return not self.game_board[row][col].is_trap and self.game_board[row][col].is_hidden

    def is_around_first_case_selected(self, mine_row, mine_col):
        return self.game_board[mine_row][mine_col].is_around_first_case_selected

