import tkinter as tk

from scripts import *

TITLE_TEXT = "GAME OVER"

TITLE_SHADOW_COLOR = "#7A2E35"

BUTTONS_SPACING = 8


class GameOverView(tk.Frame):
    def __init__(self, parent: tk.Tk, board, on_replay, on_change_difficulty, on_back_to_menu, flags=None):
        super().__init__(parent, bg=COLORS["background"], bd=0, highlightthickness=0)
        init_transparency(self)

        self.board = board
        self.flags = flags or set()

        self.on_replay = on_replay
        self.on_change_difficulty = on_change_difficulty
        self.on_back_to_menu = on_back_to_menu

        self.cell_size = compute_cell_size(board.rows, board.cols)
        self.images = {}

        self.create_game_over()

    def create_game_over(self):
        make_transparent(self, self)

        content = tk.Frame(self, bg=COLORS["background"], bd=0, highlightthickness=0)
        content.place(relx=0.5, rely=0.5, anchor="center")
        make_transparent(self, content)

        title = self.create_title(content)
        title.pack(pady=(0, 20))

        board_canvas = self.create_board(content)
        board_canvas.pack()

        buttons = self.create_buttons(content)
        buttons.pack(pady=(20, 0))


############################################################## Title ##############################################################

    def create_title(self, parent):
        title_image = get_title_image(self.images, TITLE_TEXT, COLORS["danger"], TITLE_SHADOW_COLOR)
        title = tk.Label(parent, image=title_image, borderwidth=0, highlightthickness=0)
        title_pil_image = get_title_pil_image(self.images, TITLE_TEXT, COLORS["danger"], TITLE_SHADOW_COLOR)
        make_transparent(self, title, foreground=title_pil_image)
        return title


############################################################## Board ##############################################################

    def create_board(self, parent):
        rows, cols = self.board.rows, self.board.cols

        canvas = tk.Canvas(
            parent,
            width=compute_board_width(rows, cols),
            height=compute_board_height(rows, cols),
            bg=COLORS["panel"],
            highlightthickness=0,
        )

        for row, cases_row in enumerate(self.board.game_board):
            for col, case in enumerate(cases_row):
                self.draw_cell(canvas, row, col, case)

        return canvas

    def draw_cell(self, canvas, row, col, case):
        x = BOARD_PADDING + col * self.cell_size
        y = BOARD_PADDING + row * self.cell_size
        inner_size = self.cell_size - CELL_GAP

        if case.is_hidden:
            fill = COLORS["panel_hover"]
        elif case.is_trap:
            fill = COLORS["danger"]
        else:
            fill = COLORS["background"]
        canvas.create_rectangle(x, y, x + inner_size, y + inner_size, fill=fill, outline="")

        if case.is_hidden:
            image = get_flag_image(self.images, self.cell_size) if (row, col) in self.flags else None
        elif case.is_trap:
            image = get_mine_image(self.images, self.cell_size)
        elif case.number_of_mines_in_area != 0:
            image = get_number_image(self.images, self.cell_size, case.number_of_mines_in_area)
        else:
            image = None

        if image is not None:
            canvas.create_image(x, y, image=image, anchor="nw")


############################################################# Buttons #############################################################

    def create_buttons(self, parent):
        buttons = tk.Frame(parent, bg=COLORS["background"], bd=0, highlightthickness=0)
        make_transparent(self, buttons)

        replay_button = create_button(
            buttons, "Rejouer", self.on_replay,
            bg=COLORS["accent"], fg="white",
            hover_bg=COLORS["accent_hover"],
            width=16, font=(FONT_FAMILY, 12, "bold"),
        )

        difficulty_button = create_button(
            buttons, "Difficultés", self.on_change_difficulty,
            bg=COLORS["panel"], fg=COLORS["text"],
            hover_bg=COLORS["panel_hover"],
            width=16, font=(FONT_FAMILY, 12, "bold"),
        )

        menu_button = create_button(
            buttons, "Menu", self.on_back_to_menu,
            bg=COLORS["panel"], fg=COLORS["text"],
            hover_bg=COLORS["panel_hover"],
            width=16, font=(FONT_FAMILY, 12, "bold"),
        )

        for button in (replay_button, difficulty_button, menu_button):
            button.pack(side="left", padx=BUTTONS_SPACING)

        return buttons
