import tkinter as tk

CELL_SIZE = 3
SPEED = 2

# After completing some project where I learned a TON, i always have Claude create and MD
# about what we did every step of the way and why it worked, what obstacles and bugs we overcame. 
# I load those into my Obsidian vault and read through them for fun in my free time so what I learned sticks.

ARROW = ["....##",
         "...##.",
         "..##..",
         ".##...",
         "##....",
         ".##...",
         "..##..",
         "...##.",
         "....##",]

SYMBOL = "v"

ROWS = len(ARROW)
COLS = len(ARROW[0])

get_arrow = {}
get_movement_arrow = {
    "^" : [0, -SPEED],
    "v" : [0, SPEED],
    "<" : [-SPEED, 0],
    ">" : [SPEED, 0]
}

window_x = 0
window_y = 500

def test_arrow_size():
    assert len(get_arrow["<"]) == ROWS
    assert len(get_arrow["<"][0]) == COLS

    assert len(get_arrow[">"]) == ROWS
    assert len(get_arrow[">"][0]) == COLS

    assert len(get_arrow["^"]) == COLS
    assert len(get_arrow["^"][0]) == ROWS

    assert len(get_arrow["v"]) == COLS
    assert len(get_arrow["v"][0]) == ROWS

def mirror(arr):
    ans = []
    for row in range(len(arr)):
        s = ""
        for col in range(len(arr[0]) - 1, -1, -1):
            s += arr[row][col]
        ans.append(s)

    return ans
    
def transpose(arr):
    ans = []
    for col in range(len(arr[0])):
        s = ""
        for row in range(len(arr)):
            s += arr[row][col]
        ans.append(s)

    return ans

def flip(arr):
    ans = []
    for row in range(len(arr) - 1, -1, -1):
        s = ""
        for col in range(len(arr[0])):
            s += arr[row][col]
        ans.append(s)

    return ans

def create_arrows():
    get_arrow["<"] = ARROW
    get_arrow[">"] = mirror(ARROW)
    get_arrow["^"] = transpose(ARROW)
    get_arrow["v"] = flip(transpose(ARROW))

    test_arrow_size()

def print_arrow(arrow):
    for s in arrow:
        print(s)

def draw_arrow(canvas, grid, color):
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == '#':
                x = col * CELL_SIZE
                y = row * CELL_SIZE
                canvas.create_rectangle(x, y, x +  CELL_SIZE, y + CELL_SIZE, fill=color, width=0)

def move(grid, movement):
    plus_x = movement[0]
    plus_y = movement[1]

    global window_x, window_y
    window_x += plus_x
    window_y += plus_y

    if window_x < -(CELL_SIZE * len(grid[0])):
        window_x = SCREEN_WIDTH

    elif window_x > SCREEN_WIDTH:
        window_x = 0

    elif window_y < -(CELL_SIZE * len(grid)):
        window_y = SCREEN_HEIGHT

    elif window_y > SCREEN_HEIGHT:
        window_y = 0

    window.geometry(f"+{round(window_x)}+{round(window_y)}")
    window.after(50, move, grid, movement)

def close_app(event):
    window.destroy()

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

grid = get_arrow[SYMBOL]

canvas = tk.Canvas(window, width=len(grid[0]) * CELL_SIZE, height=len(grid) * CELL_SIZE, background='red', highlightthickness=0)

draw_arrow(canvas, grid, "yellow")
canvas.pack()

canvas.bind('<Button-3>', close_app)

window.after(1, move, grid, get_movement_arrow[SYMBOL])

window.mainloop()
