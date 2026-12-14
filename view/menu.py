import tkinter as tk
from pathlib import Path
from game_controller import *
from scripts.button_creator import create_button
from scripts.colors import COLORS

BASE_DIR = Path(__file__).resolve().parent.parent
LOGO_PATH = BASE_DIR / "assets" / "images" / "logo.png"

VERSION = "v0.1"
FONT_FAMILY = "Arial"

class Menu:
    def __init__(self, window: tk.Tk):
        self.window = window

    def create_menu(self):
        content = tk.Frame(self.window, bg=COLORS["background"])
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

        self.create_buttons(content)

        version_label = tk.Label(
            self.window,
            text=VERSION,
            bg=COLORS["background"],
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 10),
        )
        version_label.place(relx=1.0, rely=1.0, anchor="se", x=-16, y=-12)

    def create_buttons(self, content):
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
            content, "Quitter", self.window.destroy,
            bg=COLORS["panel"], fg=COLORS["danger"],
            hover_bg=COLORS["danger"], hover_fg="white",
        )

        start_button.pack(pady=(0, 16))
        for button in (settings_button, stats_button, exit_button):
            button.pack(pady=5)