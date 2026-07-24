import tkinter as tk
from tkinter import ttk
import re


# Function to check password
def check_password():
    password = password_entry.get()

    score = 0
    suggestions = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("• Use at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("• Add an uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("• Add a lowercase letter")

    # Number
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("• Add a number")

    # Special Character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("• Add a special character")

    progress["value"] = score * 20

    if score <= 2:
        strength = "Weak"
        color = "#ff4d4d"

    elif score == 3:
        strength = "Medium"
        color = "#ffae42"

    elif score == 4:
        strength = "Strong"
        color = "#4da6ff"

    else:
        strength = "Very Strong"
        color = "#00cc66"

    strength_label.config(
        text=f"Password Strength : {strength}",
        fg=color
    )

    if suggestions:
        suggestion_label.config(
            text="\n".join(suggestions),
            fg="white"
        )
    else:
        suggestion_label.config(
            text="✔ Excellent! Your password is secure.",
            fg="#00cc66"
        )


# Show/Hide password
def toggle_password():
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


# Clear fields
def clear_fields():
    password_entry.delete(0, tk.END)
    strength_label.config(text="")
    suggestion_label.config(text="")
    progress["value"] = 0


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Password Complexity Checker")
root.geometry("700x700")
root.configure(bg="#1E1E2E")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🔐 Password Complexity Checker",
    font=("Segoe UI", 22, "bold"),
    bg="#1E1E2E",
    fg="white"
)
title.pack(pady=10)

label = tk.Label(
    root,
    text="Enter Password",
    font=("Segoe UI", 13),
    bg="#1E1E2E",
    fg="white"
)
label.pack()

password_entry = tk.Entry(
    root,
    width=30,
    font=("Segoe UI", 15),
    show="*",
    relief="flat"
)
password_entry.pack(pady=10)

show_var = tk.BooleanVar()

show_checkbox = tk.Checkbutton(
    root,
    text="Show Password",
    variable=show_var,
    command=toggle_password,
    bg="#1E1E2E",
    fg="white",
    activebackground="#1E1E2E",
    activeforeground="white",
    selectcolor="#1E1E2E"
)
show_checkbox.pack()

check_btn = tk.Button(
    root,
    text="Check Password",
    font=("Segoe UI", 13, "bold"),
    bg="#00B894",
    fg="white",
    padx=20,
    pady=8,
    command=check_password
)
check_btn.pack(pady=10)

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=350,
    mode="determinate",
    maximum=100
)
progress.pack(pady=10)

strength_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 18, "bold"),
    bg="#1E1E2E"
)
strength_label.pack(pady=5)

suggestion_title = tk.Label(
    root,
    text="Suggestions",
    font=("Segoe UI", 14, "bold"),
    bg="#1E1E2E",
    fg="white"
)
suggestion_title.pack()

suggestion_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 12),
    bg="#1E1E2E",
    fg="white",
    justify="left",
    wraplength=500
)
suggestion_label.pack(pady=5)
clear_btn = tk.Button(
    root,
    text="Clear",
    font=("Segoe UI", 12, "bold"),
    bg="#E74C3C",
    fg="white",
    padx=15,
    command=clear_fields
)
clear_btn.pack(pady=15)

footer = tk.Label(
    root,
    text="Developed by Anjana Dileep",
    font=("Segoe UI", 10),
    bg="#1E1E2E",
    fg="gray"
)
footer.pack(side="bottom", pady=10)

root.mainloop()
