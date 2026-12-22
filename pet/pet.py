import random
import tkinter as tk

MAX_CELL_SIZE = 4
MAX_SPEED = 4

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

SYMBOLS = [">", "<", "^", "v"]
COLORS = ["green", "blue", "yellow", "pink", "purple", "white", "black"]

ROWS = len(ARROW)
COLS = len(ARROW[0])

arrows = []
NO_ARROWS = 5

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
    def __init__(self, main_window, arrow_box, symbol, pos_x, pos_y, screen_width, screen_height, arrow_size, color, speed, movement):
        self.main_window = main_window
        self.arrow_box = arrow_box

        self.symbol = symbol
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.arrow_size = arrow_size
        self.color = color
        self.speed = speed
        self.movement = movement

        self.arrow_box.geometry(f"+{pos_x}+{pos_y}")

        self.arrow_box.overrideredirect(True)
        self.arrow_box.attributes(topmost=True)
        self.arrow_box.attributes(transparentcolor="red")

        self.grid = get_arrow[symbol]
        self.canvas = tk.Canvas(self.arrow_box, width=len(self.grid[0]) * self.arrow_size, height=len(self.grid) * self.arrow_size, background='red', highlightthickness=0)

        self.draw()

        self.canvas.pack()
        self.canvas.bind('<Button-3>', self.close_app)

    def draw(self):
        for row in range(len(self.grid)):
            for col in range(len(self.grid[0])):
                if self.grid[row][col] == '#':
                    x = col * self.arrow_size
                    y = row * self.arrow_size
                    self.canvas.create_rectangle(x, y, x +  self.arrow_size, y + self.arrow_size, fill=self.color, width=0)

    def print_arrow(self, arrow):
        for s in arrow:
            print(s)

    def move(self):
        plus_x = self.movement[0] * self.speed
        plus_y = self.movement[1] * self.speed

        self.pos_x += plus_x
        self.pos_y += plus_y

        if self.pos_x < -(self.arrow_size * len(self.grid[0])):
            self.pos_x = self.screen_width

        elif self.pos_x > self.screen_width:
            self.pos_x = -(self.arrow_size * len(self.grid[0])) 

        elif self.pos_y < -(self.arrow_size * len(self.grid)):
            self.pos_y = self.screen_height

        elif self.pos_y > self.screen_height:
            self.pos_y = -(self.arrow_size * len(self.grid))

        self.arrow_box.geometry(f"+{round(self.pos_x)}+{round(self.pos_y)}")

    def close_app(self, event):
        self.main_window.destroy()

def move_arrows():
    for arrow in arrows:
        arrow.move()

    main_window.after(50, move_arrows)
    
create_arrows()

main_window = tk.Tk()
main_window.withdraw()

screen_width = main_window.winfo_screenwidth()
screen_height = main_window.winfo_screenheight()

# NO_ARROWS : CPU percentage 
# 5: 0-10%
# 10: 4-16%
# 50: 7-16%
# 100: 14-19%

# smmoth(1-10):
# 5 = 9.9
# 20 = 8
# 40 = 7.2 i think this is bad
# 60 = 6.1 
for i in range(60):
    arrow_box = tk.Toplevel(main_window)

    symbol = random.choice(SYMBOLS)
    color = random.choice(COLORS)

    pos_x = random.randint(0, screen_width)
    pos_y = random.randint(0, screen_height)

    size = random.randint(3, MAX_CELL_SIZE)
    speed = random.randint(2, MAX_SPEED)
    movement = get_movement_arrow[symbol]

    arrow = Arrow(main_window, arrow_box, symbol, pos_x, pos_y, screen_width, screen_height, size, color, speed, movement)

    arrows.append(arrow)

main_window.after(50, move_arrows)

main_window.mainloop()
