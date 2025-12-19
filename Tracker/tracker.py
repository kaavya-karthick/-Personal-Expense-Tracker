import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import calendar
from tkinter import filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import database
# ---------------- THEME ----------------
BG = "#FDECEC"
CARD = "#FFFFFF"
BTN = "#6FBFBF"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_SUB = ("Segoe UI", 12, "bold")
FONT_TEXT = ("Segoe UI", 11)

current_user_id = None
current_username = None



# ---------------- ROOT ----------------
root = tk.Tk()
root.title("Digital Diary Tracker ❤")
root.geometry("1000x600")
root.configure(bg=BG)
root.resizable(False, False)


def clear_window():
    for w in root.winfo_children():
        w.destroy()

# ---------------- LOGIN ----------------
def login_page():
    clear_window()

    frame = tk.Frame(root, bg=BG)
    frame.pack(expand=True)

    card = tk.Frame(frame, bg=CARD, width=360, height=380)
    card.pack()
    card.pack_propagate(False)

    tk.Label(card, text="Welcome Back ❤", font=FONT_TITLE, bg=CARD).pack(pady=20)

    tk.Label(card, text="Username", bg=CARD).pack()
    u = tk.Entry(card)
    u.pack(pady=5)

    tk.Label(card, text="Password", bg=CARD).pack()
    p = tk.Entry(card, show="*")
    p.pack(pady=5)

    def login():
        global current_user_id, current_username
        uid = database.login_user(u.get(), p.get())
        if uid:
            current_user_id = uid
            current_username = u.get()
            home_page()
        else:
            messagebox.showerror("Error", "Invalid login")

    tk.Button(card, text="Login", bg=BTN, fg="white",
              font=FONT_SUB, command=login).pack(pady=15)

    tk.Button(card, text="Create Account", bg=CARD,
              command=signin_page).pack()

# ---------------- SIGNIN ----------------
def signin_page():
    clear_window()

    frame = tk.Frame(root, bg=BG)
    frame.pack(expand=True)

    card = tk.Frame(frame, bg=CARD, width=360, height=380)
    card.pack()
    card.pack_propagate(False)

    tk.Label(card, text="Create Account ✨", font=FONT_TITLE, bg=CARD).pack(pady=20)

    u = tk.Entry(card)
    u.pack(pady=5)
    p = tk.Entry(card, show="*")
    p.pack(pady=5)

    def signin():
        if database.register_user(u.get(), p.get()):
            messagebox.showinfo("Success", "Account created")
            login_page()
        else:
            messagebox.showerror("Error", "Username exists")

    tk.Button(card, text="Sign In", bg=BTN, fg="white",
              command=signin).pack(pady=15)

    tk.Button(card, text="Back", command=login_page).pack()

