import tkinter as tk

def open_leaderboard_window(parent, user_id):
    window = tk.Toplevel(parent)
    window.title("Leaderboard & Friends")
    window.configure(bg="#6AC5FE")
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

    title_label = tk.Label(
    window, 
    text='Leaderboard & Friends',
    font=('Open Sans', 24, 'bold'),
    fg='white',
    bg='#6AC5FE'
  )
    title_label.pack(pady=20)


    friendSearch = tk.Label(
    window,     
    text='add a friend:',
    font=('Open Sans', 16),
    bg='#6AC5FE',
    fg='#FFFFFF'
  )


    #entry box for username v
    friendSearch.pack(pady=10)
    usernameEntry = tk.Entry(
    window,
    font=('Open Sans', 14),
    bg = '#FADADD',
    fg = '#D90166',
    width=50
  )
    usernameEntry.pack(pady=5)