import sqlite3

DATABASE = "wayfinder.db"


# Connect to database
def connect_db():
    return sqlite3.connect(DATABASE)


# Create database tables
def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    # Favourite locations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS favourites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            place_name TEXT NOT NULL,
            address TEXT
        )
    """)

    # Search history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            start_location TEXT,
            destination TEXT
        )
    """)

    conn.commit()
    conn.close()


# Add favourite location
def add_favourite(place_name, address):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO favourites (place_name, address) VALUES (?, ?)",
        (place_name, address)
    )

    conn.commit()
    conn.close()


# Get favourite locations
def get_favourites():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM favourites")
    records = cursor.fetchall()

    conn.close()
    return records


# Delete favourite location
def delete_favourite(place_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM favourites WHERE id = ?",
        (place_id,)
    )

    conn.commit()
    conn.close()


# Save search history
def add_history(start, destination):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO history (start_location, destination) VALUES (?, ?)",
        (start, destination)
    )

    conn.commit()
    conn.close()


# Get search history
def get_history():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM history ORDER BY id DESC")
    records = cursor.fetchall()

    conn.close()
    return records


# Clear search history
def clear_history():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()


# Create tables automatically
create_tables()

def delete_history(history_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM history WHERE id = ?",
        (history_id,)
    )

    conn.commit()
    conn.close()