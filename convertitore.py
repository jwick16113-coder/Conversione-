# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk

# =====================================
# NEXUS - NUMBER CONVERTER
# =====================================

BG = "#080808"
PANEL = "#111111"
FIELD = "#171717"
WHITE = "#FFFFFF"
GRAY = "#888888"
BORDER = "#292929"
ACCENT = "#FFFFFF"
GREEN = "#A3E6B0"

FONT = "Segoe UI"

root = tk.Tk()
root.title("NEXUS | Number Converter")
root.geometry("650x760")
root.minsize(450, 650)
root.configure(bg=BG)

# =====================================
# BASES
# =====================================

bases = {
    "Binary (2)": 2,
    "Octal (8)": 8,
    "Decimal (10)": 10
}

# =====================================
# GENERAL STYLES
# =====================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Dark.TCombobox",
    fieldbackground=FIELD,
    background=FIELD,
    foreground=WHITE,
    arrowcolor=WHITE,
    bordercolor=BORDER,
    lightcolor=BORDER,
    darkcolor=BORDER,
    padding=12,
    font=(FONT, 11)
)

style.map(
    "Dark.TCombobox",
    fieldbackground=[("readonly", FIELD)],
    foreground=[("readonly", WHITE)],
    selectbackground=[("readonly", FIELD)],
    selectforeground=[("readonly", WHITE)]
)

# =====================================
# MAIN WINDOW
# =====================================

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=45, pady=30)

# =====================================
# HEADER
# =====================================

header = tk.Frame(main, bg=BG)
header.pack(fill="x", pady=(0, 35))

brand = tk.Frame(header, bg=BG)
brand.pack(anchor="w")

logo = tk.Label(
    brand,
    text="N",
    font=(FONT, 15, "bold"),
    fg=BG,
    bg=WHITE,
    width=3,
    height=1
)
logo.pack(side="left", padx=(0, 12))

tk.Label(
    brand,
    text="NEXUS",
    font=(FONT, 15, "bold"),
    fg=WHITE,
    bg=BG
).pack(side="left")

tk.Label(
    header,
    text="NUMBER SYSTEM CONVERTER",
    font=(FONT, 9, "bold"),
    fg=GRAY,
    bg=BG
).pack(anchor="w", pady=(12, 0))

# =====================================
# TITLE
# =====================================

