import sqlite3,csv


DB_NAME = "diary_tracker.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS entries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        date TEXT,
        type TEXT,
        category TEXT,
        amount REAL,
        note TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------- AUTH ----------
def register_user(username, password):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )
        conn.commit()
        conn.close()
        return True
    except:
        return False


def login_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM users WHERE username=? AND password=?",
        (username, password)
    )
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None


# ---------- DAILY ----------
def add_entry(user_id, date, type_, category, amount, note):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO entries(user_id,date,type,category,amount,note)
    VALUES(?,?,?,?,?,?)
    """, (user_id, date, type_, category, amount, note))
    conn.commit()
    conn.close()


def get_entries(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    SELECT date,type,category,amount,note
    FROM entries
    WHERE user_id=?
    ORDER BY date
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()
    return rows








def export_all_csv(user_id, file_path):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT date, type, category, amount, note
        FROM entries
        WHERE user_id = ?
        ORDER BY date
    """, (user_id,))

    rows = cur.fetchall()

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Type", "Category", "Amount", "Note"])
        writer.writerows(rows)

    conn.close()



def get_expense_summary_by_category(user_id):
    conn = get_connection()   # ✅ USE SAME DB CONNECTION
    cur = conn.cursor()

    cur.execute("""
        SELECT category, SUM(amount)
        FROM entries
        WHERE user_id = ?
        AND type = 'Expense'
        GROUP BY category
    """, (user_id,))

    data = cur.fetchall()
    conn.close()
    return data

def delete_entry(user_id, date, type_, category, amount, note):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM entries
        WHERE user_id=? AND date=? AND type=? AND category=? AND amount=? AND note=?
    """, (user_id, date, type_, category, amount, note))

    conn.commit()
    conn.close()


def update_entry(user_id, old_data, new_data):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE entries
        SET date=?, type=?, category=?, amount=?, note=?
        WHERE user_id=?
        AND date=? AND type=? AND category=? AND amount=? AND note=?
    """, (
        new_data[0], new_data[1], new_data[2], new_data[3], new_data[4],
        user_id,
        old_data[0], old_data[1], old_data[2], old_data[3], old_data[4]
    ))

    conn.commit()
    conn.close()  
    
create_tables()

# ---------- TOTALS ----------

def get_weekly_total(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT SUM(amount)
        FROM entries
        WHERE user_id = ?
        AND type = 'Expense'
        AND date >= date('now', '-6 days')
    """, (user_id,))

    total = cur.fetchone()[0]
    conn.close()
    return total if total else 0


def get_monthly_total(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT SUM(amount)
        FROM entries
        WHERE user_id = ?
        AND type = 'Expense'
        AND strftime('%Y-%m', date) = strftime('%Y-%m', 'now')
    """, (user_id,))

    total = cur.fetchone()[0]
    conn.close()
    return total if total else 0

def get_weekly_summary(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            SUM(CASE WHEN type='Income' THEN amount ELSE 0 END),
            SUM(CASE WHEN type='Expense' THEN amount ELSE 0 END)
        FROM entries
        WHERE user_id = ?
        AND date >= date('now', '-6 days')
    """, (user_id,))

    income, expense = cur.fetchone()
    conn.close()

    return income or 0, expense or 0


def get_monthly_summary(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            SUM(CASE WHEN type='Income' THEN amount ELSE 0 END),
            SUM(CASE WHEN type='Expense' THEN amount ELSE 0 END)
        FROM entries
        WHERE user_id = ?
        AND strftime('%Y-%m', date) = strftime('%Y-%m', 'now')
    """, (user_id,))

    income, expense = cur.fetchone()
    conn.close()

    return income or 0, expense or 0