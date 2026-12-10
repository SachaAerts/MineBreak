import tkinter as tk
from pathlib import Path
from scripts.button_creator import create_button

BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "images" / "logo.png"

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
VERSION = "v0.1"

COLORS = {
    "background": "#1e1e2e",
    "panel": "#2a2b3d",
    "panel_hover": "#363850",
    "accent": "#6C8CFF",
    "accent_hover": "#859FFF",
    "danger": "#F16B73",
    "text": "#F2F3F5",
    "text_secondary": "#A5AAB6",
}

FONT_FAMILY = "Arial"

def start_game():
    window = create_window()
    create_menu(window)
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

def create_menu(window):
    content = tk.Frame(window, bg=COLORS["background"])
    content.place(relx=0.5, rely=0.5, anchor="center")

    logo = tk.PhotoImage(file=LOGO_PATH)
    label_logo = tk.Label(content, image=logo, bg=COLORS["background"])
    label_logo.image = logo
    label_logo.pack()

    subtitle = tk.Label(
        content,
        text="Un démineur minimaliste pour vos pauses",
        bg=COLORS["background"],
        fg=COLORS["text_secondary"],
        font=(FONT_FAMILY, 12),
    )
    subtitle.pack(pady=(12, 48))

    start_button = create_button(
        content, "Jouer", start_party,
        bg=COLORS["accent"], fg="white",
        hover_bg=COLORS["accent_hover"],
    )

    settings_button = create_button(
        content, "Paramètres", go_to_settings,
        bg=COLORS["panel"], fg=COLORS["text"],
        hover_bg=COLORS["panel_hover"],
    )

    stats_button = create_button(
        content, "Statistiques", go_to_stats,
        bg=COLORS["panel"], fg=COLORS["text"],
        hover_bg=COLORS["panel_hover"],
    )

    exit_button = create_button(
        content, "Quitter", window.destroy,
        bg=COLORS["panel"], fg=COLORS["danger"],
        hover_bg=COLORS["danger"], hover_fg="white",
    )

    start_button.pack(pady=(0, 16))
    for button in (settings_button, stats_button, exit_button):
        button.pack(pady=5)

    version_label = tk.Label(
        window,
        text=VERSION,
        bg=COLORS["background"],
        fg=COLORS["text_secondary"],
        font=(FONT_FAMILY, 10),
    )
    version_label.place(relx=1.0, rely=1.0, anchor="se", x=-16, y=-12)

def start_party():
    print("Start")


def go_to_settings():
    print("Go to settings")


def go_to_stats():
    print("Go to stats")


if __name__ == "__main__":
    start_game()