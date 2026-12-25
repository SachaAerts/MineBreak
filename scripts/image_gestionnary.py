from PIL import Image, ImageDraw, ImageFont, ImageTk
from pathlib import Path
from .colors import COLORS, NUMBER_COLORS
from .layout import CELL_GAP

BASE_DIR = Path(__file__).resolve().parent.parent
MINE_IMAGE_PATH = BASE_DIR / "assets" / "images" / "mine.png"
FLAG_IMAGE_PATH = BASE_DIR / "assets" / "images" / "flag.png"
LOGO_IMAGE_PATH = BASE_DIR / "assets" / "images" / "logo.png"
PIXEL_FONT_PATH = BASE_DIR / "assets" / "fonts" / "PressStart2P-Regular.ttf"

TITLE_FONT_SIZE = 40
TITLE_SHADOW_OFFSET = 4

def get_logo_pil_image(images):
    if "logo_pil" not in images:
        images["logo_pil"] = Image.open(LOGO_IMAGE_PATH).convert("RGBA")
    return images["logo_pil"]


def get_logo_image(images):
    if "logo" not in images:
        images["logo"] = ImageTk.PhotoImage(get_logo_pil_image(images))
    return images["logo"]


def get_title_pil_image(images, title_text, title_color, title_shadow_color):
    key = f"title_pil_{title_text}"
    if key not in images:
        font = ImageFont.truetype(str(PIXEL_FONT_PATH), TITLE_FONT_SIZE)
        left, top, right, bottom = font.getbbox(title_text)
        width = right - left + TITLE_SHADOW_OFFSET
        height = bottom - top + TITLE_SHADOW_OFFSET

        image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        draw.fontmode = "1"
        draw.text(
            (TITLE_SHADOW_OFFSET - left, TITLE_SHADOW_OFFSET - top), title_text,
            font=font, fill=title_shadow_color,
        )
        draw.text((-left, -top), title_text, font=font, fill=title_color)
        images[key] = image
    return images[key]


def get_title_image(images, title_text, title_color, title_shadow_color):
    key = f"title_{title_text}"
    if key not in images:
        pil_image = get_title_pil_image(images, title_text, title_color, title_shadow_color)
        images[key] = ImageTk.PhotoImage(pil_image)
    return images[key]

def get_mine_image(images, cell_size):
    if "mine" not in images:
        inner_size = cell_size - CELL_GAP
        image = Image.open(MINE_IMAGE_PATH).convert("RGBA")
        image = image.resize((inner_size, inner_size), Image.Resampling.NEAREST)
        images["mine"] = ImageTk.PhotoImage(image)
    return images["mine"]


def get_flag_image(images, cell_size):
    if "flag" not in images:
        inner_size = cell_size - CELL_GAP
        image = Image.open(FLAG_IMAGE_PATH).convert("RGBA")
        image = image.resize((inner_size, inner_size), Image.Resampling.LANCZOS)
        images["flag"] = ImageTk.PhotoImage(image)
    return images["flag"]


def get_number_image(images, cell_size, number):
    key = f"number_{number}"
    if key not in images:
        inner_size = cell_size - CELL_GAP
        font_size = max(8, (inner_size // 2) // 8 * 8)
        font = ImageFont.truetype(str(PIXEL_FONT_PATH), font_size)

        image = Image.new("RGBA", (inner_size, inner_size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        draw.fontmode = "1"
        draw.text(
            (inner_size / 2, inner_size / 2), str(number),
            font=font, fill=NUMBER_COLORS.get(number, COLORS["text"]), anchor="mm",
        )
        images[key] = ImageTk.PhotoImage(image)
    return images[key]
