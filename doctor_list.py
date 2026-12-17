import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

def open_doctors_window(parent):

    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "hos.db")

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS doctors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        specialization TEXT,
        phone TEXT
    )
    """)
    conn.commit()

    win = tk.Toplevel(parent)
    win.title("Doctor Management")
    win.geometry("700x400")

    frame = tk.Frame(win)
    frame.pack(pady=10)

    tk.Label(frame, text="Doctor Name").grid(row=0, column=0)
    name_entry = tk.Entry(frame)
    name_entry.grid(row=0, column=1)

    tk.Label(frame, text="Specialization").grid(row=0, column=2)
    spec_entry = tk.Entry(frame)
    spec_entry.grid(row=0, column=3)

    tk.Label(frame, text="Phone").grid(row=0, column=4)
    phone_entry = tk.Entry(frame)
    phone_entry.grid(row=0, column=5)

    
    columns = ("Name", "Specialization", "Phone")
    tree = ttk.Treeview(win, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=200)

    tree.pack(fill="both", expand=True)

    
    def load_data():
        tree.delete(*tree.get_children())
        cur.execute("SELECT name, specialization, phone FROM doctors")
        for row in cur.fetchall():
            tree.insert("", tk.END, values=row)

    def clear():
        name_entry.delete(0, tk.END)
        spec_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)

    def add_doctor():
        if name_entry.get() == "":
            messagebox.showerror("Error", "Enter name")
            return

        cur.execute(
            "INSERT OR IGNORE INTO doctors (name, specialization, phone) VALUES (?, ?, ?)",
            (name_entry.get(), spec_entry.get(), phone_entry.get())
        )
        conn.commit()
        load_data()
        clear()

    def delete_doctor():
        selected = tree.selection()
        if not selected:
            return

        name = tree.item(selected)["values"][0]
        cur.execute("DELETE FROM doctors WHERE name=?", (name,))
        conn.commit()
        load_data()


    btn = tk.Frame(win)
    btn.pack(pady=10)

    tk.Button(btn, text="Add", command=add_doctor).pack(side="left", padx=5)
    tk.Button(btn, text="Delete", command=delete_doctor).pack(side="left", padx=5)

    load_data()