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

SYMBOL = "^"

ROWS = len(ARROW)
COLS = len(ARROW[0])

get_arrow = {}
get_movement_arrow = {
    "^" : [0, -1],
    "v" : [0, 1],
    "<" : [-1, 0],
    ">" : [1, 0]
}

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
class Arrow:
    def __init__(self, window, symbol, pos_x, pos_y, screen_width, screen_height, arrow_size, color):
        self.symbol = symbol
        self.window = window
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.arrow_size = arrow_size
        self.color = color

        self.window.geometry(f"+{pos_x}+{pos_y}")

        self.window.overrideredirect(True)
        self.window.attributes(topmost=True)
        self.window.attributes(transparentcolor="red")

        grid = get_arrow[symbol]
        self.canvas = tk.Canvas(self.window, width=len(grid[0]) * self.arrow_size, height=len(grid) * self.arrow_size, background='red', highlightthickness=0)

        self.draw(self.canvas, grid, self.color)

        self.canvas.pack()
        self.canvas.bind('<Button-3>', self.close_app)

        self.window.after(1, self.move, grid, get_movement_arrow[SYMBOL])


    def draw(self, canvas, grid, color):
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == '#':
                    x = col * self.arrow_size
                    y = row * self.arrow_size
                    canvas.create_rectangle(x, y, x +  self.arrow_size, y + self.arrow_size, fill=color, width=0)

    def print_arrow(self, arrow):
        for s in arrow:
            print(s)

    def move(self, grid, movement):
        plus_x = movement[0] * SPEED
        plus_y = movement[1] * SPEED

        self.pos_x += plus_x
        self.pos_y += plus_y

        if self.pos_x < -(self.arrow_size * len(grid[0])):
            self.pos_x = self.screen_width

        elif self.pos_x > self.screen_width:
            self.pos_x = -(self.arrow_size * len(grid[0])) 

        elif self.pos_y < -(self.arrow_size * len(grid)):
            self.pos_y = self.screen_height

        elif self.pos_y > self.screen_height:
            self.pos_y = -(self.arrow_size * len(grid))

        self.window.geometry(f"+{round(self.pos_x)}+{round(self.pos_y)}")
        self.window.after(50, self.move, grid, movement)

    def close_app(self, event):
        self.window.destroy()


create_arrows()

window = tk.Tk()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

arrow = Arrow(SYMBOL, window, 0, 500, screen_width, screen_height, CELL_SIZE, "yellow")

arrow.print_arrow(get_arrow["<"])
arrow.print_arrow(get_arrow[">"])
arrow.print_arrow(get_arrow["^"])
arrow.print_arrow(get_arrow["v"])

window.mainloop()
