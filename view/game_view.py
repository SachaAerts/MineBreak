import tkinter as tk

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageTk
from scripts import create_button
from scripts import COLORS
from model import DIFFICULTIES

BASE_DIR = Path(__file__).resolve().parent.parent
MINE_IMAGE_PATH = BASE_DIR / "assets" / "images" / "mine.png"
FLAG_IMAGE_PATH = BASE_DIR / "assets" / "images" / "flag.png"
PIXEL_FONT_PATH = BASE_DIR / "assets" / "fonts" / "PressStart2P-Regular.ttf"

FONT_FAMILY = "Arial"

RIGHT_CLICK_EVENTS = ("<Button-2>", "<Button-3>")
CELL_EVENTS = ("<Button-1>", *RIGHT_CLICK_EVENTS, "<Enter>", "<Leave>")
NUMBER_COLORS = {
    1: "#6C8CFF",
    2: "#5FD38D",
    3: "#F16B73",
    4: "#B48CFF",
    5: "#FFB86C",
    6: "#5FD3D3",
    7: "#F2F3F5",
    8: "#A5AAB6",
}

TIMER_REFRESH_MS = 1000

BOARD_MAX_WIDTH = 920
BOARD_MAX_HEIGHT = 520
BOARD_PADDING = 12
CELL_MAX_SIZE = 40
CELL_GAP = 2

def compute_cell_size(rows, cols):                                                                          #
    return min(                                                                                             #
        CELL_MAX_SIZE,                                                                                      #
        (BOARD_MAX_WIDTH - 2 * BOARD_PADDING) // cols,                                                      #
        (BOARD_MAX_HEIGHT - 2 * BOARD_PADDING) // rows,                                                     #
    )                                                                                                       #  Header size
                                                                                                            #
def compute_board_width(rows, cols):                                                              #
    return cols * compute_cell_size(rows, cols) + 2 * BOARD_PADDING - CELL_GAP                              #
                                                                                                            #
HEADER_WIDTH = max(compute_board_width(difficulty.rows, difficulty.cols) for difficulty in DIFFICULTIES)    #
HEADER_COLUMNS = 4                                                                                          #


class GameView(tk.Frame):
    def __init__(self, parent: tk.Tk, board, mines, number_of_flags, on_case_click, on_timer_tick, on_give_up,
                 on_plant_flag, on_take_down_flag):
        super().__init__(parent, bg=COLORS["background"])

        self.board = board
        self.mines = mines
        self.number_of_flags = number_of_flags

        self.on_case_click = on_case_click
        self.on_timer_tick = on_timer_tick
        self.on_give_up = on_give_up
        self.on_plant_flag = on_plant_flag
        self.on_take_down_flag = on_take_down_flag

        self.timer_label = None
        self.timer_job = None
        self.flags_label = None

        self.board_canvas = None
        self.cells = []
        self.revealed_cells = set()
        self.flags = {}  # (row, col) -> flag image id on the canvas
        self.cell_size = compute_cell_size(board.rows, board.cols)
        self.images = {}

        self.create_game()

    def create_game(self):
        content = tk.Frame(self, bg=COLORS["background"])
        content.place(relx=0.5, rely=0.5, anchor="center")

        header = self.create_header(content)
        header.pack(fill="x", pady=(0, 20))

        board_canvas = self.create_board(content)
        board_canvas.pack()


############################################################## Header ##############################################################

    def create_header(self, parent):
        header = tk.Frame(parent, bg=COLORS["background"])
        for column in range(HEADER_COLUMNS):
            header.columnconfigure(
                column, weight=1, uniform="header", minsize=HEADER_WIDTH // HEADER_COLUMNS
            )

        mines_panel = self.create_info_panel(header, "Mines", str(self.mines))
        mines_panel.grid(row=0, column=0, sticky="w")

        flags_panel, self.flags_label = self.create_info_panel(
            header, "Drapeaux", str(self.number_of_flags), return_value_label=True
        )
        flags_panel.grid(row=0, column=1)

        timer_panel, self.timer_label = self.create_info_panel(
            header, "Temps", "00:00", return_value_label=True
        )
        timer_panel.grid(row=0, column=2)

        give_up_button = create_button(
            header, "Abandonner", self.on_give_up,
            bg=COLORS["panel"], fg=COLORS["danger"],
            hover_bg=COLORS["danger"], hover_fg="white",
            width=12, font=(FONT_FAMILY, 12, "bold"),
        )
        give_up_button.grid(row=0, column=3, sticky="e")

        return header


############################################################## Board ##############################################################

    def create_board(self, parent):
        rows, cols = self.board.rows, self.board.cols
        cell_size = self.cell_size

        canvas = tk.Canvas(
            parent,
            width=compute_board_width(rows, cols),
            height=rows * cell_size + 2 * BOARD_PADDING - CELL_GAP,
            bg=COLORS["panel"],
            highlightthickness=0,
        )

        self.cells = []
        for row in range(rows):
            cells_row = []
            for col in range(cols):
                x = BOARD_PADDING + col * cell_size
                y = BOARD_PADDING + row * cell_size
                cell = canvas.create_rectangle(
                    x, y, x + cell_size - CELL_GAP, y + cell_size - CELL_GAP,
                    fill=COLORS["panel_hover"], outline="",
                )
                self.bind_cell_events(canvas, cell, row, col)
                cells_row.append(cell)
            self.cells.append(cells_row)

        self.board_canvas = canvas
        return canvas

    def bind_cell_events(self, canvas, cell, row, col):
        canvas.tag_bind(cell, "<Button-1>", lambda event: self.handle_left_click(row, col))
        for event_name in RIGHT_CLICK_EVENTS:
            canvas.tag_bind(cell, event_name, lambda event: self.toggle_flag(row, col))
        canvas.tag_bind(cell, "<Enter>", lambda event: self.set_cell_hover(canvas, cell, True))
        canvas.tag_bind(cell, "<Leave>", lambda event: self.set_cell_hover(canvas, cell, False))


