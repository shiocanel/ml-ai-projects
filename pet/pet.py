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

get_arrow = {}

window_x = 0
window_y = 500

def print_arrow(arrow):
    for s in arrow:
        print(s)

def mirror(arr):
    ans = []
    for row in range(ROWS):
        s = ""
        for col in range(COLS - 1, -1, -1):
            s += arr[row][col]
        ans.append(s)

    return ans
    
def transpose(arr):
    ans = []
    for col in range(COLS):
        s = ""
        for row in range(ROWS):
            s += arr[row][col]
        ans.append(s)

    return ans

def flip(arr):
    ans = []
    for row in range(COLS - 1, -1, -1):
        s = ""
        for col in range(ROWS):
            s += arr[row][col]
        ans.append(s)

    return ans

def create_arrows():
    get_arrow["<"] = ARROW
    get_arrow[">"] = mirror(ARROW)
    get_arrow["^"] = transpose(ARROW)
    get_arrow["v"] = flip(transpose(ARROW))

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

create_arrows()
print_arrow(get_arrow["<"])
print_arrow(get_arrow[">"])
print_arrow(get_arrow["^"])
print_arrow(get_arrow["v"])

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
