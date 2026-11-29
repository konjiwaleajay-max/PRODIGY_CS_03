import tkinter as tk
import re

# Function to check password strength
def check_password():
    password = entry.get()
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        strength += 1

    if strength <= 2:
        result = "Weak ❌"
    elif strength <= 4:
        result = "Medium ⚠️"
    else:
        result = "Strong ✅"

    # Show result
    label_result.config(text="STRENGTH: " + result)


# Create window
app = tk.Tk()
app.title("Password Strength Checker")
app.geometry("400x250")

# Title
label_title = tk.Label(app, text="Enter Password", font=("Arial", 14))
label_title.pack(pady=10)

# Input box
entry = tk.Entry(app, width=30, show="*")
entry.pack(pady=5)

# Button
btn = tk.Button(app, text="Check Strength", command=check_password)
btn.pack(pady=10)

# Result label
label_result = tk.Label(app, text="", font=("Arial", 12))
label_result.pack(pady=10)

# Run app
app.mainloop()