############################################################# Flags #############################################################

    def handle_left_click(self, row, col):
        if (row, col) in self.flags:
            return
        self.on_case_click(row, col)

    def toggle_flag(self, row, col):
        if (row, col) in self.flags:
            self.remove_flag(row, col)
            self.on_take_down_flag()
        elif self.number_of_flags > 0:
            self.place_flag(row, col)
            self.on_plant_flag()

    def place_flag(self, row, col):
        canvas = self.board_canvas
        x, y = canvas.coords(self.cells[row][col])[:2]
        # "disabled" so the image doesn't catch mouse events: hover and clicks still reach the cell under it
        self.flags[(row, col)] = canvas.create_image(
            x, y, image=self.get_flag_image(), anchor="nw", state="disabled"
        )

    def remove_flag(self, row, col):
        self.board_canvas.delete(self.flags.pop((row, col)))


############################################################ Updaters ############################################################

    def update_flags(self, number_of_flags):
        self.number_of_flags = number_of_flags
        self.flags_label.config(text=str(number_of_flags))

    def update_timer(self):
        self.timer_label.config(text=self.on_timer_tick())
        self.timer_job = self.after(TIMER_REFRESH_MS, self.update_timer)

    def update_board(self, game_board=None):
        if game_board is None:
            game_board = self.board.game_board

        for row, cases_row in enumerate(game_board):
            for col, case in enumerate(cases_row):
                if case.is_hidden or (row, col) in self.revealed_cells:
                    continue
                self.reveal_cell(row, col, case)

    def reveal_cell(self, row, col, case):
        canvas = self.board_canvas
        cell = self.cells[row][col]

        if (row, col) in self.flags:
            self.remove_flag(row, col)
            self.on_take_down_flag()

        self.disable_cell(canvas, cell)
        canvas.itemconfig(cell, fill=COLORS["danger"] if case.is_trap else COLORS["background"])
        self.revealed_cells.add((row, col))

        if case.is_trap:
            image = self.get_mine_image()
        elif case.number_of_mines_in_area != 0:
            image = self.get_number_image(case.number_of_mines_in_area)
        else:
            return

        x, y = canvas.coords(cell)[:2]
        canvas.create_image(x, y, image=image, anchor="nw")


############################################################# Images #############################################################

    def get_mine_image(self):
        if "mine" not in self.images:
            inner_size = self.cell_size - CELL_GAP
            image = Image.open(MINE_IMAGE_PATH).convert("RGBA")
            image = image.resize((inner_size, inner_size), Image.Resampling.NEAREST)
            self.images["mine"] = ImageTk.PhotoImage(image)
        return self.images["mine"]

    def get_flag_image(self):
        if "flag" not in self.images:
            inner_size = self.cell_size - CELL_GAP
            image = Image.open(FLAG_IMAGE_PATH).convert("RGBA")
            image = image.resize((inner_size, inner_size), Image.Resampling.LANCZOS)
            self.images["flag"] = ImageTk.PhotoImage(image)
        return self.images["flag"]

    def get_number_image(self, number):
        key = f"number_{number}"
        if key not in self.images:
            inner_size = self.cell_size - CELL_GAP
            font_size = max(8, (inner_size // 2) // 8 * 8)
            font = ImageFont.truetype(str(PIXEL_FONT_PATH), font_size)

            image = Image.new("RGBA", (inner_size, inner_size), (0, 0, 0, 0))
            draw = ImageDraw.Draw(image)
            draw.fontmode = "1"
            draw.text(
                (inner_size / 2, inner_size / 2), str(number),
                font=font, fill=NUMBER_COLORS.get(number, COLORS["text"]), anchor="mm",
            )
            self.images[key] = ImageTk.PhotoImage(image)
        return self.images[key]


######################################################### Static methods #########################################################

    @staticmethod
    def set_cell_hover(canvas, cell, hovered):
        canvas.itemconfig(cell, fill=COLORS["accent"] if hovered else COLORS["panel_hover"])
        canvas.config(cursor="hand2" if hovered else "")

    @staticmethod
    def disable_cell(canvas, cell):
        for event in CELL_EVENTS:
            canvas.tag_unbind(cell, event)
        canvas.config(cursor="")

    @staticmethod
    def create_info_panel(parent, title, value, return_value_label=False):
        panel = tk.Frame(parent, bg=COLORS["panel"], padx=20, pady=6)

        title_label = tk.Label(
            panel,
            text=title.upper(),
            bg=COLORS["panel"],
            fg=COLORS["text_secondary"],
            font=(FONT_FAMILY, 9, "bold"),
        )
        title_label.pack()

        value_label = tk.Label(
            panel,
            text=value,
            bg=COLORS["panel"],
            fg=COLORS["accent"],
            font=(FONT_FAMILY, 20, "bold"),
        )
        value_label.pack()

        if return_value_label:
            return panel, value_label
        return panel
