import tkinter as tk
from tkinter import filedialog, messagebox

def caesar_cipher(text, shift, decrypt=False):
    if decrypt:
        shift = -shift
    shift = shift % 26
    result_chars = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result_chars.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result_chars.append(ch)
    return "".join(result_chars)

def process_text(mode):
    in_text = entry_message.get("1.0", tk.END).strip()
    if mode == "Decrypt" and not in_text:
        alt = output.get("1.0", tk.END).strip()
        if alt:
            in_text = alt

    if not in_text:
        messagebox.showerror("Error", "No text to process.")
        return

    try:
        shift = int(entry_shift.get().strip())
    except ValueError:
        messagebox.showerror("Error", "Shift must be an integer!")
        return

    result = caesar_cipher(in_text, shift, decrypt=(mode == "Decrypt"))

    output.delete("1.0", tk.END)
    output.insert(tk.END, result)

def load_file():
    filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All files", "*.*")])
    if filepath:
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                entry_message.delete("1.0", tk.END)
                entry_message.insert(tk.END, f.read())
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file:\n{e}")

def save_file():
    filepath = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text Files", "*.txt"), ("All files", "*.*")])
    if filepath:
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(output.get("1.0", tk.END).rstrip("\n"))
            messagebox.showinfo("Saved", "File saved successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file:\n{e}")

def copy_output_to_input():
    txt = output.get("1.0", tk.END).strip()
    if not txt:
        messagebox.showinfo("Info", "Output is empty.")
        return
    entry_message.delete("1.0", tk.END)
    entry_message.insert(tk.END, txt)


root = tk.Tk()
root.title("Caesar Cipher Tool")
root.geometry("900x600")
root.config(bg="#f5f5dc")   # light beige background
root.minsize(700, 500)      # minimum size
root.resizable(True, True)  # allow resizing


title_label = tk.Label(root, text="🔐 Caesar Cipher", font=("Arial", 22, "bold"),
                       bg="#f5f5dc", fg="#2c3e50")
title_label.pack(pady=12)


entry_message = tk.Text(root, height=8, font=("Courier", 12),
                        bg="#ffffff", fg="#2c3e50", insertbackground="black", wrap="word")
entry_message.pack(fill="both", expand=True, padx=15, pady=8)
entry_message.insert("1.0", "Type or load text here...")


shift_frame = tk.Frame(root, bg="#f5f5dc")
shift_frame.pack(pady=6)
tk.Label(shift_frame, text="Shift Value:", font=("Arial", 12),
         bg="#f5f5dc", fg="#2c3e50").pack(side=tk.LEFT, padx=6)
entry_shift = tk.Entry(shift_frame, width=10, font=("Arial", 12),
                       bg="#ffffff", fg="#2c3e50", insertbackground="black")
entry_shift.insert(0, "3")
entry_shift.pack(side=tk.LEFT)


frame = tk.Frame(root, bg="#f5f5dc")
frame.pack(pady=12)

btn_style = {"width": 14, "height": 2, "font": ("Arial", 11, "bold")}

tk.Button(frame, text="Encrypt", command=lambda: process_text("Encrypt"),
          bg="#27ae60", fg="white", **btn_style).grid(row=0, column=0, padx=8)
tk.Button(frame, text="Decrypt", command=lambda: process_text("Decrypt"),
          bg="#e74c3c", fg="white", **btn_style).grid(row=0, column=1, padx=8)
tk.Button(frame, text="📂 Load File", command=load_file,
          bg="#2980b9", fg="white", **btn_style).grid(row=0, column=2, padx=8)
tk.Button(frame, text="💾 Save File", command=save_file,
          bg="#8e44ad", fg="white", **btn_style).grid(row=0, column=3, padx=8)
tk.Button(frame, text="➡️ Copy Output → Input", command=copy_output_to_input,
          bg="#f39c12", fg="white", width=20, height=2,
          font=("Arial", 11, "bold")).grid(row=0, column=4, padx=8)


output_label = tk.Label(root, text="Output:", font=("Arial", 14, "bold"),
                        bg="#f5f5dc", fg="#2c3e50")
output_label.pack(pady=(10, 0))
output = tk.Text(root, height=10, font=("Courier", 12),
                 bg="#ffffff", fg="#2c3e50", insertbackground="black", wrap="word")
output.pack(fill="both", expand=True, padx=15, pady=8)

root.mainloop()
