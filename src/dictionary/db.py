import sqlite3
from api import meaning
from constants import db_path

def get_last_id_seen (conn) :

    row = conn.execute("SELECT last_id_seen from last_id").fetchone()

    return row[0] if row else 1000 # DETAULT = zero ??

def update_last_seen (new_id, conn):

    query = """
        INSERT INTO last_id (id, last_id_seen) VALUES (1, ?)
        ON CONFLICT(id) DO UPDATE SET last_id_seen = excluded.last_id_seen
        """

    conn.execute(query, (new_id,))

    return

# have to create a meaning function which searches the words meaning on google??
# when calling add data
def add_data (data, conn):

    words = [(word[1], meaning(word[1])) for word in data]

    add = "INSERT OR IGNORE INTO dictionary (word, meaning) VALUES (?, ?)"
    conn.executemany(add, words)

    return

def create_table (conn) :

    create = """CREATE TABLE IF NOT EXISTS dictionary (
        word TEXT UNIQUE,
        meaning TEXT
    ) STRICT;"""

    create_second = """CREATE TABLE IF NOT EXISTS last_id(
        id INTEGER PRIMARY KEY CHECK (id=1),
        last_id_seen INTEGER NOT NULL
    ) STRICT;"""

    conn.execute(create)
    conn.execute(create_second)

    return

# this function is called when users asks to search a word in dictionary

def search_word (word) : #this is where my db is stored 

    conn = sqlite3.connect (db_path)

    search = "SELECT meaning FROM dictionary WHERE word = ?"
    definition = conn.execute(search, (word,)).fetchone()   # why is word wrapped in paranthesis

    conn.close()
    return definition[0] if definition else None