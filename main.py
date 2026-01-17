import tkinter as tk
import re

def check_strength():
    password = entry.get()
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        result.set("Weak")
        result_label.config(fg="red")
    elif score == 3:
        result.set("Moderate")
        result_label.config(fg="orange")
    elif score == 4:
        result.set("Strong")
        result_label.config(fg="green")
    else:
        result.set("Very Strong")
        result_label.config(fg="blue")

# Tkinter window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x200")

# Widgets
tk.Label(root, text="Enter Password:", font=("Arial", 12)).pack(pady=10)

entry = tk.Entry(root, show="*", width=30)
entry.pack()

tk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

result = tk.StringVar()
result_label = tk.Label(root, textvariable=result, font=("Arial", 14))
result_label.pack(pady=10)

# Run app
root.mainloop()
