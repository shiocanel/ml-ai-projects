import tkinter as tk


def close_app():
    main_window.destroy()

main_window = tk.Tk()

screen_width = main_window.winfo_screenwidth()
screen_height = main_window.winfo_screenheight()

main_window.geometry(f"{screen_width}x{screen_height}+0+0")
main_window.overrideredirect(True)
main_window.attributes(topmost=True)
main_window.attributes(transparentcolor="red")

canvas = tk.Canvas(main_window, width=screen_width, height=screen_height, background="red", highlightthickness=1)
canvas.create_rectangle(0, 0, 100, 100, fill="yellow", outline="blue")

canvas.pack()


main_window.after(5000, close_app)

main_window.mainloop()