import sqlite3

class Database:

    def __init__(self):
        self.conn = sqlite3.connect("signals.db")

        self.conn.execute("""

        CREATE TABLE IF NOT EXISTS signals(

            id INTEGER PRIMARY KEY,

            asset TEXT,

            signal TEXT,

            strategy TEXT,

            time TEXT

        )

        """)

    def save(self, signal):

        self.conn.execute("""

        INSERT INTO signals(

            asset,

            signal,

            strategy,

            time

        )

        VALUES(?,?,?,?)

        """,(

            signal["asset"],

            signal["signal"],

            signal["strategy"],

            signal["time"]

        ))

        self.conn.commit()

    def history(self):

        cursor=self.conn.cursor()

        cursor.execute("""

        SELECT * FROM signals

        ORDER BY id DESC

        LIMIT 100

        """)

        return cursor.fetchall()
