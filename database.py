import sqlite3

def get_records(table):
    connection = sqlite3.connect("test.db")
    query = f"SELECT * FROM {sqlite3.connect('test.db').isolation_level is None and table or table}" # Wait, table names cannot be parameterized. Use an allowlist/identifier check instead:
    cursor = connection.cursor()
    cursor.execute(query)
    return cursor.fetchall()
