import tkinter as tk

window = tk.Tk()
window.title("form sederhana")
window.geometry("300x150")

def sapa():
    nama = entry.get()
    label_hasil.config(text=f"hello {nama}")

label = tk.Label(window, text="masukkan nama: ")
label.pack()

entry = tk.Entry(window)
entry.pack()

tombol = tk.Button(window, text="sapa saya", command=sapa)
tombol.pack()

label_hasil = tk.Label(window, text="")
label_hasil.pack()
window.mainloop()