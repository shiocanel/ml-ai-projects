import tkinter as tk


def close_app_main():
    main_window.destroy()
def close_app(event):
    main_window.destroy()


def move():
    canvas.move(rectangle, -5, 0)

    x1, _, _, _ = canvas.coords(rectangle)
    if x1 >= screen_width:
        canvas.move(rectangle, -screen_width - 100, 0)

    if x1 <= -100:
        canvas.move(rectangle, screen_width + 100, 0)

    main_window.after(50, move)

main_window = tk.Tk()

screen_width = main_window.winfo_screenwidth()
screen_height = main_window.winfo_screenheight()

main_window.geometry(f"{screen_width}x{screen_height}+0+0")
main_window.overrideredirect(True)
main_window.attributes(topmost=True)
main_window.attributes(transparentcolor="red")

canvas = tk.Canvas(main_window, width=screen_width, height=screen_height, background="red", highlightthickness=0)
rectangle = canvas.create_rectangle(0, 0, 100, 100, fill="yellow", outline="blue")

canvas.pack()

canvas.bind('<Button-3>', close_app)
main_window.after(50, move)

# main_window.after(10000, close_app_main)

main_window.mainloop()