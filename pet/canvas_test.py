import random
import tkinter as tk

MAX_CELL_SIZE = 4
MAX_SPEED = 4

ARROW = [
    "....##",
    "...##.",
    "..##..",
    ".##...",
    "##....",
    ".##...",
    "..##..",
    "...##.",
    "....##",
]

SYMBOLS = [">", "<", "^", "v"]
COLORS = ["green", "blue", "yellow", "pink", "purple", "white", "black"]

ROWS = len(ARROW)
COLS = len(ARROW[0])

arrows = []
NO_ARROWS = 10

get_arrow = {}
get_movement_arrow = {
    "^": [0, -1],
    "v": [0, 1],
    "<": [-1, 0],
    ">": [1, 0],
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
    def __init__(
        self,
        arrow_id,
        canvas,
        symbol,
        pos_x,
        pos_y,
        screen_width,
        screen_height,
        cell_size,
        color,
        speed,
        movement,
        on_close,
    ):
        self.arrow_id = arrow_id
        self.canvas = canvas
        self.symbol = symbol
        self.grid = get_arrow[symbol]
        self.movement = movement
        self.speed = speed
        self.cell_size = cell_size
        self.color = color
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.on_close = on_close
        self.tag = f"arrow_{arrow_id}"

        self.draw()
        self.canvas.tag_bind(self.tag, "<Button-3>", self.close_app)

    def draw(self):
        for row in range(len(self.grid)):
            for col in range(len(self.grid[0])):
                if self.grid[row][col] == "#":
                    x = col * self.cell_size + self.pos_x
                    y = row * self.cell_size + self.pos_y
                    self.canvas.create_rectangle(
                        x,
                        y,
                        x + self.cell_size,
                        y + self.cell_size,
                        fill=self.color,
                        width=0,
                        tags=self.tag,
                    )

    def move(self):
        dx, dy = self.movement
        self.canvas.move(self.tag, dx * self.speed, dy * self.speed)

        bbox = self.canvas.bbox(self.tag)
        if bbox is not None:
            x1, y1, x2, y2 = bbox
            width = x2 - x1
            height = y2 - y1

            if dx > 0 and x1 >= self.screen_width:
                self.canvas.move(self.tag, -(self.screen_width + width), 0)
            elif dx < 0 and x2 <= 0:
                self.canvas.move(self.tag, self.screen_width + width, 0)

            if dy > 0 and y1 >= self.screen_height:
                self.canvas.move(self.tag, 0, -(self.screen_height + height))
            elif dy < 0 and y2 <= 0:
                self.canvas.move(self.tag, 0, self.screen_height + height)

    def close_app(self, _event):
        self.on_close()


def close_app_main():
    main_window.destroy()


def close_app(_event):
    main_window.destroy()


def move_arrows():
    for arrow in arrows:
        arrow.move()

    main_window.after(50, move_arrows)


create_arrows()

main_window = tk.Tk()

screen_width = main_window.winfo_screenwidth()
screen_height = main_window.winfo_screenheight()

main_window.geometry(f"{screen_width}x{screen_height}+0+0")
main_window.overrideredirect(True)
main_window.attributes(topmost=True)
main_window.attributes(transparentcolor="red")

canvas = tk.Canvas(
    main_window,
    width=screen_width,
    height=screen_height,
    background="red",
    highlightthickness=0,
)
canvas.pack()

for i in range(NO_ARROWS):
    symbol = random.choice(SYMBOLS)
    color = random.choice(COLORS)

    pos_x = random.randint(0, screen_width)
    pos_y = random.randint(0, screen_height)

    cell_size = random.randint(3, MAX_CELL_SIZE)
    speed = random.randint(2, MAX_SPEED)
    movement = get_movement_arrow[symbol]

    arrow = Arrow(
        arrow_id=i,
        canvas=canvas,
        symbol=symbol,
        pos_x=pos_x,
        pos_y=pos_y,
        screen_width=screen_width,
        screen_height=screen_height,
        cell_size=cell_size,
        color=color,
        speed=speed,
        movement=movement,
        on_close=close_app_main,
    )
    arrows.append(arrow)

canvas.bind("<Button-3>", close_app)
main_window.after(50, move_arrows)

main_window.mainloop()
