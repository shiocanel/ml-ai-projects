# https://tkdocs.com/tutorial/windows.html

import tkinter as tk


def close_app(event):
    second.destroy()

main = tk.Tk()
second = tk.Toplevel(main)

main_label = tk.Label(main, text="main")
second_label = tk.Label(second, text="second")

main_label.pack()
second_label.pack()

main.withdraw() # only second is shown

second.bind('<Button-3>', close_app)

main.mainloop()