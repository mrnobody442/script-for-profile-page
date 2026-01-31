import tkinter as tk

window = tk.Tk()
window.title("App GUI")
window.geometry("300x200")

label_nama = tk.Label(window, text="nama: ")
label_nama.grid(row=0, column=0)

entry_nama = tk.Entry(window)
entry_nama.grid(row=0, column=1)


label_nama = tk.Label(window, text="Email: ")
label_nama.grid(row=1, column=0)

entry_nama = tk.Entry(window)
entry_nama.grid(row=1, column=1)

window.mainloop()