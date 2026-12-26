
import tkinter as tk
from tkinter import messagebox
import secrets
import string

# PASSWORD GENERATOR

def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4 or length > 128:
            messagebox.showerror(
                "Invalid Length",
                "Enter a password length between 4 and 128."
            )
            return

        characters = ""
        password_parts = []

        if upper_var.get():
            characters += string.ascii_uppercase
            password_parts.append(secrets.choice(string.ascii_uppercase))

        if lower_var.get():
            characters += string.ascii_lowercase
            password_parts.append(secrets.choice(string.ascii_lowercase))

        if number_var.get():
            characters += string.digits
            password_parts.append(secrets.choice(string.digits))

        if symbol_var.get():
            characters += "!@#$%^&*()-_=+[]{}?"
            password_parts.append(secrets.choice("!@#$%^&*()-_=+[]{}?"))

        custom = custom_entry.get()

        if not characters and not custom:
            messagebox.showerror(
                "Selection Required",
                "Select at least one character type or enter a custom word."
            )
            return

        if len(custom) > length:
            messagebox.showerror(
                "Custom Word Too Long",
                "The custom word cannot exceed the password length."
            )
            return

        password_parts.extend(list(custom))

        remaining = length - len(password_parts)

        if remaining > 0:
            if not characters:
                messagebox.showerror(
                    "Character Selection",
                    "Select character types to fill the remaining length."
                )
                return

            for _ in range(remaining):
                password_parts.append(secrets.choice(characters))

        secrets.SystemRandom().shuffle(password_parts)

        password = "".join(password_parts)

        result_entry.config(state="normal")
        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)
        result_entry.config(state="readonly")

        check_strength(password)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid password length."
        )


# PASSWORD STRENGTH CHECKER

def check_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    if score <= 2:
        strength = "Weak"
        color = "#ff5555"
        progress = 25

    elif score <= 3:
        strength = "Medium"
        color = "#ffb347"
        progress = 50

    elif score <= 4:
        strength = "Strong"
        color = "#64b5f6"
        progress = 75

    else:
        strength = "Very Strong"
        color = "#4ade80"
        progress = 100

    strength_label.config(
        text=f"Password Strength: {strength}",
        fg=color
    )

    strength_canvas.delete("all")

    strength_canvas.create_rectangle(
        0, 0, 300, 12,
        fill="#303647",
        outline=""
    )

    strength_canvas.create_rectangle(
        0, 0, progress * 3, 12,
        fill=color,
        outline=""
    )

    if suggestions:
        suggestion_label.config(
            text="Suggestions:\n" + "\n".join(
                "• " + item for item in suggestions
            )
        )
    else:
        suggestion_label.config(
            text="Great! Your password meets all basic checks."
        )


def check_custom_password():
    password = check_entry.get()

    if not password:
        messagebox.showwarning(
            "Empty Password",
            "Please enter a password to check."
        )
        return

    check_strength(password)


# COPY PASSWORD

def copy_password():
    password = result_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo(
            "Copied",
            "Password copied successfully!"
        )


# CLEAR ALL

def clear_all():
    length_entry.delete(0, tk.END)
    length_entry.insert(0, "12")

    custom_entry.delete(0, tk.END)
    check_entry.delete(0, tk.END)

    result_entry.config(state="normal")
    result_entry.delete(0, tk.END)
    result_entry.config(state="readonly")

    upper_var.set(True)
    lower_var.set(True)
    number_var.set(True)
    symbol_var.set(True)

    strength_label.config(
        text="Password Strength: Not Checked",
        fg="#ffffff"
    )

    strength_canvas.delete("all")
    suggestion_label.config(text="")


# MAIN WINDOW

root = tk.Tk()
root.title("SecurePass - Password Generator")
root.geometry("750x820")
root.configure(bg="#171b2c")
root.resizable(False, False)


# COLORS
BG = "#171b2c"
CARD = "#222940"
PURPLE = "#8b5cf6"
WHITE = "#ffffff"
MUTED = "#aab2c8"


# MAIN TITLE

tk.Label(
    root,
    text="SECUREPASS",
    font=("Arial", 27, "bold"),
    bg=BG,
    fg=PURPLE
).pack(pady=(20, 5))

tk.Label(
    root,
    text="Password Generator & Strength Checker",
    font=("Arial", 12),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 20))


# GENERATOR SECTION

generator_frame = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=20
)
generator_frame.pack(fill="x", padx=35, pady=8)

tk.Label(
    generator_frame,
    text="01  PASSWORD GENERATOR",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 15))


# LENGTH

tk.Label(
    generator_frame,
    text="Password Length (4-128)",
    font=("Arial", 11),
    bg=CARD,
    fg=MUTED
).pack(anchor="w")

