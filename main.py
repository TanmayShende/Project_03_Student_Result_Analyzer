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


def add_student():

    name = input("\nEnter name: ")

    math = int(input("Enter Math marks: "))

    science = int(input("Enter Science marks: "))

    english = int(input("Enter English marks: "))


    cursor.execute(
        """
        INSERT INTO students
        (name, math, science, english)

        VALUES (?, ?, ?, ?)
        """,
        (name, math, science, english)
    )

    connection.commit()

    print("\nStudent added")


def main():
    cursor.execute("SELECT * FROM students")

    print(cursor.fetchall())


main()

connection.close()