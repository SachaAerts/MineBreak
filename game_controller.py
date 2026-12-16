import tkinter as tk

from model import DIFFICULTIES
from view import DifficultiesList
from view import Menu

class GameController:
    def __init__(self, window: tk.Tk):
        self.window = window
        self.current_view = None

    def show_menu(self):
        self.change_view(
            Menu,
            on_start_party=self.start_party,
            on_go_to_settings=self.go_to_settings,
            on_go_to_stats=self.go_to_stats,
            on_quit=self.window.destroy,
        )

    def change_view(self, view_class, **kwargs):
        if self.current_view is not None:
            self.current_view.destroy()

        self.current_view = view_class(self.window, **kwargs)
        self.current_view.pack(expand=True, fill="both")

    def show_difficulties_list(self):
        self.change_view(
            DifficultiesList,
            difficulties_list=DIFFICULTIES,
            on_select_difficulty=self.select_difficulty,
            on_back=self.show_menu,
        )

    def start_party(self):
        self.show_difficulties_list()

    def select_difficulty(self, difficulty):
        print(f"Starting party: {difficulty.name} ({difficulty.size_label}, {difficulty.mines} mines)")

    def go_to_settings(self):
        print("Going to settings")

    def go_to_stats(self):
        print("Going to stats")