tk.Label(
    main,
    text="Number Converter.",
    font=(FONT, 29, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w")

tk.Label(
    main,
    text="Convert numbers between different numeral systems.",
    font=(FONT, 10),
    fg=GRAY,
    bg=BG
).pack(anchor="w", pady=(7, 28))

# =====================================
# INPUT CARD
# =====================================

card = tk.Frame(
    main,
    bg=PANEL,
    highlightthickness=1,
    highlightbackground=BORDER,
    padx=22,
    pady=22
)
card.pack(fill="x")

tk.Label(
    card,
    text="INPUT NUMBER",
    font=(FONT, 9, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(anchor="w")

entry = tk.Entry(
    card,
    font=(FONT, 19),
    bg=FIELD,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    bd=0
)

entry.pack(fill="x", pady=(12, 22), ipady=12)

entry.configure(
    highlightthickness=1,
    highlightbackground=BORDER,
    highlightcolor=WHITE
)

# =====================================
# BASE SELECTORS
# =====================================

selectors = tk.Frame(card, bg=PANEL)
selectors.pack(fill="x")

left = tk.Frame(selectors, bg=PANEL)
left.pack(side="left", expand=True, fill="x", padx=(0, 8))

right = tk.Frame(selectors, bg=PANEL)
right.pack(side="left", expand=True, fill="x", padx=(8, 0))

tk.Label(
    left,
    text="FROM",
    font=(FONT, 9, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(anchor="w", pady=(0, 8))

from_box = ttk.Combobox(
    left,
    values=list(bases.keys()),
    state="readonly",
    style="Dark.TCombobox"
)
from_box.current(0)
from_box.pack(fill="x")

tk.Label(
    right,
    text="TO",
    font=(FONT, 9, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(anchor="w", pady=(0, 8))

to_box = ttk.Combobox(
    right,
    values=list(bases.keys()),
    state="readonly",
    style="Dark.TCombobox"
)
to_box.current(2)
to_box.pack(fill="x")

# =====================================
# RESULT
# =====================================

result = tk.StringVar(value="Your result will appear here")

status = tk.StringVar(value="Waiting for input")

result_card = tk.Frame(
    main,
    bg=PANEL,
    highlightthickness=1,
    highlightbackground=BORDER,
    padx=22,
    pady=20
)
result_card.pack(fill="both", expand=True, pady=(22, 15))

result_header = tk.Frame(result_card, bg=PANEL)
result_header.pack(fill="x")

tk.Label(
    result_header,
    text="RESULT",
    font=(FONT, 9, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(side="left")

tk.Label(
    result_header,
    textvariable=status,
    font=(FONT, 9),
    fg=GREEN,
    bg=PANEL
).pack(side="right")

tk.Frame(
    result_card,
    bg=BORDER,
    height=1
).pack(fill="x", pady=16)

result_label = tk.Label(
    result_card,
    textvariable=result,
    font=("Consolas", 18, "bold"),
    fg=WHITE,
    bg=PANEL,
    justify="left",
    anchor="nw",
    wraplength=520
)
result_label.pack(fill="both", expand=True)

# =====================================
# CONVERSION FUNCTION
# =====================================

def convert():

    number = entry.get().strip()

    if not number:
        result.set("Please enter a number.")
        status.set("Empty input")
        return

    base_from = bases[from_box.get()]
    base_to = bases[to_box.get()]

    try:

        decimal = int(number, base_from)

        if base_to == 2:
            answer = format(abs(decimal), "b")

        elif base_to == 8:
            answer = format(abs(decimal), "o")

        else:
            answer = str(abs(decimal))

        if decimal < 0:
            answer = "-" + answer

        result.set(answer)
        status.set("Conversion successful")

    except ValueError:

        result.set("Invalid number for selected base.")
        status.set("Conversion error")

# =====================================
# COPY FUNCTION
# =====================================

def copy_result():

    answer = result.get()

    if answer in (
        "Your result will appear here",
        "Please enter a number.",
        "Invalid number for selected base."
    ):
        return

    root.clipboard_clear()
    root.clipboard_append(answer)

    status.set("Copied to clipboard")

    root.after(
        1800,
        lambda: status.set("Conversion successful")
    )

# =====================================
# CLEAR FUNCTION
# =====================================

def clear():

    entry.delete(0, tk.END)
    result.set("Your result will appear here")
    status.set("Waiting for input")
    entry.focus()

# =====================================
# BUTTONS
# =====================================

convert_button = tk.Button(
    main,
    text="CONVERT  ?",
    command=convert,
    font=(FONT, 10, "bold"),
    fg=BG,
    bg=WHITE,
    activeforeground=BG,
    activebackground="#CCCCCC",
    relief="flat",
    bd=0,
    cursor="hand2"
)

convert_button.pack(fill="x", ipady=15)

actions = tk.Frame(main, bg=BG)
actions.pack(fill="x", pady=(5, 0))

copy_button = tk.Button(
    actions,
    text="COPY RESULT",
    command=copy_result,
    font=(FONT, 9, "bold"),
    fg=WHITE,
    bg=BG,
    activebackground=FIELD,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2"
)
copy_button.pack(side="left", pady=10)

clear_button = tk.Button(
    actions,
    text="CLEAR ALL",
    command=clear,
    font=(FONT, 9, "bold"),
    fg=GRAY,
    bg=BG,
    activebackground=FIELD,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2"
)
clear_button.pack(side="right", pady=10)

# =====================================
# FOOTER
# =====================================

tk.Frame(
    main,
    bg=BORDER,
    height=1
).pack(fill="x", pady=(15, 12))

tk.Label(
    main,
    text="NEXUS  /  BINARY  /  OCTAL  /  DECIMAL",
    font=(FONT, 8, "bold"),
    fg="#555555",
    bg=BG
).pack(anchor="center")

# =====================================
# KEYBOARD SHORTCUTS
# =====================================

root.bind("<Return>", lambda event: convert())
root.bind("<Escape>", lambda event: clear())

entry.focus()

root.mainloop()
