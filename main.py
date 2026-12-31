import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from pathlib import Path
from datetime import datetime

# ------------------------------------------------------------
# FARM ANIMAL FEED CALCULATOR
# Standalone application: no external Python modules required.
# ------------------------------------------------------------

APP_DIR = Path(__file__).resolve().parent
import sys

DB_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else APP_DIR
DB_PATH = DB_DIR / "feed_calculator_history.db"

# Theme
GREEN = "#244B3B"
DARK_GREEN = "#183629"
SAGE = "#8FA997"
CREAM = "#F5F3EB"
WHITE = "#FFFFFF"
DARK = "#26352C"
GREY = "#7A857D"
BORDER = "#E4E8E1"
LIGHT_SAGE = "#EDF2EC"
GOLD = "#A58B58"

root = tk.Tk()
root.iconbitmap(str(APP_DIR / "assets" / "farm_icon.ico"))
root.title("Farm Animal Feed Calculator")
root.geometry("1180x780")
root.minsize(900, 650)
root.configure(bg=CREAM)

# --------------------------- DATABASE ---------------------------

def connect_db():
    return sqlite3.connect(DB_PATH)

def setup_database():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                animal_type TEXT NOT NULL,
                animal_count INTEGER NOT NULL,
                feed_per_animal REAL NOT NULL,
                total_daily_feed REAL NOT NULL,
                price_per_kg REAL NOT NULL,
                daily_cost REAL NOT NULL,
                weekly_feed REAL NOT NULL,
                weekly_cost REAL NOT NULL,
                monthly_feed REAL NOT NULL,
                monthly_cost REAL NOT NULL
            )
        """)

def save_history(animal_type, animal_count, feed_per_animal,
                 total_daily_feed, price_per_kg, daily_cost,
                 weekly_feed, weekly_cost, monthly_feed, monthly_cost):
    with connect_db() as conn:
        conn.execute("""
            INSERT INTO calculations (
                created_at, animal_type, animal_count, feed_per_animal,
                total_daily_feed, price_per_kg, daily_cost,
                weekly_feed, weekly_cost, monthly_feed, monthly_cost
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            animal_type, animal_count, feed_per_animal,
            total_daily_feed, price_per_kg, daily_cost,
            weekly_feed, weekly_cost, monthly_feed, monthly_cost
        ))

def read_history():
    with connect_db() as conn:
        return conn.execute("""
            SELECT created_at, animal_type, animal_count,
                   total_daily_feed, daily_cost
            FROM calculations
            ORDER BY id DESC
        """).fetchall()

setup_database()

# --------------------------- STYLES ---------------------------

style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass

style.configure(
    "TCombobox",
    padding=9,
    font=("Segoe UI", 10),
    fieldbackground=WHITE,
    background=WHITE,
    foreground=DARK
)
style.map(
    "TCombobox",
    fieldbackground=[("readonly", WHITE)],
    foreground=[("readonly", DARK)]
)
style.configure(
    "Treeview",
    font=("Segoe UI", 9),
    rowheight=32,
    background=WHITE,
    fieldbackground=WHITE,
    foreground=DARK
)
style.configure(
    "Treeview.Heading",
    font=("Segoe UI", 9, "bold"),
    background=LIGHT_SAGE,
    foreground=GREEN,
    padding=8
)

# --------------------------- HELPERS ---------------------------

def make_label(parent, text, size=10, bold=False, color=DARK, bg=WHITE):
    return tk.Label(
        parent, text=text,
        font=("Segoe UI", size, "bold" if bold else "normal"),
        bg=bg, fg=color
    )

def make_entry(parent):
    return tk.Entry(
        parent,
        font=("Segoe UI", 11),
        bg="#FCFDFB",
        fg=DARK,
        relief="flat",
        highlightthickness=1,
        highlightbackground=BORDER,
        highlightcolor=SAGE,
        insertbackground=DARK
    )

def make_button(parent, text, command, color=GREEN):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=DARK_GREEN,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=20,
        pady=11
    )

