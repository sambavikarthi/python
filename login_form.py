import tkinter as tk
from tkinter import messagebox

# Function to handle login
def login():
    user = username_entry.get()
    pwd = password_entry.get()
    
    # Simple hardcoded validation (replace with DB/auth later)
    if user == "admin" and pwd == "password123":
        messagebox.showinfo("Login Success", "Welcome, admin!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# Function to handle cancel/exit
def cancel():
    root.destroy()

# Create main window
root = tk.Tk()
root.title("Login Form")
root.geometry("300x220")
root.resizable(False, False)

# Username label and entry
tk.Label(root, text="Username:").pack(pady=(20, 5))
username_entry = tk.Entry(root)
username_entry.pack()

# Password label and entry
tk.Label(root, text="Password:").pack(pady=(10, 5))
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Frame for buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

# Submit button
tk.Button(button_frame, text="Submit", width=10, command=login).grid(row=0, column=0, padx=5)

# Cancel button
tk.Button(button_frame, text="Cancel", width=10, command=cancel).grid(row=0, column=1, padx=5)

# Run the GUI
root.mainloop()