import tkinter as tk

from model import DIFFICULTIES, Game
from scripts import apply_transparent_backgrounds
from view import *


class GameController:
    def __init__(self, window: tk.Tk, sound_gestionnary):
        self.window = window
        self.current_view = None
        self.game = None
        self.sound_gestionnary = sound_gestionnary

    def change_view(self, view_class, **kwargs):
        old_view = self.current_view

        new_view = view_class(self.window, **kwargs)
        new_view.place(x=0, y=0, relwidth=1, relheight=1)
        if old_view is not None:
            new_view.lower(old_view)

        apply_transparent_backgrounds(new_view)
        new_view.lift()

        if old_view is not None:
            old_view.destroy()

        self.current_view = new_view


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
        # TODO: Faire la page de settings

    def go_to_stats(self):
        print("Going to stats")
        # TODO: Faire la page des scores.

    def quit(self):
        self.sound_gestionnary.stop_music()
        self.window.destroy()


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
        if not self.game.has_started:
            self.game.timer.start()
            self.current_view.update_timer()

        if self.game.has_player_select_mine(row, col):
            self.loose_game(row, col)
            return

        board = self.game.reveal_case(row, col)

        if self.game.has_player_win_game():
            self.win_game(board)
            return

        self.current_view.update_board(board)

    def loose_game(self, row, col):
        self.game.reveal_all_mines()
        board = self.game.reveal_case(row, col)
        self.current_view.update_board(board)
        self.game.end_timer()
        self.show_game_over()

    def win_game(self, board):
        self.game.reveal_all_mines()
        self.current_view.update_board(board)
        timer = self.game.end_timer()
        self.show_victory(timer)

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

########################################### VICTORY - GAME OVER  ###########################################

    def show_victory(self, timer):
        self.change_view(
            VictoryView,
            board=self.game.board,
            timer=timer,
            on_replay=self.replay,
            on_change_difficulty=self.change_difficulty,
            on_back_to_menu=self.back_to_menu,
            on_save_score=self.save_score,
        )

    def show_game_over(self):
        self.change_view(
            GameOverView,
            board=self.game.board,
            on_replay=self.replay,
            on_change_difficulty=self.change_difficulty,
            on_back_to_menu=self.back_to_menu,
        )

    def replay(self):
        self.show_party(self.game.difficulty)

    def change_difficulty(self):
        self.show_difficulties_list()

    def back_to_menu(self):
        self.show_menu()

    def save_score(self):
        print("saving score")
        # TODO: Faire en sorte de pouvoir sauvegarder le score

