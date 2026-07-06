import tkinter as tk
from tkinter import messagebox
import mysql.connector
import subprocess

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Madan@250406",
    database="expense_tracker"
)
cursor = conn.cursor()

# Create users table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50)
)
""")
conn.commit()

# Insert a test user if table is empty
cursor.execute("SELECT * FROM users")
if cursor.fetchone() is None:
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', '123')")
    conn.commit()

# ---------------- LOGIN WINDOW ---------------- #
login = tk.Tk()
login.title("Login - Expense Tracker")
login.geometry("400x250")

tk.Label(login, text="Username", font=("Arial", 12)).pack(pady=5)
username_entry = tk.Entry(login, font=("Arial", 12))
username_entry.pack()

tk.Label(login, text="Password", font=("Arial", 12)).pack(pady=5)
password_entry = tk.Entry(login, font=("Arial", 12), show="*")
password_entry.pack()

def check_login():
    username = username_entry.get()
    password = password_entry.get()

    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s",
                   (username, password))
    result = cursor.fetchone()

    if result:
        messagebox.showinfo("Success", "Login Successful! Opening Expense Tracker...")
        login.destroy()  # Close login window

        # OPEN YOUR MAIN APPLICATION
        subprocess.Popen(["python", "travel_gui.py"])

    else:
        messagebox.showerror("Error", "Invalid Username or Password")

tk.Button(login, text="Login", font=("Arial", 12), command=check_login).pack(pady=15)

login.mainloop()