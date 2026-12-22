import random

from collections import deque
from model.dataclass import Mine
from model.dataclass.case_board import CaseBoard
from model.dataclass.difficulty import Difficulty

class Board:
    def __init__(self, difficulty: Difficulty):
        self.cols = difficulty.cols
        self.rows = difficulty.rows
        self.mines = []
        self.game_board = self.create_board()

    def create_board(self):
        board = []
        for row in range(self.rows):
            board_row = []
            for col in range(self.cols):
                new_case = CaseBoard()
                new_case.row = row
                new_case.col = col
                board_row.append(new_case)
            board.append(board_row)

        return board

    def has_player_select_mine(self, row, col):
        return self.game_board[row][col].is_trap

    def reveal_all_mines(self):
        for mine in self.mines:
            self.game_board[mine.row][mine.col].is_hidden = False


######################################################## Generating board content ########################################################

    def generate_board(self, number_of_mines, first_case_selected_row, first_case_selected_col):
        self.define_first_case_selected_area(first_case_selected_row, first_case_selected_col)
        self.generate_mines(number_of_mines)
        self.generate_numbers()

    def define_first_case_selected_area(self, first_case_selected_row, first_case_selected_col):
        for row in range(first_case_selected_row - 1, first_case_selected_row + 2):
            for col in range(first_case_selected_col - 1, first_case_selected_col+ 2):
                if not (0 <= row < self.rows and 0 <= col < self.cols):
                    continue

                self.game_board[row][col].is_around_first_case_selected = True

    def generate_mines(self, number_of_mines):
        i = 0
        while i < number_of_mines:
            random_row = random.randint(0, self.rows - 1)
            random_col = random.randint(0, self.cols - 1)

            if (not self.is_case_free_to_create_mine(random_row, random_col) or
                    self.is_around_first_case_selected(random_row, random_col)):
                continue

            self.game_board[random_row][random_col].is_trap = True
            self.mines.append(Mine(random_row, random_col))
            i += 1

    def generate_numbers(self):
        for mine in self.mines:
            self.add_marker_to_around_mine(mine.row, mine.col)

    def add_marker_to_around_mine(self, mine_row, mine_col):
        for row in range(mine_row - 1, mine_row + 2):
            for col in range(mine_col - 1, mine_col + 2):
                if not (0 <= row < self.rows and 0 <= col < self.cols):
                    continue

                if self.is_case_free_to_create_mine(row, col):
                    self.game_board[row][col].number_of_mines_in_area += 1

    def is_case_free_to_create_mine(self, row, col):
        return not self.game_board[row][col].is_trap and self.game_board[row][col].is_hidden

    def is_around_first_case_selected(self, mine_row, mine_col):
        return self.game_board[mine_row][mine_col].is_around_first_case_selected


############################################################ Case reveal algorithm ############################################################

    def reveal_case(self, case_selected: CaseBoard):
        if case_selected.number_of_mines_in_area != 0:   #
            case_selected.is_hidden = False              # Verif if case selected is a number
            return 1                                     #

        number_of_case_revealed_now = 0
        return self.explore_cases(case_selected, number_of_case_revealed_now)

    def explore_cases(self, case_selected, number_of_case_revealed_now):
        queue = deque([case_selected])

        while queue:
            case = queue.popleft()

            if not case.is_hidden: continue
            case.is_hidden = False
            number_of_case_revealed_now += 1
            if case.number_of_mines_in_area != 0: continue

            queue = self.visit_neighbors(queue, case)

        return number_of_case_revealed_now

    def visit_neighbors(self, queue, case):
        for row in range(case.row - 1, case.row + 2):
            for col in range(case.col - 1, case.col + 2):
                if not (0 <= row < self.rows and 0 <= col < self.cols):
                    continue

                if not self.is_case_free(row, col) or (row == case.row and col == case.col):
                    continue

                queue.append(self.game_board[row][col])

        return queue

    def is_case_free(self, row, col):
        return not self.game_board[row][col].is_trap

    def is_case_a_number(self, row, col):
        return self.game_board[row][col].number_of_mines_in_area != 0