# ---------------- HOME ----------------
def home_page():
    clear_window()

    tk.Label(root, text=f"Welcome, {current_username} 🌙",
             font=FONT_TITLE, bg=BG).pack(pady=20)

    grid = tk.Frame(root, bg=BG)
    grid.pack()

    buttons = [
        ("Daily Entry", daily_page),
        ("Weekly Planner", weekly_page),
        ("Monthly Planner", monthly_page),
        ("Expense", expense_page),
        ("Weekly Summary", weekly_summary_page),
        ("Monthly summary", monthly_summary_page),
    ]

    for i, (t, c) in enumerate(buttons):
        tk.Button(grid, text=t, width=20, height=3,
                  bg=CARD, font=FONT_SUB, command=c)\
            .grid(row=i//2, column=i % 2, padx=20, pady=15)

# ---------------- DAILY ----------------
def daily_page():
    clear_window()

    tk.Label(root, text="Daily Entry 📝",
             font=FONT_TITLE, bg=BG).pack(pady=10)

    form = tk.Frame(root, bg=CARD)
    form.pack(pady=10)

    tk.Label(form, text="Date", bg=CARD).grid(row=0, column=0)
    d = tk.Entry(form)
    d.insert(0, datetime.now().strftime("%Y-%m-%d"))
    d.grid(row=0, column=1)

    tk.Label(form, text="Type", bg=CARD).grid(row=1, column=0)
    t = ttk.Combobox(form, values=["Income", "Expense"], state="readonly")
    t.set("Expense")
    t.grid(row=1, column=1)

    tk.Label(form, text="Category", bg=CARD).grid(row=2, column=0)
    c = tk.Entry(form)
    c.grid(row=2, column=1)

    tk.Label(form, text="Amount", bg=CARD).grid(row=3, column=0)
    a = tk.Entry(form)
    a.grid(row=3, column=1)

    tk.Label(form, text="Note", bg=CARD).grid(row=4, column=0)
    n = tk.Text(form, height=4, width=20)
    n.grid(row=4, column=1)

    def save():
        database.add_entry(
            current_user_id,
            d.get(),
            t.get(),
            c.get(),
            float(a.get()),
            n.get("1.0", "end").strip()
        )
        messagebox.showinfo("Saved", "Entry saved")
        home_page()

    tk.Button(root, text="Save Entry", bg=BTN,
              fg="white", command=save).pack(pady=10)
    tk.Button(root, text="Back", command=home_page).pack()

# ---------------- WEEKLY (READ ONLY) ----------------
def weekly_page():
    clear_window()
    tk.Label(root, text="This Week 💙", font=FONT_TITLE, bg=BG).pack(pady=10)
    weekly_total = database.get_weekly_total(current_user_id)

    tk.Label(
        root,
        text=f"Weekly Expense Total: ₹ {weekly_total}",
        font=FONT_SUB,
        bg=BG
    ).pack(pady=5)

    week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    data = database.get_entries(current_user_id)

    

    

    frame = tk.Frame(root, bg=BG)
    frame.pack()

    for i, day in enumerate(week):
        col = tk.Frame(frame, bg=CARD, width=130, height=250)
        col.grid(row=0, column=i, padx=5)
        col.pack_propagate(False)

        tk.Label(col, text=day, bg=CARD,
                 font=FONT_SUB).pack()

        txt = tk.Text(col, height=12, width=15)
        txt.pack()

        for e in data:
            if datetime.strptime(e[0], "%Y-%m-%d").strftime("%a") == day:
                txt.insert("end", f"{e[2]} ₹{e[3]}\n")

        txt.config(state="disabled")

    tk.Button(root, text="Back", command=home_page).pack(pady=10)

# ---------------- MONTHLY ----------------
def monthly_page():
    clear_window()

    top = tk.Frame(root, bg=BG)
    top.pack(fill="x")

    tk.Button(
        top,
        text="← Back",
        command=home_page,
        bg=BG,
        bd=0,
        font=FONT_SUB
    ).pack(side="left", padx=10, pady=10)
    tk.Label(root, text="Monthly Planner 🗓",
             font=FONT_TITLE, bg=BG).pack(pady=10)
    weekly_total = database.get_weekly_total(current_user_id)

    

    tk.Label(
        root,
        text=f"Weekly Expense Total: ₹ {weekly_total}",
        font=FONT_SUB,
        bg=BG
    ).pack(pady=5)

    now = datetime.now()
    cal = calendar.monthcalendar(now.year, now.month)
    data = database.get_entries(current_user_id)

   

    frame = tk.Frame(root, bg=BG)
    frame.pack()

    for r, week in enumerate(cal):
        for c, day in enumerate(week):
            box = tk.Frame(frame, bg=CARD,
                           width=120, height=90, bd=1, relief="solid")
            box.grid(row=r, column=c, padx=3, pady=3)
            box.pack_propagate(False)

            if day != 0:
                tk.Label(box, text=str(day),
                         bg=CARD).pack(anchor="nw")

                for e in data:
                    if e[0].endswith(f"-{day:02d}"):
                        tk.Label(box, text=f"{e[2]} ₹{e[3]}",
                                 bg=CARD, font=("Segoe UI", 8))\
                            .pack(anchor="w")

   

# ---------------- EXPENSE ----------------
def expense_page():
    clear_window()

    tk.Label(
        root,
        text="Expense Tracker 💸",
        font=FONT_TITLE,
        bg=BG
    ).pack(pady=10)

    box = tk.Listbox(root, width=100, height=10)
    box.pack(pady=10)

    entries = database.get_entries(current_user_id)

    for e in entries:
        box.insert("end", f"{e[0]} | {e[1]} | {e[2]} | ₹{e[3]} | {e[4]}")

    # ---------- SELECTED ITEM ----------
    def get_selected():
        index = box.curselection()
        if not index:
            messagebox.showerror("Error", "Select one expense")
            return None
        return entries[index[0]]

    # ---------- DELETE ----------
    def delete_expense():
        data = get_selected()
        if not data:
            return

        database.delete_entry(
            current_user_id,
            data[0], data[1], data[2], data[3], data[4]
        )
        messagebox.showinfo("Deleted", "Expense deleted")
        expense_page()

    # ---------- EDIT ----------
    def edit_expense():
        data = get_selected()
        if not data:
            return

        clear_window()

        tk.Label(root, text="Edit Expense ✏", font=FONT_TITLE, bg=BG).pack(pady=10)

        form = tk.Frame(root, bg=CARD)
        form.pack(pady=10)

        d = tk.Entry(form); d.insert(0, data[0])
        t = tk.Entry(form); t.insert(0, data[1])
        c = tk.Entry(form); c.insert(0, data[2])
        a = tk.Entry(form); a.insert(0, data[3])
        n = tk.Entry(form); n.insert(0, data[4])

        for i, (label, widget) in enumerate([
            ("Date", d), ("Type", t), ("Category", c),
            ("Amount", a), ("Note", n)
        ]):
            tk.Label(form, text=label, bg=CARD).grid(row=i, column=0)
            widget.grid(row=i, column=1)

        def save_changes():
            new_data = (
                d.get(), t.get(), c.get(), float(a.get()), n.get()
            )
            database.update_entry(current_user_id, data, new_data)
            messagebox.showinfo("Updated", "Expense updated")
            expense_page()

        tk.Button(root, text="Save Changes", bg=BTN, command=save_changes).pack(pady=10)
        tk.Button(root, text="Back", command=expense_page).pack()

    # ---------- BUTTONS ----------
    tk.Button(root, text="Edit ✏", width=20, command=edit_expense).pack(pady=5)
    tk.Button(root, text="Delete 🗑", width=20, command=delete_expense).pack(pady=5)

    tk.Button(root, text="Export All CSV 📄", width=25, command=export_csv).pack(pady=5)
    tk.Button(root, text="Export Date Range CSV 📅", width=25, command=export_date_range_page).pack(pady=5)
    tk.Button(root, text="View Expense Chart 📊", width=25, command=expense_chart_page).pack(pady=5)

    tk.Button(root, text="Back", command=home_page).pack(pady=10)
    

def export_csv():
    global current_user_id

    if current_user_id is None:
        messagebox.showerror("Error", "User not logged in")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")],
        title="Save Expense as CSV"
    )

    if file_path:
        database.export_all_csv(current_user_id, file_path)
        messagebox.showinfo("Exported 💙", "CSV file saved successfully") 


