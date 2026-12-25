import tkinter as tk

from scripts import create_button
from scripts import COLORS
from scripts import get_logo_image, get_logo_pil_image
from scripts import init_transparency, make_transparent

VERSION = "v0.1"
FONT_FAMILY = "Arial"

class MenuView(tk.Frame):
    def __init__(self, parent: tk.Tk, on_go_to_difficulties_list, on_go_to_settings, on_go_to_stats, on_quit):
        super().__init__(parent, bg=COLORS["background"], bd=0, highlightthickness=0)
        init_transparency(self)

        self.on_go_to_difficulties_list = on_go_to_difficulties_list
        self.on_go_to_settings = on_go_to_settings
        self.on_go_to_stats = on_go_to_stats
        self.on_quit = on_quit

        self.images = {}

        self.create_menu()

    def create_menu(self):
        make_transparent(self, self)

        content = tk.Frame(self, bg=COLORS["background"], bd=0, highlightthickness=0)
        content.place(relx=0.5, rely=0.5, anchor="center")
        make_transparent(self, content)

        logo = get_logo_image(self.images)
        label_logo = tk.Label(content, image=logo, borderwidth=0, highlightthickness=0)
        label_logo.image = logo
        label_logo.pack()
        make_transparent(self, label_logo, foreground=get_logo_pil_image(self.images))

        subtitle = tk.Label(
            content,
            text="Un démineur minimaliste pour vos pauses",
            bg=COLORS["background"], bd=0, highlightthickness=0,
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 12),
        )
        subtitle.pack(pady=(12, 48))
        make_transparent(self, subtitle)

        self.create_buttons(content)

        version_label = tk.Label(
            self,
            text=VERSION,
            bg=COLORS["background"], bd=0, highlightthickness=0,
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 10),
        )
        version_label.place(relx=1.0, rely=1.0, anchor="se", x=-16, y=-12)
        make_transparent(self, version_label)

    def create_buttons(self, content):
        start_button = create_button(
            content, "Jouer", self.on_go_to_difficulties_list,
            bg=COLORS["accent"], fg="white",
            hover_bg=COLORS["accent_hover"],
        )

        settings_button = create_button(
            content, "Paramètres", self.on_go_to_settings,
            bg=COLORS["panel"], fg=COLORS["text"],
            hover_bg=COLORS["panel_hover"],
        )

        stats_button = create_button(
            content, "Statistiques", self.on_go_to_stats,
            bg=COLORS["panel"], fg=COLORS["text"],
            hover_bg=COLORS["panel_hover"],
        )

        exit_button = create_button(
            content, "Quitter", self.on_quit,
            bg=COLORS["panel"], fg=COLORS["danger"],
            hover_bg=COLORS["danger"], hover_fg="white",
        )

        start_button.pack(pady=(0, 16))
        for button in (settings_button, stats_button, exit_button):
            button.pack(pady=5)
