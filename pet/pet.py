import tkinter as tk

CELL_SIZE = 3

ARROW = ["....##",
         "...##.",
         "..##..",
         ".##...",
         "##....",
         ".##...",
         "..##..",
         "...##.",
         "....##",]

ROWS = len(ARROW)
COLS = len(ARROW[0])

window_x = 0
window_y = 500

def close_app(event):
    window.destroy()

def move(plus_x, plus_y):
    global window_x, window_y
    window_x += plus_x
    window_y += plus_y

    if window_x < -(CELL_SIZE * COLS):
        window_x = SCREEN_WIDTH

    window.geometry(f"+{round(window_x)}+{round(window_y)}")
    window.after(50, move, plus_x, plus_y)


window = tk.Tk()
SCREEN_WIDTH = window.winfo_screenwidth()
SCREEN_HEIGHT = window.winfo_screenheight()

window.geometry(f"+{window_x}+{window_y}")

window.overrideredirect(True)
window.attributes(topmost=True)
window.attributes(transparentcolor="red")

canvas = tk.Canvas(window, width=COLS * CELL_SIZE, height=ROWS * CELL_SIZE, background='red', highlightthickness=0)

for row in range(ROWS):
    for col in range(COLS):
        if ARROW[row][col] == '#':
            x = col * CELL_SIZE
            y = row * CELL_SIZE
            canvas.create_rectangle(x, y, x +  CELL_SIZE, y + CELL_SIZE, fill="blue", width=0)

canvas.pack()
canvas.bind('<Button-3>', close_app)

window.after(1, move, -0.4, 0)

window.mainloop()
