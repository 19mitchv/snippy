import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))  # adds project root to path

from main import run_main_menu 
from db_utils import get_connection

def get_user_id(username):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM users WHERE username = ?", (username,))
    row = c.fetchone()
    conn.close()
    if row:
        return row[0]  # Return the existing user_id
    else:
        return None  # User not found




def open_auth_window(username):
    """
    Simulates the authentication/login window.
    """
    print('Auth window opens here...')
    user_id = get_user_id(username)
    print(f'User authenticated: {username} (user_id={user_id})')

    run_main_menu(user_id, username)


