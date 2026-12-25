import tkinter as tk

from scripts import *

TITLE_TEXT = "VICTOIRE"

TITLE_COLOR = "#5FD38D"
TITLE_SHADOW_COLOR = "#2E6B47"

BUTTONS_SPACING = 8
HEADER_SPACING = 24


class VictoryView(tk.Frame):
    def __init__(self, parent: tk.Tk, board, timer, on_replay, on_change_difficulty, on_back_to_menu, on_save_score):
        super().__init__(parent, bg=COLORS["background"], bd=0, highlightthickness=0)
        init_transparency(self)

        self.board = board
        self.timer = timer

        self.on_replay = on_replay
        self.on_change_difficulty = on_change_difficulty
        self.on_back_to_menu = on_back_to_menu
        self.on_save_score = on_save_score

        self.cell_size = compute_cell_size(board.rows, board.cols)
        self.images = {}

        self.create_victory()

    def create_victory(self):
        make_transparent(self, self)

        content = tk.Frame(self, bg=COLORS["background"], bd=0, highlightthickness=0)
        content.place(relx=0.5, rely=0.5, anchor="center")
        make_transparent(self, content)

        header = self.create_header(content)
        header.pack(pady=(0, 20))

        board_canvas = self.create_board(content)
        board_canvas.pack()

        buttons = self.create_buttons(content)
        buttons.pack(pady=(20, 0))


############################################################## Header ##############################################################

    def create_header(self, parent):
        header = tk.Frame(parent, bg=COLORS["background"], bd=0, highlightthickness=0)
        make_transparent(self, header)

        title = self.create_title(header)
        title.pack(side="left", padx=(0, HEADER_SPACING))

        timer_panel = self.create_timer_panel(header)
        timer_panel.pack(side="left")

        return header

    def create_title(self, parent):
        title_image = get_title_image(self.images, TITLE_TEXT, TITLE_COLOR, TITLE_SHADOW_COLOR)
        title = tk.Label(parent, image=title_image, borderwidth=0, highlightthickness=0)
        title_pil_image = get_title_pil_image(self.images, TITLE_TEXT, TITLE_COLOR, TITLE_SHADOW_COLOR)
        make_transparent(self, title, foreground=title_pil_image)
        return title

    def create_timer_panel(self, parent):
        panel = tk.Frame(parent, bg=COLORS["panel"], padx=20, pady=6)

        title_label = tk.Label(
            panel,
            text="TEMPS",
            bg=COLORS["panel"],
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 9, "bold"),
        )
        title_label.pack()

        value_label = tk.Label(
            panel,
            text=self.timer,
            bg=COLORS["panel"],
            fg=COLORS["accent"],
            font=(FONT_FAMILY, 20, "bold"),
        )
        value_label.pack()

        return panel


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

        fill = COLORS["panel_hover"] if case.is_hidden else COLORS["background"]
        canvas.create_rectangle(x, y, x + inner_size, y + inner_size, fill=fill, outline="")

        if case.is_hidden:
            image = get_flag_image(self.images, self.cell_size)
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

        save_button = create_button(
            buttons, "Sauvegarder", self.on_save_score,
            bg=TITLE_COLOR, fg=COLORS["background"],
            hover_bg=TITLE_SHADOW_COLOR, hover_fg="white",
            width=16, font=(FONT_FAMILY, 12, "bold"),
        )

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

        for button in (save_button, replay_button, difficulty_button, menu_button):
            button.pack(side="left", padx=BUTTONS_SPACING)

        return buttons
