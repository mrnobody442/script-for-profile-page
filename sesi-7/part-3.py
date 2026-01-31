import tkinter as tk


def sapa():
    print("hello teman-teman")
window = tk.Tk()
window.title("program sapa")
window.geometry("300x150")

label = tk.Label(window, text="app sapa")
label.pack(padx=5)


tombol = tk.Button(window, text="click me", command=sapa)
tombol.pack()

label.pack()

window.mainloop()