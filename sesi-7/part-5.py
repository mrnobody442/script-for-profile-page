import tkinter as tk

window = tk.Tk()
window.title("App GUI")
window.geometry("300x200")

label_1 = tk.Label(window, text="label 1")
label_1.pack()

button = tk.Button(window, text="button(click me👆)")
button.pack()

label_2 = tk.Label(window, text="label 2")
label_2.pack()
window.mainloop()