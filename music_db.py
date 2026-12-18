import sqlite3

#-- Database setup-----
conn = sqlite3.connect(":memory:")

conn.execute("PRAGMA foreign_keys = ON")
conn.row_factory = sqlite3.Row

def create_tables(conn: sqlite3.Connection) -> None:
    conn.execute("""
                 CREATE TABLE artists (
                     id INTEGER PRIMARY KEY,
                     name TEXT NOT NULL
                 )
                 """)
    
    conn.execute("""
                 CREATE TABLE albums (
                     id INTEGER PRIMARY KEY,
                     title TEXT NOT NULL,
                     year INTEGER,
                     artist_id INTEGER,
                     FOREIGN KEY (artist_id) REFERENCES artists(id)
                 )
                 """)
    
def insert_data(conn: sqlite3.Connection) -> None:
    conn.execute("""INSERT INTO artists (name) VALUES (?)""", ("The Beatles",))
    conn.execute("""INSERT INTO artists (name) VALUES (?)""", ("Radiohead",))
    conn.execute("""INSERT INTO artists (name) VALUES (?)""", ("Metallica",))
    
    conn.execute("""INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", ("Abbey Road", 1969,1))
    conn.execute("""INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", ("Revolver", 1966, 1))
    conn.execute("""INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", ("Rubber Soul", 1965, 1))
    conn.execute("""INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", ("The Bends", 1995, 2))
    conn.execute("""INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", ("Pablo Honey", 1993, 2))
    conn.execute("""INSERT INTO albums (title, year, artist_id) VALUES (?, ?, ?)""", ("Master of Puppets", 1986, 3))
    
    conn.commit()  
    
def query_albums(conn: sqlite3.Connection) -> list:
    return conn.execute("""
                        SELECT albums.title, albums.year, artists.name
                        FROM albums
                        JOIN artists ON albums.artist_id = artists.id
                        ORDER BY artists.name, albums.year
                        """).fetchall()
    
    
if __name__ == "__main__":
    create_tables(conn)
    insert_data(conn)
    
    results = query_albums(conn)
    print("Albums by artist:")
    for row in results:
        print(f" {row['name']} - {row['title']} ({row['year']})")
        
    conn.close()
    