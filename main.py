import tkinter as tk
from view.menu import Menu
from scripts.colors import COLORS

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700

def start_game():
    window = create_window()
    menu = Menu(window)
    menu.create_menu()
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