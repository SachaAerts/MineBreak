import tkinter as tk

def create_button(
    parent,
    text,
    command,
    bg,
    fg,
    hover_bg,
    hover_fg=None,
    width=22,
    font=("Arial", 14, "bold"),
):
    if hover_fg is None:
        hover_fg = fg

    button = tk.Label(
        parent,
        text=text,
        bg=bg,
        fg=fg,
        font=font,
        width=width,
        pady=12,
        cursor="hand2",
    )

    button.bind("<Button-1>", lambda event: command())
    button.bind("<Enter>", lambda event: button.config(bg=hover_bg, fg=hover_fg))
    button.bind("<Leave>", lambda event: button.config(bg=bg, fg=fg))

    return button