import tkinter as tk
from tkinter import ttk
from db_utils import getUserProfile

def open_profile_window(root, user_id, username):
    # Fetch user info from DB
    user = getUserProfile(user_id)
    print('DEBUG: user has been fetched from DB:', user)

    # If the user doesn't exist, use the passed username as fallback
    if not user:
        user = {
            'username': username or 'exampleUSER',
            'points_all_time': 'x',
            'points_this_week': 'x',
            'decks_created': 'x',
            'friends': 'x'
        }

    window = tk.Toplevel(root)
    window.title("Profile")
    window.configure(bg="#6AC5FE")
    window.geometry('1024x768')
  
    # Back button
    back_btn = tk.Button(
        window,
        text="Close",
        font=('Open Sans', 12),
        bg='white',
        fg='red',
        command=window.destroy
    )
    back_btn.place(x=20, y=20)

    title_label = tk.Label(
        window, 
        text='Your Profile',
        font=('Open Sans', 24, 'bold'),
        fg='#6AC5FE',
        bg='#6AC5FE'
    )
    title_label.pack(pady=20)

    tk.Label(
        window,
        text=f'Username: {user["username"]}',
        font=('Open Sans', 16),
        fg='white',
        bg='#6AC5FE'
    ).pack(pady=10)

    tk.Label(
        window,
        text=f'Points Earned (all time): {user["points_all_time"]}',
        font=('Open Sans', 16),
        fg='white',
        bg='#6AC5FE'
    ).pack(pady=10)

    tk.Label(
        window,
        text=f'Points Earned (this week): {user["points_this_week"]}',
        font=('Open Sans', 16),
        fg='white',
        bg='#6AC5FE'
    ).pack(pady=10)

    tk.Label(
        window,
        text=f'Decks Created: {user["decks_created"]}',
        font=('Open Sans', 16),
        fg='white',
        bg='#6AC5FE'
    ).pack(pady=10)

    tk.Label(
        window,
        text=f'Friends: {user["friends"]}',
        font=('Open Sans', 16),
        fg='white',
        bg='#6AC5FE'
    ).pack(pady=10)



    n = tk.StringVar()
    display = ttk.Combobox(window, textvariable=n, state='readonly', width=30, font=('Open Sans', 14))
    display['values'] = ('Light Mode', 'Dark Mode', 'Dyslexia Friendly')
    display.current(0)
    display.pack(pady=10)
    window.mainloop()