def make_card(parent):
    return tk.Frame(
        parent,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

# --------------------------- MAIN LAYOUT ---------------------------

sidebar = tk.Frame(root, bg=DARK_GREEN, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

brand = tk.Frame(sidebar, bg=DARK_GREEN)
brand.pack(fill="x", padx=22, pady=(30, 32))
make_label(brand, "FARM", 25, True, WHITE, DARK_GREEN).pack(anchor="w")
make_label(brand, "FEED MANAGEMENT", 9, True, SAGE, DARK_GREEN).pack(anchor="w")

tk.Frame(sidebar, bg="#355444", height=1).pack(
    fill="x", padx=20, pady=(0, 22)
)
make_label(sidebar, "MENU", 9, True, "#A9BBAE", DARK_GREEN).pack(
    anchor="w", padx=24, pady=(0, 12)
)

main_area = tk.Frame(root, bg=CREAM)
main_area.pack(side="left", fill="both", expand=True)

canvas = tk.Canvas(main_area, bg=CREAM, highlightthickness=0)
scrollbar = ttk.Scrollbar(main_area, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

page = tk.Frame(canvas, bg=CREAM)
page_window = canvas.create_window((0, 0), window=page, anchor="nw")

def update_scroll_region(_event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))

def update_page_width(event):
    canvas.itemconfigure(page_window, width=event.width)

page.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", update_page_width)

def on_mousewheel(event):
    canvas.yview_scroll(int(-event.delta / 120), "units")

canvas.bind_all("<MouseWheel>", on_mousewheel)

# --------------------------- HEADER ---------------------------

header = tk.Frame(page, bg=CREAM)
header.pack(fill="x", padx=32, pady=(27, 18))
make_label(header, "Farm Management", 23, True, DARK, CREAM).pack(anchor="w")
make_label(
    header,
    "Manage animal feeding requirements and daily expenses.",
    10, False, GREY, CREAM
).pack(anchor="w", pady=(5, 0))

content = tk.Frame(page, bg=CREAM)
content.pack(fill="x", padx=32, pady=(0, 20))

welcome = tk.Frame(content, bg=GREEN)
welcome.pack(fill="x", pady=(0, 20))
welcome_inner = tk.Frame(welcome, bg=GREEN)
welcome_inner.pack(fill="x", padx=24, pady=20)
make_label(
    welcome_inner, "WELCOME TO YOUR FARM", 9, True, "#C5D6CA", GREEN
).pack(anchor="w")
make_label(
    welcome_inner, "Smart Feed. Better Management.", 19, True, WHITE, GREEN
).pack(anchor="w", pady=(6, 4))
make_label(
    welcome_inner,
    "Calculate feed quantities and estimate animal feeding costs.",
    10, False, "#DCE7DF", GREEN
).pack(anchor="w")

# --------------------------- SUMMARY CARDS ---------------------------

stats = tk.Frame(content, bg=CREAM)
stats.pack(fill="x", pady=(0, 20))
for col in range(3):
    stats.grid_columnconfigure(col, weight=1)

def summary_card(parent, title, value, color=GREEN):
    card = make_card(parent)
    make_label(card, title, 9, True, GREY, WHITE).pack(
        anchor="w", padx=15, pady=(13, 3)
    )
    val = make_label(card, value, 16, True, color, WHITE)
    val.pack(anchor="w", padx=15, pady=(0, 13))
    return card, val

animals_card, animals_value = summary_card(stats, "NUMBER OF ANIMALS", "0")
type_card, type_value = summary_card(stats, "SELECTED ANIMAL", "Cow")
cost_card, estimated_cost_value = summary_card(
    stats, "ESTIMATED MONTHLY COST", "Rs. 0", GOLD
)
animals_card.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
type_card.grid(row=0, column=1, sticky="nsew", padx=7)
cost_card.grid(row=0, column=2, sticky="nsew", padx=(7, 0))

make_label(content, "FEED CALCULATOR", 10, True, GREEN, CREAM).pack(
    anchor="w", pady=(0, 10)
)

cards = tk.Frame(content, bg=CREAM)
cards.pack(fill="x")
cards.grid_columnconfigure(0, weight=1, uniform="col")
cards.grid_columnconfigure(1, weight=1, uniform="col")

# --------------------------- INPUT CARD ---------------------------

input_card = make_card(cards)
input_card.grid(row=0, column=0, sticky="nsew", padx=(0, 9), pady=4)

make_label(input_card, "Animal Details", 15, True).pack(
    anchor="w", padx=20, pady=(20, 4)
)
make_label(
    input_card, "Enter animal and feed information.", 9, False, GREY
).pack(anchor="w", padx=20, pady=(0, 18))

def field_label(parent, text):
    make_label(parent, text, 10, True).pack(anchor="w", padx=20)

field_label(input_card, "Select Animal")
animal_var = tk.StringVar(value="Cow")
animal_combo = ttk.Combobox(
    input_card,
    textvariable=animal_var,
    values=["Cow", "Buffalo", "Goat", "Sheep", "Chicken"],
    state="readonly",
    font=("Segoe UI", 10)
)
animal_combo.pack(fill="x", padx=20, pady=(6, 15), ipady=3)

field_label(input_card, "Number of Animals")
animal_entry = make_entry(input_card)
animal_entry.pack(fill="x", padx=20, pady=(6, 15), ipady=8)

field_label(input_card, "Daily Feed per Animal (kg)")
feed_entry = make_entry(input_card)
feed_entry.pack(fill="x", padx=20, pady=(6, 15), ipady=8)

field_label(input_card, "Feed Price per kg (Rs.)")
price_entry = make_entry(input_card)
price_entry.pack(fill="x", padx=20, pady=(6, 22), ipady=8)

# --------------------------- RESULT CARD ---------------------------

result_card = make_card(cards)
result_card.grid(row=0, column=1, sticky="nsew", padx=(9, 0), pady=4)

make_label(result_card, "Feed & Cost Summary", 15, True).pack(
    anchor="w", padx=20, pady=(20, 4)
)
make_label(
    result_card, "Estimated feeding requirements.", 9, False, GREY
).pack(anchor="w", padx=20, pady=(0, 12))

def result_box(parent, title, default):
    box = tk.Frame(
        parent, bg=LIGHT_SAGE,
        highlightbackground=BORDER, highlightthickness=1
    )
    box.pack(fill="x", padx=18, pady=7)
    make_label(box, title, 9, True, GREEN, LIGHT_SAGE).pack(
        anchor="w", padx=13, pady=(10, 4)
    )
    value = make_label(box, default, 10, True, DARK, LIGHT_SAGE)
    value.pack(anchor="w", padx=13, pady=(0, 10))
    return value

daily_result = result_box(
    result_card, "01  |  DAILY SUMMARY", "Feed: 0 kg\nCost: Rs. 0"
)
weekly_result = result_box(
    result_card, "02  |  WEEKLY SUMMARY", "Feed: 0 kg\nCost: Rs. 0"
)
monthly_result = result_box(
    result_card, "03  |  MONTHLY SUMMARY", "Feed: 0 kg\nCost: Rs. 0"
)

# --------------------------- CALCULATIONS ---------------------------

def get_inputs():
    animal_type = animal_var.get().strip()
    if not animal_type:
        raise ValueError("Please select an animal.")

    try:
        animal_count = int(animal_entry.get().strip())
    except ValueError:
        raise ValueError("Number of animals must be a whole number.")

    try:
        feed_per_animal = float(feed_entry.get().strip())
    except ValueError:
        raise ValueError("Enter a valid daily feed amount.")

    try:
        price_per_kg = float(price_entry.get().strip())
    except ValueError:
        raise ValueError("Enter a valid feed price.")

    if animal_count <= 0:
        raise ValueError("Number of animals must be greater than zero.")
    if feed_per_animal <= 0:
        raise ValueError("Daily feed per animal must be greater than zero.")
    if price_per_kg < 0:
        raise ValueError("Feed price cannot be negative.")

    return animal_type, animal_count, feed_per_animal, price_per_kg

def calculate():
    try:
        animal_type, count, feed_each, price = get_inputs()

        daily_feed = count * feed_each
        weekly_feed = daily_feed * 7
        monthly_feed = daily_feed * 30

        daily_cost = daily_feed * price
        weekly_cost = weekly_feed * price
        monthly_cost = monthly_feed * price

        daily_result.config(
            text=f"Total feed: {daily_feed:,.2f} kg\n"
                 f"Estimated cost: Rs. {daily_cost:,.2f}"
        )
        weekly_result.config(
            text=f"Total feed: {weekly_feed:,.2f} kg\n"
                 f"Estimated cost: Rs. {weekly_cost:,.2f}"
        )
        monthly_result.config(
            text=f"Total feed: {monthly_feed:,.2f} kg\n"
                 f"Estimated cost: Rs. {monthly_cost:,.2f}"
        )

        animals_value.config(text=str(count))
        type_value.config(text=animal_type)
        estimated_cost_value.config(text=f"Rs. {monthly_cost:,.2f}")

        save_history(
            animal_type, count, feed_each, daily_feed, price,
            daily_cost, weekly_feed, weekly_cost, monthly_feed, monthly_cost
        )

        messagebox.showinfo(
            "Calculation Complete",
            "Feed and cost calculated successfully.\n"
            "The record has been saved to history.",
            parent=root
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error), parent=root)
    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            f"Could not save the calculation:\n{error}",
            parent=root
        )

