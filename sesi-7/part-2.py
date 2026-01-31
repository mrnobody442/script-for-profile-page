import tkinter as tk

window = tk.Tk()
window.title("Label")
window.geometry("300x200")

label = tk.Label(window, text="sapa saya")
label.pack()

window.mainloop()