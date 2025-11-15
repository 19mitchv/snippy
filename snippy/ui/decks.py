import tkinter as tk
from tkinter import messagebox
from db_utils import get_connection

# Helper functions for deck and card queries

def get_deck_id(deck_name, user_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM decks WHERE deck_name = ? AND user_id = ?", (deck_name, user_id))
    deck_row = c.fetchone()
    conn.close()
    return deck_row[0] if deck_row else None


def get_flashcards(deck_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, front, back FROM flashcards WHERE deck_id = ?", (deck_id,))
    cards = c.fetchall()
    conn.close()
    return cards

# function to open the "My Decks" window
def open_decks_window(parent_window, user_id, username):
    

    # create a new top-level window
    window = tk.Toplevel(parent_window)
    window.title("My Decks")
    window.configure(bg="#6AC5FE")
    window.geometry('1024x768')

    
    # back exit button for user to return to main menu
    back_btn = tk.Button(
        window,
        text="Close",
        font=('Open Sans', 12),
        bg='white',
        fg='red',
        command=window.destroy
    )
    back_btn.place(x=20, y=20)


    # window titlw 
    title_label = tk.Label(
        window, 
        text=f"{username}'s Decks",  #user specific decks eg/ "Victoria's Decks"
        font=('Open Sans', 24, 'bold'), 
        fg='white',
        bg='#6AC5FE' #blue 
    )
    title_label.pack(pady=20)

    
  
    deck_list_frame = tk.Frame(window, bg='#6AC5FE')
    # allows the deck list to resize but leave room for a footer
    deck_list_frame.pack(expand=True, fill='both', padx=12, pady=(12, 90))

    
    
    # fetch decks (of the logged in user) and display 
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT deck_name FROM decks WHERE user_id = ?", (user_id,))
    decks = c.fetchall()
    conn.close()







    def open_add_folder_window(parent, user_id):
        window = tk.Toplevel(parent)
        window.title("Create a New Folder")
        window.configure(bg="#6AC5FE")
        window.geometry('400x300')
        tk.Label(window, text="Create a New Folder", font=('Open Sans', 18, 'bold'), bg="#6AC5FE", fg="white").pack(pady=20)
       
        #text for folder name v
        folderNameLabel = tk.Label(
            window,
            text="Name:",
            font=('Open Sans', 14),
            bg='#6AC5FE',
            fg='white'
        )
        folderNameLabel.pack(pady=10)
        


        #entry box for folder name
        folderNameEntry = tk.Entry(
            window,
            font=('Open Sans', 14),
            bg='#FADADD',
            fg='#D90166',
            width=30
        )
        folderNameEntry.pack(pady=5)


        # function to create the folder
        def create_folder():
            folder_name = folderNameEntry.get().strip()
            if not folder_name:
                messagebox.showwarning("Warning", "Folder name cannot be empty.")
                return
            # Further implementation needed here for adding folders

            #  now show confirmation and close the add-folder window
            messagebox.showinfo("Success", f"Folder '{folder_name}' created!")
            window.destroy()

        create_folder_btn = tk.Button(
            window,
            text="Create Folder",
            font=('Open Sans', 14),
            bg='#FADADD',
            fg='#D90166',
            command=create_folder
        )
        create_folder_btn.pack(pady=20)






    # add a folder button
    folderBtn = tk.Button( 
        deck_list_frame,
        text="+ Folder",
        font=('Open Sans', 14),
        bg='white',
        fg='#6AC5FE',
        activebackground= '#6AC5FE',
        activeforeground='white',
        relief='flat',
        borderwidth=0,
        highlightthickness=0,
        highlightbackground='#6AC5FE',
        highlightcolor='#6AC5FE',
    )
    folderBtn.config(command=lambda: open_add_folder_window(window, user_id))
    
    folderBtn.pack(pady=5)


    #title label 'Your Decks:' v
    titleLabel= tk.Label(
            deck_list_frame,
            text="Your Decks:",
            font=('Open Sans', 20, 'bold'),
            fg='white',
            bg='#6AC5FE'
        )   
    titleLabel.pack(pady=10)



# options for when user clicks on a deck - allows to study, modify, delete

    open_deck_options_win = [None]
    
    #function for when user clicks on a deck 
    #options available: modify cards, delete deck, study deck

    def open_deck_options_single(parent, user_id, deck_name):
        if open_deck_options_win[0] is not None:
            try:
                open_deck_options_win[0].destroy()
            except:
                pass
        
        option_window = tk.Toplevel(parent) #deck options window
        open_deck_options_win[0] = option_window
        option_window.title(f"Selected Deck: {deck_name}")
        option_window.configure(bg="#6AC5FE")
        option_window.geometry('400x300')
        tk.Label(option_window, text=f"Deck: {deck_name}", font=('Open Sans', 18, 'bold'), bg="#6AC5FE", fg="white").pack(pady=20)
        modify_win = [None]

        def openModify(parent, user_id, deck_name):
            if modify_win[0] is not None:
                try:
                    modify_win[0].destroy()
                except:
                    pass
            win = tk.Toplevel(parent)
            modify_win[0] = win
            win.title(f"Modify Cards: {deck_name}")
            win.configure(bg="#6AC5FE")
            win.geometry('600x500')
            tk.Label(win, text=f"Modify Cards in '{deck_name}'", font=('Open Sans', 18, 'bold'), bg="#6AC5FE", fg="white").pack(pady=20)
            deck_id = get_deck_id(deck_name, user_id)
            if not deck_id:
                tk.Label(win, text="Deck not found.", font=('Open Sans', 14), bg="#6AC5FE", fg="red").pack()
                return
            cards = get_flashcards(deck_id)
            card_frame = tk.Frame(win, bg="#6AC5FE")
            card_frame.pack(pady=10)
            for card_id, front, back in cards:
                cardRow = tk.Frame(card_frame, bg="#6AC5FE")
                cardRow.pack(fill='x', pady=5)
                frontField = tk.Entry(cardRow, font=('Open Sans', 14), width=20)
                frontField.insert(0, front)
                frontField.pack(side='left', padx=5)
                backField = tk.Entry(cardRow, font=('Open Sans', 14), width=20)
                backField.insert(0, back)
                backField.pack(side='left', padx=5)
                def make_save_edit(card_id, fe, be):
                    def save_edit():
                        new_front = fe.get().strip()
                        new_back = be.get().strip()
                        conn = get_connection()
                        c = conn.cursor()
                        c.execute("UPDATE flashcards SET front = ?, back = ? WHERE id = ?", (new_front, new_back, card_id))
                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Card updated!", "Card updated!")
                    return save_edit
                edit_btn = tk.Button(cardRow, text="Save", font=('Open Sans', 12), bg='white', fg='#6AC5FE', command=make_save_edit(card_id, frontField, backField))
                edit_btn.pack(side='left', padx=5)
                def make_delete_card(card_id, row):
                    def delete_card():
                        conn = get_connection()
                        c = conn.cursor()
                        c.execute("DELETE FROM flashcards WHERE id = ?", (card_id,))
                        conn.commit()
                        conn.close()
                        row.destroy()
                        messagebox.showinfo("Card deleted!", "Card deleted!")
                    return delete_card
                del_btn = tk.Button(cardRow, text="Delete", font=('Open Sans', 12), bg='white', fg='red', command=make_delete_card(card_id, cardRow))
                del_btn.pack(side='left', padx=5)
            add_frame = tk.Frame(win, bg="#6AC5FE")
            add_frame.pack(pady=20)
            new_frontField = tk.Entry(add_frame, font=('Open Sans', 14), width=20)
            new_frontField.pack(side='left', padx=5)
            new_backField = tk.Entry(add_frame, font=('Open Sans', 14), width=20)
            new_backField.pack(side='left', padx=5)
            def add_card():
                new_front = new_frontField.get().strip()
                new_back = new_backField.get().strip()
                if not new_front or not new_back:
                    messagebox.showerror("Error", "Fill front & back")
                    return
                conn = get_connection()
                c = conn.cursor()
                c.execute("INSERT INTO flashcards (deck_id, front, back) VALUES (?, ?, ?)", (deck_id, new_front, new_back))
                conn.commit()
                conn.close()
                messagebox.showinfo("New card added!", "New card added, get studying!")
                new_frontField.delete(0, tk.END)
                new_backField.delete(0, tk.END)
            add_btn = tk.Button(add_frame, text="Add Card", font=('Open Sans', 12), bg='white', fg='#6AC5FE', command=add_card)
            add_btn.pack(side='left', padx=5)

        modify_btn = tk.Button(option_window, text="Modify Cards", font=('Open Sans', 14), bg='#6AC5FE', fg='#FF007F', command=lambda: openModify(option_window, user_id, deck_name))
        modify_btn.pack(pady=10)
        # more to be added for study and delete deck functionality
        delete_btn = tk.Button(option_window, text="Delete Deck", font=('Open Sans', 14), bg='#484EFE', fg='#FF007F', command=lambda: print(f"Delete {deck_name}"))
        delete_btn.pack(pady=10)
        



        study_btn = tk.Button(option_window, text="Study Deck", font=('Open Sans', 14), bg='#484EFE', fg='#FF007F', command=lambda: print(f"Study {deck_name}"))
        study_btn.pack(pady=10)




    if not decks:
        no_decks_label = tk.Label(
            deck_list_frame,
            text="No decks created",
            font=('Open Sans', 14),
            bg='#6AC5FE',
            fg='white'
        )
        no_decks_label.pack()
    else:
        for deck in decks:
            deck_name = deck[0]
            deckBtn = tk.Button(
                deck_list_frame,
                text=deck_name,
                font=('Open Sans', 16),
                bg='white',
                fg='#D90166',
                padx=10, pady=5,
                command=lambda dn=deck_name: open_deck_options_single(window, user_id, dn)
            )
            deckBtn.pack(pady=5)
            print(f"DEBUG: Displaying deck: {deck_name}")


        #folder label 'Folders:' v
    folderlabel = tk.Label(
            deck_list_frame,
            text="Folders:",
            font=('Open Sans', 20, 'bold'),
            bg='#6AC5FE',
            fg='white'
        )
    folderlabel.pack(pady=5)







    # Footer bar: show username, deck count and quick action buttons
    num_decks = len(decks) if decks else 0
    footer = tk.Frame(window, bg='#3F63FF', relief='raised', bd=1)
    footer.pack(side='bottom', fill='x')




    due_btn = tk.Button(
        footer,
        text="Due Decks",
        font=('Open Sans', 12),
        bg='white',
        fg='#3F63FF',
        
        
    )
    due_btn.pack(side='left', padx=8, pady=8)






    
    
    
    
    
    footer_label = tk.Label(
        footer,
        text=f"user studying: {username}    |    Decks: {num_decks}",
        font=('Open Sans', 12),
        fg='white',
        bg='#3F63FF'
    )
    footer_label.pack(side='left', padx=16, pady=8)

    # New Deck button on the right
    def open_create():
        try:
            from ui.create_deck import open_create_deck_window
            open_create_deck_window(window, user_id)
        except Exception as e:
            messagebox.showerror("error", f"Could not open Create Deck: {e}")

    new_btn = tk.Button(
        footer,
        text="New Deck",
        font=('Open Sans', 12),
        bg='white',
        fg='#3F63FF',
        command=open_create
    )
    new_btn.pack(side='right', padx=10, pady=6)