import tkinter as tk
from PIL import Image, ImageTk

def open_admin_login():
    root.destroy()
    import admin_login  

def open_patient_login():
    root.destroy()
    import patient_login 

root = tk.Tk()
root.title("CarePlus")
root.geometry("600x350")

bg_image = Image.open(r"C:\Users\HP\OneDrive\mini\pii.jpg")
bg_image = bg_image.resize((1500, 950), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.image = bg_photo   
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

tk.Label(
    root,
    text="CarePlus",
    font=("Arial", 20, "bold"),
    bg="#f2f2f2"
).pack(pady=30)

tk.Label(
    root,
    text="Select Login Type",
    font=("Arial", 14),
    bg="#f2f2f2"
).pack(pady=10)

tk.Button(
    root,
    text="Patient Login",
    width=20,
    height=2,
    bg="#808080",
    fg="white",
    font=("Arial", 11),
    command=open_patient_login
).pack(pady=10)

tk.Button(
    root,
    text="Admin Login",
    width=20,
    height=2,
    bg="#505050",
    fg="white",
    font=("Arial", 11),
    command=open_admin_login
).pack(pady=10)

root.mainloop()