def export_date_range_page():
    clear_window()

    tk.Label(
        root,
        text="Export by Date Range 📅",
        font=FONT_TITLE,
        bg=BG
    ).pack(pady=15)

    # Start date
    tk.Label(root, text="Start Date (YYYY-MM-DD)", bg=BG).pack()
    global start_date_entry
    start_date_entry = tk.Entry(root, width=20)
    start_date_entry.pack(pady=5)

    # End date
    tk.Label(root, text="End Date (YYYY-MM-DD)", bg=BG).pack()
    global end_date_entry
    end_date_entry = tk.Entry(root, width=20)
    end_date_entry.pack(pady=5)

    # Export button
    tk.Button(
        root,
        text="Export Date Range CSV 📄",
        width=25,
        bg=BTN,
        command=export_date_range_csv
    ).pack(pady=15)

   

    tk.Button(root, text="Back", command=home_page).pack(pady=10)

def export_date_range_csv():
    if current_user_id is None:
        messagebox.showerror("Error", "User not logged in")
        return

    start_date = start_date_entry.get()
    end_date = end_date_entry.get()

    if not start_date or not end_date:
        messagebox.showerror("Error", "Enter start & end date")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")],
        title="Export Date Range CSV"
    )

    if file_path:
        database.export_csv_by_date(
            current_user_id,
            start_date,
            end_date,
            file_path
        )
        messagebox.showinfo("Success 💙", "CSV exported successfully") 
        
