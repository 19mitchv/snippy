import tkinter as tk
from tkinter import messagebox
from db_utils import get_connection

def open_create_deck_window(root, user_id): #function to open the "Create Deck" window
  window = tk.Toplevel(root)
  window.title("Create a New Deck")
  window.configure(bg='#6AC5FE')
  window.geometry('1024x768')

  
  # Back button
  back_btn = tk.Button(
    window,
    text="Close",
    font=('Open Sans', 12,),
    bg='white',
    fg = 'red',
    command=window.destroy
  )
  back_btn.place(x=20, y=20)

  # Window title
  title_label = tk.Label(
    window, 
    text='Create a New Deck',
    font=('Open Sans', 24, 'bold'),
    fg='white',
    bg='#6AC5FE'
  )
  title_label.pack(pady=20)


  
 # i cant remeber?
  deck_name_label = tk.Label(
    window,     
    text='Deck Title:',
    font=('Open Sans', 16),
    fg='white',   
    bg='#6AC5FE'
  )





  user_id = user_id  # Store user_id so deck is specific to user
  deck_name_label.pack(pady=10)
  deck_name_entry = tk.Entry(
    window, 
    font=('Open Sans', 14),
    bg = 'white',
    fg = '#D90166',
    width=30
  )   
  deck_name_entry.pack(pady=5)   


  
  def create_deck():
    deck_name = deck_name_entry.get().strip()
    if not deck_name:
        messagebox.showerror("Error", "Deck title cannot be empty.")
        return

    conn = get_connection()
    c = conn.cursor()
    try:
      c.execute("INSERT INTO decks (user_id, deck_name) VALUES (?, ?)", (user_id, deck_name))
      conn.commit()
    except Exception as e:
      messagebox.showerror("Database Error", str(e))
      conn.close()
      return
    conn.close()

    print(f"Creating deck: {deck_name}")
    messagebox.showinfo("Success", f"Deck '{deck_name}' created!")
    window.destroy()

  create_deckBtn = tk.Button(
    window,

    text="Save Deck",
    font=('Open Sans', 16, 'bold'),
    bg='white',
    fg='#D90166',
    command=create_deck
  )
  create_deckBtn.pack(pady=20)



  #subheading 'front' v
  frontLabel = tk.Label(
    window,     
    text='Front:',
    font=('Open Sans', 16),
    bg='#6AC5FE',
    fg='#FFFFFF'
  )


  #entry box for front of card v
  frontLabel.pack(pady=10)
  frontEntry = tk.Entry(
    window,
    font=('Open Sans', 14),
    bg = '#FADADD',
    fg = '#D90166',
    width=50
  )
  frontEntry.pack(pady=5)
  

  #subheading 'back' v
  backLabel = tk.Label(
    window,     
    text='Back:',
    font=('Open Sans', 16),
    bg='#6AC5FE',
    fg='#FFFFFF'
  )
  backLabel.pack(pady=10)
  

  #entry box for back of card v
  backEntry = tk.Entry(
    window,
    font=('Open Sans', 14),
    bg = '#FADADD',
    fg = '#D90166',
    width=50
  )
  backEntry.pack(pady=5)









