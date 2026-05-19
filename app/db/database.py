# db/database.py
# This file handles everything related to MySQL database connection
# Database class has 3 methods: run(), one(), all()

import mysql.connector
from mysql.connector import Error

# --- Put your database details here ---
DB_CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "user":     "root",
    "password": "La24@chry",
    # "password": "Somenath@2125",
    "database": "company_db"
}


class Database:

    def __init__(self):
        self.conn = None

    def connect(self):
        try:
            self.conn = mysql.connector.connect(**DB_CONFIG)
            print(f"[DB] Connected to '{DB_CONFIG['database']}'")
        except Error as e:
            print(f"[DB] Connection failed: {e}")
            raise

    def disconnect(self):
        if self.conn and self.conn.is_connected():
            self.conn.close()
            print("[DB] Connection closed")

    # Use this for INSERT, UPDATE, DELETE
    def run(self, query, params=()):
        cursor = self.conn.cursor()
        try:
            print(f"[DB] run  » {query}")
            print(f"[DB] params » {params}")
            cursor.execute(query, params)
            self.conn.commit()
            print(f"[DB] OK - lastrowid = {cursor.lastrowid}")
            return cursor.lastrowid
        except Error as e:
            self.conn.rollback()
            print(f"[DB] Error: {e}")
            raise
        finally:
            cursor.close()

    # Use this for SELECT when you want ONE row
    def one(self, query, params=()):
        cursor = self.conn.cursor(dictionary=True)
        try:
            print(f"[DB] one  » {query}")
            print(f"[DB] params » {params}")
            cursor.execute(query, params)
            row = cursor.fetchone()
            print(f"[DB] one result » {row}")
            return row
        except Error as e:
            print(f"[DB] Error: {e}")
            raise
        finally:
            cursor.close()

    # Use this for SELECT when you want ALL rows
    def all(self, query, params=()):
        cursor = self.conn.cursor(dictionary=True)
        try:
            print(f"[DB] all  » {query}")
            print(f"[DB] params » {params}")
            cursor.execute(query, params)
            rows = cursor.fetchall()
            print(f"[DB] all result » {len(rows)} rows")
            return rows
        except Error as e:
            print(f"[DB] Error: {e}")
            raise
        finally:
            cursor.close()


# FastAPI will call this function to get a DB connection for each request
def get_db():
    db = Database()
    db.connect()
    try:
        yield db
    finally:
        db.disconnect()
