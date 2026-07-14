import sqlite3

DB_NAME = "bmi.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_record(name, weight, height, bmi, date):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO bmi_records(name,weight,height,bmi,date) VALUES(?,?,?,?,?)",
            (name, weight, height, bmi, date)
        )

        conn.commit()
        conn.close()

    except sqlite3.Error as e:
        raise Exception(f"Database Error: {e}")


def get_history(name):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT date,bmi FROM bmi_records WHERE name=?",
            (name,)
        )

        data = cursor.fetchall()

        conn.close()

        return data

    except sqlite3.Error as e:
        raise Exception(f"Database Error: {e}")