def update_preview(_event=None):
    type_value.config(text=animal_var.get())
    try:
        count = int(animal_entry.get().strip())
        animals_value.config(text=str(count) if count > 0 else "0")
    except ValueError:
        count = 0
        animals_value.config(text="0")

    try:
        feed_each = float(feed_entry.get().strip())
        price = float(price_entry.get().strip())
        if count > 0 and feed_each > 0 and price >= 0:
            estimated_cost_value.config(
                text=f"Rs. {count * feed_each * 30 * price:,.2f}"
            )
        else:
            estimated_cost_value.config(text="Rs. 0")
    except ValueError:
        estimated_cost_value.config(text="Rs. 0")

def reset():
    animal_var.set("Cow")
    animal_entry.delete(0, tk.END)
    feed_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

    daily_result.config(text="Feed: 0 kg\nCost: Rs. 0")
    weekly_result.config(text="Feed: 0 kg\nCost: Rs. 0")
    monthly_result.config(text="Feed: 0 kg\nCost: Rs. 0")

    animals_value.config(text="0")
    type_value.config(text="Cow")
    estimated_cost_value.config(text="Rs. 0")
    animal_combo.focus_set()

for entry in (animal_entry, feed_entry, price_entry):
    entry.bind("<KeyRelease>", update_preview)
