import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
import subprocess
import sys
from PIL import Image, ImageTk
base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "hos.db")
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")
conn.commit()

win = tk.Tk()
win.title("Patient Login")
win.geometry("350x250")
win.resizable(True, True)
win.attributes('-topmost',True)
win.after(500, lambda: win.attributes('-topmost', True))
win.state('zoomed')
win.deiconify()
win.lift()
bg_image = Image.open(r"C:\Users\HP\OneDrive\mini\plog.jpg")
bg_image = bg_image.resize((1500, 950), Image.Resampling.LANCZOS)  
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(win, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1) 
tk.Label(win, text="Patient Login", font=("Arial", 16, "bold")).pack(pady=15)
tk.Label(win, text="Username").pack()
username_entry = tk.Entry(win)
username_entry.pack()
tk.Label(win, text="Password").pack()
password_entry = tk.Entry(win, show="*")
password_entry.pack()
def login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Enter username and password")
        return
    cur.execute("SELECT * FROM patients WHERE username=? AND password=?", (username, password))
    user = cur.fetchone()

    if user:
        messagebox.showinfo("Success", "Patient login successful")
    else:
        cur.execute("INSERT INTO patients (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        messagebox.showinfo("Success", "New patient registered")
    win.destroy()
    patientsinfo_path = os.path.join(base_dir, "patientsinfo.py")
    subprocess.run([sys.executable, patientsinfo_path], check=True)
tk.Button(win, text="Login", width=15, command=login).pack(pady=20)

win.mainloop()