def expense_chart_page():
    clear_window()

    tk.Label(
        root,
        text="Expense Chart 📊",
        font=FONT_TITLE,
        bg=BG
    ).pack(pady=20)

    # Get data from DB
    data = database.get_expense_summary_by_category(current_user_id)

    if not data:
        tk.Label(
            root,
            text="No expense data available",
            font=FONT_TEXT,
            bg=BG
        ).pack(pady=20)

        tk.Button(
            root,
            text="Back",
            width=15,
            command=expense_page
        ).pack(pady=20)
        return

    # Split data
    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    # Create chart
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(categories, amounts)
    ax.set_title("Expenses by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount")

    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack(pady=10)

    tk.Button(
        root,
        text="Back",
        width=15,
        command=expense_page
    ).pack(pady=20)
   
def weekly_summary_page():
    clear_window()

    # TOP BAR
    top = tk.Frame(root, bg=BG)
    top.pack(fill="x")

    tk.Button(
        top,
        text="← Back",
        command=home_page,
        bg=BG,
        bd=0,
        font=FONT_SUB
    ).pack(side="left", padx=10, pady=10)

    tk.Label(
        top,
        text="Weekly Summary 📊",
        font=FONT_SUB,
        bg=BG
    ).pack(pady=10)

    income, expense = database.get_weekly_summary(current_user_id)
    balance = income - expense

    row = tk.Frame(root, bg=BG)
    row.pack(pady=10)

    tk.Label(row, text=f"Income ₹ {income}", font=FONT_SUB, bg=BG).grid(row=0, column=0, padx=15)
    tk.Label(row, text=f"Expense ₹ {expense}", font=FONT_SUB, bg=BG).grid(row=0, column=1, padx=15)

    color = "green" if balance >= 0 else "red"
    tk.Label(
        row,
        text=f"Balance ₹ {balance}",
        font=FONT_SUB,
        fg=color,
        bg=BG
    ).grid(row=0, column=2, padx=15)

    # PIE CHART (SAFE)
    if income > 0 or expense > 0:
        fig, ax = plt.subplots(figsize=(4, 4))
        ax.pie(
            [income, expense],
            labels=["Income", "Expense"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax.set_title("Weekly Income vs Expense")

        canvas = FigureCanvasTkAgg(fig, root)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=15)

def monthly_summary_page():
    clear_window()

    # TOP BAR
    top = tk.Frame(root, bg=BG)
    top.pack(fill="x")

    tk.Button(top, text="← Back", command=home_page).pack(
        side="left", padx=10, pady=10
    )

    tk.Label(
        top,
        text="Monthly Summary 📆",
        font=FONT_TITLE,
        bg=BG
    ).pack(pady=10)

    income, expense = database.get_monthly_summary(current_user_id)
    balance = income - expense

    # SUMMARY ROW
    row = tk.Frame(root, bg=BG)
    row.pack(pady=10)

    tk.Label(row, text=f"Income : ₹ {income}",
             font=FONT_SUB, bg=BG).grid(row=0, column=0, padx=20)

    tk.Label(row, text=f"Expense : ₹ {expense}",
             font=FONT_SUB, bg=BG).grid(row=0, column=1, padx=20)

    bal_color = "green" if balance >= 0 else "red"
    tk.Label(row, text=f"Balance : ₹ {balance}",
             font=FONT_SUB, fg=bal_color, bg=BG).grid(row=0, column=2, padx=20)

    # -------- PIE CHART (THIS WAS MISSING ❗) --------
    if income > 0 or expense > 0:
        fig, ax = plt.subplots(figsize=(4, 4))
        ax.pie(
            [income, expense],
            labels=["Income", "Expense"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax.set_title("Monthly Income vs Expense")

        canvas = FigureCanvasTkAgg(fig, root)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)        
      
# ---------------- START ----------------
login_page()
root.mainloop()