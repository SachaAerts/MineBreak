import tkinter as tk
from scripts.colors import COLORS
from scripts.layout import WINDOW_WIDTH, WINDOW_HEIGHT
from game_controller import GameController
from model import Sound

def start_game():
    # TODO: Faire les parametres et les importer ici
    window = create_window()
    sound_gestionnary = Sound(0.1, "tiles_under_glass.ogg") # TODO: Changer par les parametres stockés dans le json
    game_controller = GameController(window, sound_gestionnary)

    game_controller.show_menu()
    sound_gestionnary.start_music()

    window.mainloop()

def create_window():
    window = tk.Tk()
    window.title("MineBreak")
    window.resizable(False, False)
    window.configure(bg=COLORS["background"])
    center_window(window, WINDOW_WIDTH, WINDOW_HEIGHT)
    return window

def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")


if __name__ == "__main__":
    start_game()