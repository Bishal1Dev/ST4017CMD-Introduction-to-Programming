import sqlite3
import tkinter as tk

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        password TEXT
    )
    """
)

conn.commit()

root = tk.Tk()  # Window creation
root.geometry("500x400")
root.title("My registration")

register_frame = tk.Frame(root)

nameLabel = tk.Label(register_frame, text="Name")
nameLabel.pack()

nameEntry = tk.Entry(register_frame)
nameEntry.pack()

ageLabel = tk.Label(register_frame, text="Age")
ageLabel.pack()

ageEntry = tk.Entry(register_frame)
ageEntry.pack()

passwordLabel = tk.Label(register_frame, text="Password")
passwordLabel.pack()

passwordEntry = tk.Entry(register_frame, show="*")
passwordEntry.pack()

register_frame.pack()

root.mainloop()
conn.close()