length_entry = tk.Entry(
    generator_frame,
    font=("Arial", 12),
    bg="#303950",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
length_entry.pack(fill="x", pady=8, ipady=7)
length_entry.insert(0, "12")


# CHARACTER OPTIONS

tk.Label(
    generator_frame,
    text="Customize Your Password",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(8, 5))

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

options_frame = tk.Frame(generator_frame, bg=CARD)
options_frame.pack(anchor="w", pady=5)

options = [
    ("Uppercase (A-Z)", upper_var),
    ("Lowercase (a-z)", lower_var),
    ("Numbers (0-9)", number_var),
    ("Symbols (!@#)", symbol_var)
]

for i, (text, variable) in enumerate(options):
    tk.Checkbutton(
        options_frame,
        text=text,
        variable=variable,
        bg=CARD,
        fg=WHITE,
        selectcolor="#303950",
        activebackground=CARD,
        activeforeground=WHITE,
        font=("Arial", 10)
    ).grid(row=i // 2, column=i % 2, sticky="w", padx=8, pady=5)


# CUSTOM WORD

tk.Label(
    generator_frame,
    text="Custom Word (Optional)",
    font=("Arial", 11),
    bg=CARD,
    fg=MUTED
).pack(anchor="w", pady=(12, 3))

custom_entry = tk.Entry(
    generator_frame,
    font=("Arial", 11),
    bg="#303950",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
custom_entry.pack(fill="x", ipady=7)

tk.Label(
    generator_frame,
    text="Your custom word will be included in the password.",
    font=("Arial", 9),
    bg=CARD,
    fg=MUTED
).pack(anchor="w", pady=4)


# GENERATE BUTTON

tk.Button(
    generator_frame,
    text="GENERATE PASSWORD",
    command=generate_password,
    font=("Arial", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7042d8",
    relief="flat",
    cursor="hand2"
).pack(fill="x", pady=15, ipady=8)


# GENERATED PASSWORD

tk.Label(
    generator_frame,
    text="Generated Password",
    font=("Arial", 11),
    bg=CARD,
    fg=MUTED
).pack(anchor="w")

result_entry = tk.Entry(
    generator_frame,
    font=("Arial", 13, "bold"),
    bg="#303950",
    fg="#4ade80",
    insertbackground=WHITE,
    relief="flat",
    justify="center"
)
result_entry.pack(fill="x", pady=8, ipady=8)
result_entry.config(state="readonly")


tk.Button(
    generator_frame,
    text="COPY PASSWORD",
    command=copy_password,
    font=("Arial", 10, "bold"),
    bg="#34415b",
    fg=WHITE,
    relief="flat",
    cursor="hand2"
).pack(fill="x", ipady=6)


# STRENGTH SECTION

strength_frame = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=18
)
strength_frame.pack(fill="x", padx=35, pady=10)

tk.Label(
    strength_frame,
    text="02  PASSWORD STRENGTH",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 12))

strength_label = tk.Label(
    strength_frame,
    text="Password Strength: Not Checked",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=WHITE
)
strength_label.pack(anchor="w")

strength_canvas = tk.Canvas(
    strength_frame,
    width=300,
    height=12,
    bg=CARD,
    highlightthickness=0
)
strength_canvas.pack(anchor="w", pady=10)

suggestion_label = tk.Label(
    strength_frame,
    text="",
    font=("Arial", 10),
    bg=CARD,
    fg=MUTED,
    justify="left"
)
suggestion_label.pack(anchor="w", pady=5)


# MANUAL PASSWORD CHECKER

check_frame = tk.Frame(
    root,
    bg=CARD,
    padx=25,
    pady=18
)
check_frame.pack(fill="x", padx=35, pady=8)

tk.Label(
    check_frame,
    text="03  CHECK YOUR OWN PASSWORD",
    font=("Arial", 14, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 12))

check_entry = tk.Entry(
    check_frame,
    font=("Arial", 12),
    bg="#303950",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    show="*"
)
check_entry.pack(fill="x", pady=5, ipady=8)

tk.Button(
    check_frame,
    text="CHECK STRENGTH",
    command=check_custom_password,
    font=("Arial", 10, "bold"),
    bg="#34415b",
    fg=WHITE,
    relief="flat",
    cursor="hand2"
).pack(fill="x", pady=8, ipady=6)


# CLEAR BUTTON

tk.Button(
    root,
    text="CLEAR ALL",
    command=clear_all,
    font=("Arial", 10, "bold"),
    bg="#303950",
    fg=WHITE,
    relief="flat",
    cursor="hand2"
).pack(fill="x", padx=35, pady=8, ipady=7)


# FOOTER

tk.Label(
    root,
    text="SECUREPASS  |  Python Tkinter Project",
    font=("Arial", 9),
    bg=BG,
    fg=MUTED
).pack(pady=12)


root.mainloop()
