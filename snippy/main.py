import tkinter as tk
from tkinter import PhotoImage

def run_main_menu(user_id, username):
    # Initialize database
    from db_utils import init_db
    init_db()  # Make sure DB is initialized

    # Main option window
    root = tk.Tk()
    root.configure(bg="#6AC5FE")
    root.geometry('1024x768')

    # Display a logo
    img = PhotoImage(file='images/snippy.png')
    img = img.subsample(1, 1)
    frame = tk.Frame(root, bg='#6AC5FE')
    frame.pack(expand=True, fill='both')

    image_label = tk.Label(frame, image=img, bg='white')
    image_label.image = img
    image_label.pack(expand=True)



    # text buttons
    button_frame = tk.Frame(root, bg='#6AC5FE')
    button_frame.pack(pady=40)

    btn1 = tk.Button(
        button_frame,
        text="Decks",
        font=("Open Sans", 20, "bold"),
        bg='#FFB6C1',
        fg="#3F0B13",
        width=20,
        height=3,
        command=lambda: handle_decks_window(root, user_id, username)
    )
    btn1.grid(row=0, column=0, padx=20, pady=10)

    btn2 = tk.Button(
        button_frame,
        text="Create Deck",
        font=("Open Sans", 20, "bold"),
        bg='white',
        fg='black',
        width=20,
        height=3,
        command=lambda: handle_create_deck_window(root, user_id)
    )
    btn2.grid(row=0, column=1, padx=20, pady=10)

    btn3 = tk.Button(
        button_frame,
        text="Profile",
        font=("Open Sans", 20, "bold"),
        bg='white',
        fg='black',
        width=20,
        height=3,
        command=lambda: handle_profile_window(root, user_id, username)
    )
    btn3.grid(row=1, column=0, padx=20, pady=10)

    btn4 = tk.Button(
        button_frame,
        text="Leaderboard",
        font=("Open Sans", 20, "bold"),
        bg='white',
        fg='black',
        width=20,
        height=3,
        command=lambda: button4_clicked(root, user_id)
    )
    btn4.grid(row=1, column=1, padx=20, pady=10)

    root.mainloop()


# Button handlers
def handle_decks_window(root, user_id, username):
    from ui.decks import open_decks_window
    open_decks_window(root, user_id, username)


def handle_create_deck_window(root, user_id):
    from ui.create_deck import open_create_deck_window
    open_create_deck_window(root, user_id)


def handle_profile_window(root, user_id, username):
    print(f"DEBUG: handle_profile_window called with username: {username}")
    from ui.profile import open_profile_window
    open_profile_window(root, user_id, username)


def button4_clicked(root, user_id):
    from ui.leaderboard import open_leaderboard_window
    open_leaderboard_window(root, user_id)


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        user_id = int(sys.argv[1])
        username = sys.argv[2]
        run_main_menu(user_id, username)
    else:
        print("Error: main.py requires user_id and username as arguments.")