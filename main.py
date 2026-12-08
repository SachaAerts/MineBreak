import tkinter as tk

def start_game():
    window = create_window()
    window.mainloop()

def create_window():
    window = tk.Tk()
    window.title("MineBreak")
    window.geometry("1000x700")
    window.minsize(800, 600)
    window.resizable(False, False)
    window.configure(bg="#1e1e2e")

    mainFrame = tk.Frame(window)

    return window

if __name__ == '__main__':
    start_game()