animal_combo.bind("<<ComboboxSelected>>", update_preview)

# --------------------------- HISTORY WINDOW ---------------------------

def show_history():
    try:
        records = read_history()
    except sqlite3.Error as error:
        messagebox.showerror("Database Error", str(error), parent=root)
        return

    win = tk.Toplevel(root)
    win.title("Calculation History")
    win.geometry("980x520")
    win.minsize(760, 400)
    win.configure(bg=CREAM)

    make_label(win, "Calculation History", 21, True, DARK, CREAM).pack(
        anchor="w", padx=25, pady=(22, 4)
    )
    make_label(
        win, "Previously saved animal feeding calculations.",
        10, False, GREY, CREAM
    ).pack(anchor="w", padx=25, pady=(0, 15))

    table_frame = tk.Frame(
        win, bg=WHITE,
        highlightbackground=BORDER, highlightthickness=1
    )
    table_frame.pack(fill="both", expand=True, padx=25, pady=(0, 22))

    columns = ("date", "animal", "count", "feed", "cost")
    table = ttk.Treeview(table_frame, columns=columns, show="headings")

    headings = {
        "date": "Date & Time",
        "animal": "Animal",
        "count": "Number of Animals",
        "feed": "Daily Feed (kg)",
        "cost": "Daily Cost (Rs.)"
    }
    widths = {
        "date": 180, "animal": 120, "count": 160,
        "feed": 160, "cost": 170
    }

    for col in columns:
        table.heading(col, text=headings[col])
        table.column(col, width=widths[col], anchor="center")

    yscroll = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=yscroll.set)
    table.pack(side="left", fill="both", expand=True, padx=5, pady=5)
    yscroll.pack(side="right", fill="y", pady=5)

    for row in records:
        table.insert(
            "", "end",
            values=(
                row[0], row[1], row[2],
                f"{row[3]:,.2f}", f"{row[4]:,.2f}"
            )
        )

    if not records:
        make_label(
            table_frame, "No calculation history available yet.",
            11, False, GREY, WHITE
        ).pack(pady=20)

# --------------------------- BUTTONS ---------------------------

buttons = tk.Frame(content, bg=CREAM)
buttons.pack(fill="x", pady=(16, 15))

make_button(buttons, "Calculate", calculate, GREEN).pack(side="left", padx=(0, 8))
make_button(buttons, "Reset", reset, GREY).pack(side="left", padx=8)
make_button(buttons, "View History", show_history, GOLD).pack(side="left", padx=8)

def nav_button(text, command, active=False):
    bg = "#355C47" if active else DARK_GREEN
    tk.Button(
        sidebar, text=text, command=command,
        font=("Segoe UI", 10, "bold"),
        bg=bg, fg=WHITE, activebackground="#355C47",
        activeforeground=WHITE, relief="flat", bd=0,
        anchor="w", padx=18, pady=13, cursor="hand2"
    ).pack(fill="x", padx=12, pady=4)

nav_button("▰   Dashboard", lambda: canvas.yview_moveto(0), True)
nav_button("▤   Calculation History", show_history)

footer_side = tk.Frame(sidebar, bg=DARK_GREEN)
footer_side.pack(side="bottom", fill="x", padx=22, pady=23)
tk.Frame(footer_side, bg="#355444", height=1).pack(fill="x", pady=(0, 13))
make_label(
    footer_side, "FARM FEED CALCULATOR", 8, True, "#A9BBAE", DARK_GREEN
).pack(anchor="w")
make_label(
    footer_side, "Powered by Python", 9, False, WHITE, DARK_GREEN
).pack(anchor="w", pady=(5, 0))

make_label(
    page,
    "Farm Feed Management System  |  Smart Feeding, Better Planning",
    9, False, GREY, CREAM
).pack(pady=(0, 18))

# Start the application
root.mainloop()

