import tkinter as tk
from tkinter import simpledialog, messagebox
import re

def check_strength(password):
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
        return "Weak ❌"
    elif score <= 4:
        return "Medium ⚠️"
    else:
        return "Strong ✅"

def suggestions(password):
    tips = []

    if len(password) < 8:
        tips.append("Use at least 8 characters")
    if not re.search(r"[A-Z]", password):
        tips.append("Add uppercase letters")
    if not re.search(r"[a-z]", password):
        tips.append("Add lowercase letters")
    if not re.search(r"[0-9]", password):
        tips.append("Include numbers")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        tips.append("Add special characters")

    return tips


# Hide main window
root = tk.Tk()
root.withdraw()

# Input popup
password = simpledialog.askstring("Password Input", "Enter your password:")

if password:
    strength = check_strength(password)
    tips = suggestions(password)

    message = f"Strength: {strength}\n\n"

    if tips:
        message += "Suggestions:\n"
        for tip in tips:
            message += "- " + tip + "\n"
    else:
        message += "Great password! 🔥"

    # Output popup
    messagebox.showinfo("Result", message)
else:
    messagebox.showwarning("Error", "No password entered!")