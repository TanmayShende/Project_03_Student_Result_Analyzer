import sqlite3


connection = sqlite3.connect("students.db")

cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS students(

id INTEGER PRIMARY KEY AUTOINCREMENT,

name TEXT,

math INTEGER,

science INTEGER,

english INTEGER

)
""")


connection.commit()


def main():

    print("\nSTUDENT RESULT ANALYZER")

    print("Database Ready")


main()

connection.close()