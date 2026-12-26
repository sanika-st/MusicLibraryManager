
import sqlite3

# Connect to database
def connect_db():
    return sqlite3.connect("music.db")


# Create songs table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS songs (
            song_id INTEGER PRIMARY KEY AUTOINCREMENT,
            song_title TEXT NOT NULL,
            artist TEXT NOT NULL,
            genre TEXT NOT NULL,
            rating REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Add a song
def add_song(song_title, artist, genre, rating):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO songs (song_title, artist, genre, rating)
        VALUES (?, ?, ?, ?)
    """, (song_title, artist, genre, rating))

    conn.commit()
    conn.close()


# View all songs
def get_songs():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM songs")
    songs = cursor.fetchall()

    conn.close()
    return songs


# Get total number of songs
def get_total_songs():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM songs")
    total = cursor.fetchone()[0]

    conn.close()
    return total


# Find most frequent artist
def get_frequent_artist():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT artist, COUNT(*) AS total
        FROM songs
        GROUP BY artist
        ORDER BY total DESC, artist ASC
        LIMIT 1
    """)

    result = cursor.fetchone()
    conn.close()
    return result


# Get genre-wise song count
def get_genre_count():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT genre, COUNT(*)
        FROM songs
        GROUP BY genre
        ORDER BY genre
    """)

    result = cursor.fetchall()
    conn.close()
    return result

def delete_song(song_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM songs WHERE song_id = ?",
        (song_id,)
    )

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    return deleted > 0

def update_song(song_id, song_title, artist, genre, rating):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE songs
        SET song_title = ?, artist = ?, genre = ?, rating = ?
        WHERE song_id = ?
    """, (song_title, artist, genre, rating, song_id))

    conn.commit()
    updated = cursor.rowcount
    conn.close()

    return updated > 0


