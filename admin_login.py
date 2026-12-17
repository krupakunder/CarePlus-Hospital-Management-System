import tkinter as tk
from tkinter import messagebox
import sqlite3

def check_admin(username, password):
    conn = sqlite3.connect("hos.db")
    cur = conn.cursor()
 
    cur.execute(
        "SELECT * FROM admin WHERE username=? AND password=?",
        (username, password)
    )
    result = cur.fetchone()
    conn.close()
    return result

login = tk.Tk()
login.title("Admin Login")
login.geometry("450x350")
login.state('zoomed')
login.configure(bg="#f2f2f2")

tk.Label(
    login,
    text="Admin Login",
    font=("Arial", 18, "bold"),
    bg="#f2f2f2"
).pack(pady=20)

frame = tk.Frame(login, bg="#f2f2f2")
frame.pack(pady=10)

tk.Label(frame, text="Username", bg="#f2f2f2").grid(row=0, column=0, pady=10)
user_entry = tk.Entry(frame, width=25)
user_entry.grid(row=0, column=1)

tk.Label(frame, text="Password", bg="#f2f2f2").grid(row=1, column=0, pady=10)
pass_entry = tk.Entry(frame, width=25, show="*")
pass_entry.grid(row=1, column=1)

def login_action():
    if check_admin(user_entry.get(), pass_entry.get()):
        messagebox.showinfo("Success", "Login Successful")
        login.destroy()
        import admin_dashboard
    else:
        messagebox.showerror("Error", "Invalid Username or Password")

tk.Button(
    login,
    text="Login",
    width=15,
    bg="#505050",
    fg="white",
    command=login_action
).pack(pady=10)

tk.Button(
    login,
    text="Back",
    width=15,
    bg="#808080",
    fg="white",
    command=login.destroy
).pack()

login.mainloop()