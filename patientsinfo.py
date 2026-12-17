import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
import subprocess
import sys
base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "hos.db")
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS patientsinfo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    contact TEXT,
    gender TEXT,
    dob TEXT,
    address TEXT
)
""")
conn.commit()
win = tk.Tk()
win.title("Patient Registration")
win.geometry("400x450")
win.resizable(False, False)
win.attributes('-topmost', True)
win.after(500, lambda: win.attributes('-topmost', False))
win.state('zoomed')
win.deiconify()
win.lift()
tk.Label(win, text="Patient Registration", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(win, text="Name").pack()
name_entry = tk.Entry(win)
name_entry.pack()

tk.Label(win, text="Email").pack()
email_entry = tk.Entry(win)
email_entry.pack()

tk.Label(win, text="Contact").pack()
contact_entry = tk.Entry(win)
contact_entry.pack()

tk.Label(win, text="Gender").pack()
gender_var = tk.StringVar()
tk.Radiobutton(win, text="Male", variable=gender_var, value="Male").pack()
tk.Radiobutton(win, text="Female", variable=gender_var, value="Female").pack()

tk.Label(win, text="Date of Birth").pack()
dob_entry = tk.Entry(win)
dob_entry.pack()

tk.Label(win, text="Address").pack()
address_entry = tk.Entry(win)
address_entry.pack()
def save_patient():
    name = name_entry.get()
    email = email_entry.get()
    phone = contact_entry.get()
    gender = gender_var.get()
    dob = dob_entry.get()
    address = address_entry.get()

    if not all([name, email, phone, gender, dob, address]):
        messagebox.showerror("Error", "All fields are mandatory")
        return

    if not email.endswith("@gmail.com"):
        messagebox.showerror("Error", "Enter valid Gmail ID")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Error", "Enter valid 10-digit phone number")
        return
    
    if not dob.isdigit() or len(dob) != 8:
        messagebox.showerror("Error", "Enter valid date in DDMMYYY")
        return

    cur.execute(
        "INSERT INTO patientsinfo (name, email, contact, gender, dob, address) VALUES (?, ?, ?, ?, ?, ?)",
        (name, email, phone, gender, dob, address)
    )
    conn.commit()

    messagebox.showinfo("Success", "Patient Registered Successfully")

    win.destroy()
    appointments_path = os.path.join(base_dir, "appointments.py")
    subprocess.run([sys.executable, appointments_path], check=True)

def go_back():
    win.destroy()
tk.Button(win, text="Save", width=15, command=save_patient).pack(pady=10)
tk.Button(win, text="Back", width=15, command=go_back).pack()

win.mainloop()