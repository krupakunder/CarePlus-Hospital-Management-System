import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os
import subprocess
import sys
from datetime import datetime

base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "hos.db")

conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    phone TEXT,
    doctor_name TEXT,
    appointment_date TEXT,
    appointment_time TEXT,
    reason TEXT
)
""")
conn.commit()

win = tk.Tk()
win.title("Book Appointment")
win.geometry("900x480")
win.resizable(False, False)

win.attributes('-topmost', True)
win.after(500, lambda: win.attributes('-topmost', False))
win.state('zoomed')
win.deiconify()
win.lift()

tk.Label(win, text="Appointment Booking", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=10)

main = tk.Frame(win)
main.pack(pady=10)

form = tk.LabelFrame(main, text="Patient Details", padx=15, pady=15)
form.grid(row=0, column=0, padx=20)

tk.Label(form, text="Patient Name").grid(row=0, column=0, sticky="w")
patient_entry = tk.Entry(form, width=30)
patient_entry.grid(row=0, column=1, pady=5)

tk.Label(form, text="Phone Number").grid(row=1, column=0, sticky="w")
phone_entry = tk.Entry(form, width=30)
phone_entry.grid(row=1, column=1, pady=5)

tk.Label(form, text="Doctor Name").grid(row=2, column=0, sticky="w")
doctor_combo = ttk.Combobox(form, state="readonly", width=28)
doctor_combo.grid(row=2, column=1, pady=5)

tk.Label(form, text="Appointment Date (DD-MM-YYYY)").grid(row=3, column=0, sticky="w")
date_entry = tk.Entry(form, width=30)
date_entry.grid(row=3, column=1, pady=5)

tk.Label(form, text="Appointment Time (HH:MM)").grid(row=4, column=0, sticky="w")
time_entry = tk.Entry(form, width=30)
time_entry.grid(row=4, column=1, pady=5)

tk.Label(form, text="Reason").grid(row=5, column=0, sticky="w")
reason_entry = tk.Entry(form, width=30)
reason_entry.grid(row=5, column=1, pady=5)

right = tk.LabelFrame(main, text="Available Doctors", padx=10, pady=10)
right.grid(row=0, column=1)

cols = ("Name", "Specialization", "Phone")
doctor_table = ttk.Treeview(right, columns=cols, show="headings", height=10)

for col in cols:
    doctor_table.heading(col, text=col)
    doctor_table.column(col, width=120)

doctor_table.pack()

def load_doctors():
    doctor_table.delete(*doctor_table.get_children())
    cur.execute("SELECT name, specialization, phone FROM doctors")
    rows = cur.fetchall()
    names = []
    for row in rows:
        doctor_table.insert("", tk.END, values=row)
        names.append(row[0])
    doctor_combo["values"] = names

def book_appointment():
    patient = patient_entry.get().strip()
    phone = phone_entry.get().strip()
    doctor = doctor_combo.get().strip()
    date = date_entry.get().strip()
    time = time_entry.get().strip()
    reason = reason_entry.get().strip()

    if not all([patient, phone, doctor, date, time, reason]):
        messagebox.showerror("Error", "All fields are mandatory")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Error", "Enter valid 10-digit phone number")
        return

    try:
        datetime.strptime(date, "%d-%m-%Y")
    except ValueError:
        messagebox.showerror("Error", "Date must be DD-MM-YYYY")
        return

    try:
        datetime.strptime(time, "%H:%M")
    except ValueError:
        messagebox.showerror("Error", "Time must be HH:MM")
        return

    cur.execute("""
        INSERT INTO appointments
        (patient_name, phone, doctor_name, appointment_date, appointment_time, reason)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (patient, phone, doctor, date, time, reason))
    conn.commit()

    messagebox.showinfo("Success", "Appointment booked successfully")
    win.destroy()
    subprocess.Popen([sys.executable, os.path.join(base_dir, "patient_login.py")])

btn_frame = tk.Frame(win)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="BOOK APPOINTMENT", width=18, bg="#27ae60", fg="white", command=book_appointment).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="CANCEL", width=18, bg="#c0392b", fg="white", command=win.destroy).grid(row=0, column=1, padx=10)

load_doctors()
win.mainloop()