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

window = tk.Tk()
window.geometry("200x200")
canvas = tk.Canvas(window, width=200, height=200, background='red')

for i in range(3):
    canvas.create_rectangle(CELL_SIZE * i, 0, CELL_SIZE * (i + 1), CELL_SIZE, fill="blue", width=0)

canvas.pack()

for s in ARROW:
    print(s)

for row in range(len(ARROW)):
    for col in range(len(ARROW[i])):
        if ARROW[row][col] == '#':
            print(row, col, ARROW[row][col])
    

window.mainloop()

