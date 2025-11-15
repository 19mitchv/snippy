from cProfile import label
from socket import timeout
import sys
from tkinter import messagebox
import tkinter as tk
import sqlite3
import subprocess

# Try to use ttkbootstrap for a nicer themed UI; fall back to tkinter's ttk if missing
try:
    import ttkbootstrap as ttk
    from ttkbootstrap.constants import *
    TTB_AVAILABLE = True
except Exception:
    import tkinter.ttk as ttk
    TTB_AVAILABLE = False

from PIL import Image, ImageTk

import os
# Optional: accept user_id via argv when launching main directly
if len(sys.argv) > 1:
    user_id = int(sys.argv[1])
else:
    user_id = None

# Use shared DB utilities from db_utils.py to avoid duplication
from db_utils import init_db, signup, login, get_connection








def open_main_menu(user_id, username):
    

 #messagebox.showinfo("Login", "Welcome back to Snippy! :)")

    
  
    root.destroy()

    subprocess.Popen(["python3.13", "main.py", str(user_id), username])  


def handle_login():
    username = username_entry.get()
    password = password_entry.get()


    if not username or not password:
        messagebox.showerror("Error", "Please enter both username and password.")
        return
        

    userRow = login(username, password)
    if userRow:
        user_id = userRow[0]  # Assuming the first column is the user ID
        open_main_menu(user_id, username)
    else:
        messagebox.showerror("Error", "Wrong username or password.")





def handle_signup():
    username = username_entry.get()
    password = password_entry.get()

    if not username or not password:
        messagebox.showerror("Error", "Please enter both username and password.")
        return



    if signup(username, password):
        messagebox.showinfo("Signup", "Account created! You can now log in.")
    else:
        messagebox.showerror("Error", "Username already exists.")





# Create root window; prefer ttkbootstrap.Window when available
if TTB_AVAILABLE:
    root = ttk.Window(themename="litera")
else:
    root = tk.Tk()
root.title("Snippy Login")
root.configure(bg="#FFC5D3")
root.geometry("400x500")
root.resizable(False, False)

# --- Main frame ---
frame = tk.Frame(root, width=360, height=400, bg='white')
frame.pack(expand=True)
frame.pack_propagate(False)  # Prevent frame from resizing to children

# --- Load image ---
# Re-enabled per user request: show flashcard background
pil_img = Image.open('images/flashcardOutline.gif')
pil_img = pil_img.resize((360, 400))  # Same size as frame
bg_image = ImageTk.PhotoImage(pil_img)

bg_label = tk.Label(frame, image=bg_image, bg='white')
bg_label.place(x=0, y=0, relwidth=1, relheight=1)  # Fill the frame
bg_label.image = bg_image  # Keep reference


# removed duplicate centered logo (kept the larger top logo only)

# show a textual title at the top (no Snippy logos)
title_label = tk.Label(frame, text="Welcome to Snippy", font=("Helvetica", 18, "bold"), bg='white', fg='#3F0B13')
title_label.pack(pady=(20, 15))

if TTB_AVAILABLE:
    ttk.Label(frame, text="Username:", bootstyle="secondary", anchor='w').pack(anchor="w", padx=20)
    username_entry = ttk.Entry(frame, width=30)
    username_entry.pack(pady=5, padx=20)

    ttk.Label(frame, text="Password:", bootstyle="secondary", anchor='w').pack(anchor="w", padx=20)
    password_entry = ttk.Entry(frame, show="*", width=30)
    password_entry.pack(pady=5, padx=20)

    button_frame = tk.Frame(frame, bg='white')
    button_frame.pack(pady=15)
    ttk.Button(button_frame, text="Login", bootstyle="warning", command=handle_login).pack(side="left", padx=10)
    ttk.Button(button_frame, text="Sign Up", bootstyle="light", command=handle_signup).pack(side="left", padx=10)
else:
    tk.Label(frame, text="Username:", bg='white').pack(anchor="w", padx=20)
    username_entry = tk.Entry(frame, width=30, bg='white', fg='black', relief='solid', bd=1, highlightthickness=1, highlightbackground='#CCCCCC', font=('Helvetica', 12))
    username_entry.pack(pady=5, padx=20)

    tk.Label(frame, text="Password:", bg='white').pack(anchor="w", padx=20)
    password_entry = tk.Entry(frame, show="*", width=30, bg='white', fg='black', relief='solid', bd=1, highlightthickness=1, highlightbackground='#CCCCCC', font=('Helvetica', 12))
    password_entry.pack(pady=5, padx=20)

    button_frame = tk.Frame(frame, bg='white')
    button_frame.pack(pady=15)
    login_btn = tk.Button(button_frame, text="Login", bg='#FFB6C1', fg='#3F0B13', activebackground='#FF9FB3', activeforeground='#3F0B13', font=('Helvetica', 11, 'bold'), bd=0, padx=12, pady=6, command=handle_login)
    login_btn.pack(side="left", padx=10)
    signup_btn = tk.Button(button_frame, text="Sign Up", bg='white', fg='black', activebackground='#EEEEEE', font=('Helvetica', 11), bd=0, padx=12, pady=6, command=handle_signup)
    signup_btn.pack(side="left", padx=10)



try:
    # ginger cat image at the bottom-right of the flashcard frame
    ginger_img_pil = Image.open('images/gingerCat.png')
    ginger_img_pil = ginger_img_pil.resize((90, 90))
    ginger_img = ImageTk.PhotoImage(ginger_img_pil)
    ginger_label = tk.Label(frame, image=ginger_img, bg='white')
    ginger_label.image = ginger_img  # keep reference
    # place it near the bottom-right of the frame (adjust relx/rely to taste)
    ginger_label.place(relx=0.95, rely=0.85, anchor='se')
except Exception:
    # if image fails to load, continue with log in
    pass


try:
    blackCat_img_pil = Image.open('images/blackCat.jpg')
    blackCat_img_pil = blackCat_img_pil.resize((80, 80))
    blackCat_img = ImageTk.PhotoImage(blackCat_img_pil)
    blackCat_label = tk.Label(frame, image=blackCat_img, bg='white')
    blackCat_label.image = blackCat_img  # keep reference
    # place it near the bottom-left of the frame (adjust relx/rely to taste)
    blackCat_label.place(relx=0.05, rely=0.85, anchor='sw')
except Exception:
    # if image fails to load, continue with log in
    pass






init_db()
root.mainloop()
