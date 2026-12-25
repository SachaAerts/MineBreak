import tkinter as tk

from scripts import create_button
from scripts import COLORS
from scripts import init_transparency, make_transparent

FONT_FAMILY = "Arial"

CARD_WIDTH = 230
CARD_HEIGHT = 280
CARD_BORDER = 2

PREVIEW_WIDTH = 160
PREVIEW_HEIGHT = 90
PREVIEW_CELL = 5


class DifficultiesListView(tk.Frame):
    def __init__(self, parent: tk.Tk, difficulties_list, on_select_difficulty, on_back):
        super().__init__(parent, bg=COLORS["background"], bd=0, highlightthickness=0)
        init_transparency(self)

        self.on_select_difficulty = on_select_difficulty
        self.on_back = on_back

        self.create_difficulties_list(difficulties_list)

    def create_difficulties_list(self, difficulties_list):
        make_transparent(self, self)

        content = tk.Frame(self, bg=COLORS["background"], bd=0, highlightthickness=0)
        content.place(relx=0.5, rely=0.5, anchor="center")
        make_transparent(self, content)

        title = tk.Label(
            content,
            text="Choisir une difficulté",
            bg=COLORS["background"], bd=0, highlightthickness=0,
            fg=COLORS["text"],
            font=(FONT_FAMILY, 28, "bold"),
        )
        title.pack()
        make_transparent(self, title)

        subtitle = tk.Label(
            content,
            text="Sélectionnez la taille du plateau",
            bg=COLORS["background"], bd=0, highlightthickness=0,
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 12),
        )
        subtitle.pack(pady=(12, 48))
        make_transparent(self, subtitle)

        cards = tk.Frame(content, bg=COLORS["background"], bd=0, highlightthickness=0)
        cards.pack()
        make_transparent(self, cards)
        for index, difficulty in enumerate(difficulties_list):
            card = self.create_card(cards, difficulty)
            card.grid(row=0, column=index, padx=12)

        back_button = create_button(
            content, "Retour", self.on_back,
            bg=COLORS["panel"], fg=COLORS["text"],
            hover_bg=COLORS["panel_hover"],
        )
        back_button.pack(pady=(48, 0))

    def create_card(self, parent, difficulty):
        card = tk.Frame(
            parent,
            bg=COLORS["panel"],
            width=CARD_WIDTH,
            height=CARD_HEIGHT,
            highlightthickness=CARD_BORDER,
            highlightbackground=COLORS["panel"],
            cursor="hand2",
        )
        card.pack_propagate(False)

        name_label = tk.Label(
            card,
            text=difficulty.name,
            bg=COLORS["panel"],
            fg=COLORS["text"],
            font=(FONT_FAMILY, 16, "bold"),
        )
        name_label.pack(pady=(24, 16))

        preview = self.create_preview(card, difficulty)
        preview.pack()

        size_label = tk.Label(
            card,
            text=difficulty.size_label,
            bg=COLORS["panel"],
            fg=COLORS["accent"],
            font=(FONT_FAMILY, 22, "bold"),
        )
        size_label.pack(pady=(16, 4))

        mines_label = tk.Label(
            card,
            text=f"{difficulty.mines} mines",
            bg=COLORS["panel"],
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 12),
        )
        mines_label.pack()

        self.bind_card_events(card, difficulty)
        return card

    def create_preview(self, parent, difficulty):
        preview = tk.Canvas(
            parent,
            width=PREVIEW_WIDTH,
            height=PREVIEW_HEIGHT,
            bg=COLORS["panel"],
            highlightthickness=0,
        )

        grid_width = difficulty.cols * PREVIEW_CELL
        grid_height = difficulty.rows * PREVIEW_CELL
        offset_x = (PREVIEW_WIDTH - grid_width) // 2
        offset_y = (PREVIEW_HEIGHT - grid_height) // 2

        for row in range(difficulty.rows):
            for col in range(difficulty.cols):
                x = offset_x + col * PREVIEW_CELL
                y = offset_y + row * PREVIEW_CELL
                preview.create_rectangle(
                    x, y, x + PREVIEW_CELL - 1, y + PREVIEW_CELL - 1,
                    fill=COLORS["background"], outline="",
                )

        return preview

    def bind_card_events(self, card, difficulty):
        widgets = [card, *card.winfo_children()]

        def set_hover(hovered):
            bg = COLORS["panel_hover"] if hovered else COLORS["panel"]
            border = COLORS["accent"] if hovered else COLORS["panel"]
            card.config(bg=bg, highlightbackground=border)
            for child in card.winfo_children():
                child.config(bg=bg)

        def on_leave(event):
            hovered_widget = card.winfo_containing(event.x_root, event.y_root)
            if hovered_widget not in widgets:
                set_hover(False)

        for widget in widgets:
            widget.config(cursor="hand2")
            widget.bind("<Button-1>", lambda event: self.on_select_difficulty(difficulty))
            widget.bind("<Enter>", lambda event: set_hover(True))
            widget.bind("<Leave>", on_leave)
