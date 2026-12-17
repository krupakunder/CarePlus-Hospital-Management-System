import tkinter as tk
import sqlite3
import os
from tkinter import messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "hos.db")

dashboard = tk.Tk()
dashboard.title("Admin Dashboard")
dashboard.geometry("800x450")
dashboard.state('zoomed')
dashboard.configure(bg="#e6e6e6")


def clear_main():
    for widget in main.winfo_children():
        widget.destroy()

def show_home():
    clear_main()
    tk.Label(
        main,
        text="Welcome to Admin Dashboard",
        font=("Arial", 18, "bold"),
        bg="#e6e6e6"
    ).pack(pady=50)


def delete_patient(patient_id):
    if messagebox.askyesno("Confirm", "Delete this patient?"):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM patientsinfo WHERE id=?", (patient_id,))
        conn.commit()
        conn.close()

        open_patients()

def delete_appointment(app_id):
    if messagebox.askyesno("Confirm", "Delete this appointment?"):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM appointments WHERE id=?", (app_id,))
        conn.commit()
        conn.close()

        open_appointments()


def open_patients():
    clear_main()

    tk.Label(main, text="Patients List",
             font=("Arial", 16, "bold"),
             bg="#e6e6e6").pack(pady=10)

    table_frame = tk.Frame(main, bg="#e6e6e6")
    table_frame.pack()

    columns = ["ID", "Name", "Email", "Contact", "Gender", "DOB", "Address"]

    for i, col in enumerate(columns):
        tk.Label(table_frame, text=col,
                 font=("Arial", 10, "bold"),
                 borderwidth=1, relief="solid",
                 width=12).grid(row=0, column=i)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patientsinfo")
    rows = cursor.fetchall()

    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            tk.Label(table_frame, text=val,
                     borderwidth=1, relief="solid",
                     width=12).grid(row=r, column=c)

        
        tk.Button(table_frame,
                  text="Delete",
                  bg="red",
                  fg="white",
                  command=lambda id=row[0]: delete_patient(id)
                  ).grid(row=r, column=len(row))

    conn.close()

    
    tk.Button(main,
              text="Back",
              bg="black",
              fg="white",
              command=show_home).pack(pady=20)

def open_appointments():
    clear_main()

    tk.Label(main, text="Appointments List",
             font=("Arial", 16, "bold"),
             bg="#e6e6e6").pack(pady=10)

    table_frame = tk.Frame(main, bg="#e6e6e6")
    table_frame.pack()

    columns = ["ID", "Patient", "Phone", "Doctor", "Date", "Time", "Reason"]

    for i, col in enumerate(columns):
        tk.Label(table_frame, text=col,
                 font=("Arial", 10, "bold"),
                 borderwidth=1, relief="solid",
                 width=14).grid(row=0, column=i)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appointments")
    rows = cursor.fetchall()

    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            tk.Label(table_frame, text=val,
                     borderwidth=1, relief="solid",
                     width=14).grid(row=r, column=c)

        tk.Button(table_frame,
                  text="Delete",
                  bg="red",
                  fg="white",
                  command=lambda id=row[0]: delete_appointment(id)
                  ).grid(row=r, column=len(row))

    conn.close()

    tk.Button(main,
              text="Back",
              bg="black",
              fg="white",
              command=show_home).pack(pady=20)

def open_doctors():
    import doctor_list
    doctor_list.open_doctors_window(dashboard)


def logout():
    dashboard.destroy()
    import main


menu = tk.Frame(dashboard, bg="#404040")
menu.pack(side="left", fill="y")

tk.Label(menu, text="ADMIN",
         fg="white", bg="#404040",
         font=("Arial", 16, "bold")).pack(pady=20)

def menu_button(text, cmd):
    return tk.Button(menu, text=text,
                     width=20,
                     bg="#606060",
                     fg="white",
                     relief="flat",
                     font=("Arial", 10),
                     command=cmd)

menu_button("Patients", open_patients).pack(pady=5)
menu_button("Doctors", open_doctors).pack(pady=5)
menu_button("Appointments", open_appointments).pack(pady=5)
menu_button("Logout", logout).pack(pady=20)


main = tk.Frame(dashboard, bg="#e6e6e6")
main.pack(expand=True, fill="both")

show_home()

dashboard.mainloop()