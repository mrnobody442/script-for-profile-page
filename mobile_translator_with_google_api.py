import tkinter as tk
from tkinter import ttk
from googletrans import Translator, LANGUAGES
import cv2

# ----------------- Translator -----------------
translator = Translator()

# Language mapping
lang_names = {v.title(): k for k, v in LANGUAGES.items()}
langs_sorted = sorted(lang_names.keys())

# ----------------- Functions -----------------
def translate_text():
    try:
        src_name = src_lang_var.get()
        dest_name = dest_lang_var.get()

        if src_name not in lang_names or dest_name not in lang_names:
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, "⚠️ Select valid languages.")
            return

        src_code = lang_names[src_name]
        dest_code = lang_names[dest_name]

        text = input_text.get("1.0", tk.END).strip()

        if not text:
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, "⚠️ Please enter text.")
            return

        translated = translator.translate(text, src=src_code, dest=dest_code)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated.text)

    except Exception as e:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, f"Error: {e}")

def swap_languages():
    a = src_lang_var.get()
    b = dest_lang_var.get()
    src_lang_var.set(b)
    dest_lang_var.set(a)

def open_camera():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera not accessible")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Translator Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# ----------------- UI -----------------
root = tk.Tk()
root.title("Smart Translator AI")
root.geometry("800x560")
root.configure(bg="#0f172a")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="🌐 Smart Translator AI",
    font=("Segoe UI", 22, "bold"),
    bg="#0f172a",
    fg="white"
)
title.pack(pady=15)

# Container
container = tk.Frame(root, bg="#1e293b")
container.pack(padx=20, pady=10, fill="both", expand=True)

# -------- Language Picker --------
lang_box = tk.Frame(container, bg="#1e293b")
lang_box.pack(pady=15)

# Labels
tk.Label(lang_box, text="From", bg="#1e293b", fg="white", font=("Segoe UI", 10)).grid(row=0, column=0, pady=5)
tk.Label(lang_box, text="To", bg="#1e293b", fg="white", font=("Segoe UI", 10)).grid(row=0, column=2, pady=5)

src_lang_var = tk.StringVar(value="English")
dest_lang_var = tk.StringVar(value="Indonesian")

src_menu = ttk.Combobox(
    lang_box, textvariable=src_lang_var, values=langs_sorted,
    width=22, state="readonly"
)
src_menu.grid(row=1, column=0, padx=15)

swap_btn = tk.Button(
    lang_box, text="🔁", font=("Segoe UI", 14),
    bg="#334155", fg="white", width=4, command=swap_languages
)
swap_btn.grid(row=1, column=1)

dest_menu = ttk.Combobox(
    lang_box, textvariable=dest_lang_var, values=langs_sorted,
    width=22, state="readonly"
)
dest_menu.grid(row=1, column=2, padx=15)

# -------- Input --------
tk.Label(container, text="Input Text", bg="#1e293b", fg="white", font=("Segoe UI", 11)).pack(anchor="w", padx=20)

input_text = tk.Text(container, height=5, width=75, font=("Segoe UI", 11))
input_text.pack(pady=5)

# -------- Buttons --------
btn_frame = tk.Frame(container, bg="#1e293b")
btn_frame.pack(pady=15)

translate_btn = tk.Button(
    btn_frame, text="Translate",
    font=("Segoe UI", 11, "bold"),
    bg="#22c55e", fg="white",
    padx=25, pady=10,
    command=translate_text
)
translate_btn.grid(row=0, column=0, padx=15)

camera_btn = tk.Button(
    btn_frame, text="Open Camera",
    font=("Segoe UI", 11, "bold"),
    bg="#3b82f6", fg="white",
    padx=25, pady=10,
    command=open_camera
)
camera_btn.grid(row=0, column=1, padx=15)

# -------- Output --------
tk.Label(container, text="Translated Text", bg="#1e293b", fg="white", font=("Segoe UI", 11)).pack(anchor="w", padx=20)

output_text = tk.Text(container, height=5, width=75, font=("Segoe UI", 11))
output_text.pack(pady=5)

# Footer
footer = tk.Label(
    root,
    text="Camera: Press 'Q' to close",
    bg="#0f172a", fg="#94a3b8",
    font=("Segoe UI", 9)
)
footer.pack(pady=5)

root.mainloop()
