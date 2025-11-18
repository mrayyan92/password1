import tkinter as tk
from tkinter import messagebox

def check_strength():
    password = entry.get()
    length = len(password)

    if length == 0:
        messagebox.showinfo("Result", "Please enter a password.")
    elif length < 6:
        messagebox.showinfo("Result", "Password Strength: Weak")
    elif length < 10:
        messagebox.showinfo("Result", "Password Strength: Medium")
    else:
        messagebox.showinfo("Result", "Password Strength: Strong")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x200")

label = tk.Label(root, text="Enter Password:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=30, show="*")
entry.pack(pady=5)

btn = tk.Button(root, text="Check Strength", command=check_strength, font=("Arial", 12))
btn.pack(pady=20)

root.mainloop()