import sqlite3

DB_NAME = "flashcards.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def getUserProfile(user_id):
    conn = get_connection()
    c = conn.cursor()

    # Fetch user by id
    c.execute("SELECT username FROM users WHERE id = ?", (user_id,))
    row = c.fetchone()

    if not row:
        conn.close()
        return None  # Return None if user not found

    username = row[0]  # Get the username from database

    # Points all time
    c.execute("SELECT SUM(points) FROM points WHERE user_id = ?", (user_id,))
    points_all_time = c.fetchone()[0] or 0

    # Points this week
    c.execute("""
        SELECT SUM(points) FROM points
        WHERE user_id = ? AND date >= DATE('now', '-7 days')
    """, (user_id,))
    points_this_week = c.fetchone()[0] or 0

    # Decks created
    c.execute("SELECT COUNT(*) FROM decks WHERE user_id = ?", (user_id,))
    decks_created = c.fetchone()[0] or 0

    friends = 0  # Placeholder

    conn.close()

    return {
        'username': username,
        'points_all_time': points_all_time,
        'points_this_week': points_this_week,
        'decks_created': decks_created,
        'friends': friends
    }







def init_db():
    conn = get_connection()
    c = conn.cursor()

    # users 

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)



    # decks 

    c.execute("""
    CREATE TABLE IF NOT EXISTS decks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        deck_name TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)



    # flashcards 
    
    c.execute("""
    CREATE TABLE IF NOT EXISTS flashcards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        deck_id INTEGER,
        front TEXT,
        back TEXT,
        last_reviewed DATE,
        next_review DATE,
        interval INTEGER,
        ease_factor REAL,
        repetitions INTEGER,
        FOREIGN KEY (deck_id) REFERENCES decks(id)
    )
    """)



    # points 

    c.execute("""
    CREATE TABLE IF NOT EXISTS points (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        points INTEGER,
        date DATE,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)






    conn.commit()
    conn.close()


def signup(username, password):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def login(username, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = c.fetchone()
    conn.close()
    return user