import tkinter as tk

CELL_SIZE = 50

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

def close_app(event):
    window.destroy()

window = tk.Tk()
window.geometry(f"{COLS * CELL_SIZE}x{ROWS * CELL_SIZE}")
window.overrideredirect(True)
window.attributes(topmost=True)

canvas = tk.Canvas(window, width=COLS * CELL_SIZE, height=ROWS * CELL_SIZE, background='red')

for row in range(ROWS):
    for col in range(COLS):
        if ARROW[row][col] == '#':
            x = col * CELL_SIZE
            y = row * CELL_SIZE
            canvas.create_rectangle(x, y, x +  CELL_SIZE, y + CELL_SIZE, fill="blue", width=0)

canvas.pack()
canvas.bind('<Button-3>', close_app)


window.mainloop()
