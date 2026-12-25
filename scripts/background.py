import tkinter as tk
from pathlib import Path

from PIL import Image, ImageTk

from .layout import WINDOW_WIDTH, WINDOW_HEIGHT

BASE_DIR = Path(__file__).resolve().parent.parent
BACKGROUND_IMAGE_PATH = BASE_DIR / "assets" / "images" / "background.jpeg"

_background_image = None


def get_background_image():
    global _background_image
    if _background_image is None:
        image = Image.open(BACKGROUND_IMAGE_PATH).convert("RGB")
        scale = max(WINDOW_WIDTH / image.width, WINDOW_HEIGHT / image.height)
        resized = image.resize(
            (round(image.width * scale), round(image.height * scale)), Image.Resampling.LANCZOS
        )
        left = (resized.width - WINDOW_WIDTH) // 2
        top = (resized.height - WINDOW_HEIGHT) // 2
        _background_image = resized.crop((left, top, left + WINDOW_WIDTH, top + WINDOW_HEIGHT))
    return _background_image


def init_transparency(view):
    view.transparent_widgets = []
    view.background_photos = []


def make_transparent(view, widget, foreground=None):
    view.transparent_widgets.append((widget, foreground))


def apply_transparent_backgrounds(view):
    view.update_idletasks()
    background = get_background_image()
    root_x, root_y = view.winfo_rootx(), view.winfo_rooty()

    for widget, foreground in view.transparent_widgets:
        x = widget.winfo_rootx() - root_x
        y = widget.winfo_rooty() - root_y
        width, height = widget.winfo_width(), widget.winfo_height()
        if width <= 1 or height <= 1:
            continue

        crop = background.crop((x, y, x + width, y + height)).convert("RGBA")
        if foreground is not None:
            crop.alpha_composite(foreground)

        photo = ImageTk.PhotoImage(crop)
        view.background_photos.append(photo)

        if isinstance(widget, tk.Label):
            widget.config(image=photo, compound="center" if widget.cget("text") else "none")
        else:
            backdrop = tk.Label(widget, image=photo, borderwidth=0, highlightthickness=0)
            backdrop.place(x=0, y=0, relwidth=1, relheight=1)
            backdrop.lower()
