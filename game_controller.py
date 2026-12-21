import tkinter as tk

from model import DIFFICULTIES, Game
from view import DifficultiesListView, MenuView, GameView

class GameController:
    def __init__(self, window: tk.Tk):
        self.window = window
        self.current_view = None
        self.game = None

    def change_view(self, view_class, **kwargs):
        if self.current_view is not None:
            self.current_view.destroy()

        self.current_view = view_class(self.window, **kwargs)
        self.current_view.pack(expand=True, fill="both")


################################################   MENU   ################################################

    def show_menu(self):
        self.change_view(
            MenuView,
            on_go_to_difficulties_list=self.go_to_difficulties_list,
            on_go_to_settings=self.go_to_settings,
            on_go_to_stats=self.go_to_stats,
            on_quit=self.window.destroy,
        )

    def go_to_difficulties_list(self):
        self.show_difficulties_list()

    def go_to_settings(self):
        print("Going to settings")

    def go_to_stats(self):
        print("Going to stats")


#########################################   Difficulties list   #########################################

    def show_difficulties_list(self):
        self.change_view(
            DifficultiesListView,
            difficulties_list=DIFFICULTIES,
            on_select_difficulty=self.select_difficulty,
            on_back=self.show_menu,
        )

    def select_difficulty(self, difficulty):
        self.show_party(difficulty)


################################################   GAME   ################################################

    def show_party(self, difficulty):
        self.game = Game(difficulty)
        self.game.timer.start()
        self.change_view(
            GameView,
            board=self.game.board,
            mines=difficulty.mines,
            number_of_flags=self.game.flag_number,
            on_case_click=self.click_case,
            on_timer_tick=self.set_game_timer,
            on_give_up=self.give_up,
            on_plant_flag=self.plant_a_flag,
            on_take_down_flag=self.take_down_a_flag,
        )

    def set_game_timer(self):
        return self.game.timer.elapsed()

    def set_number_of_flags(self, number_of_flags):
        self.game.flag_number = number_of_flags
        self.current_view.update_flags(number_of_flags)

    def click_case(self, row, col):
        if not self.game.has_started: self.current_view.update_timer()

        if self.game.has_player_select_mine(row, col):
            self.game.reveal_all_mines()
            timer = self.game.end_timer()
            # TODO: Créer une fonction pour passer sur la fenetre de game over

        board = self.game.reveal_case(row, col)
        self.current_view.update_board(board)

    def plant_a_flag(self):
        if not self.game.is_possible_to_plant_a_flag(): return

        self.game.plant_a_flag()
        self.current_view.update_flags(self.game.flag_number)

    def take_down_a_flag(self):
        self.game.take_down_a_flag()
        self.current_view.update_flags(self.game.flag_number)


    def give_up(self):
        self.game.timer.stop()
        self.show_menu()
