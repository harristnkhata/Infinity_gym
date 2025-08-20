import customtkinter as ctk
from tkinter import messagebox
from db import db_connect
from dashboard import Dashboard  # import the fixed dashboard class

def login():
    email = entry_email.get()
    password = entry_password.get()

    conn = db_connect()
    if conn is None:
        messagebox.showerror("Error", "Cannot connect to database")
        return

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM member WHERE email = %s", (email,))
        user = cursor.fetchone()

        if user and user["password"] == password:  # ⚠️ plain-text check
            app.destroy()  # close login window
            Dashboard(user["name"])  # pass username to dashboard
        else:
            messagebox.showerror("Error", "Invalid email or password.")

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        cursor.close()
        conn.close()


# ---------- APP ----------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Login Page")
app.geometry("400x300")

frame = ctk.CTkFrame(master=app)
frame.pack(pady=40, padx=40, fill="both", expand=True)

lbl_title = ctk.CTkLabel(frame, text="Login", font=("Arial", 20, "bold"))
lbl_title.pack(pady=12)

entry_email = ctk.CTkEntry(frame, placeholder_text="Email")
entry_email.pack(pady=12, padx=10)

entry_password = ctk.CTkEntry(frame, placeholder_text="Password", show="*")
entry_password.pack(pady=12, padx=10)

btn_login = ctk.CTkButton(frame, text="Login", command=login)
btn_login.pack(pady=12)

app.mainloop()
