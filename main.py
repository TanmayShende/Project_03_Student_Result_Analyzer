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


    while True:

        try:

            math = int(input("Enter Math marks: "))
            science = int(input("Enter Science marks: "))
            english = int(input("Enter English marks: "))

            if (
                0 <= math <= 100
                and
                0 <= science <= 100
                and
                0 <= english <= 100
            ):

                break

            else:

                print("\nMarks must be between 0–100")

        except:

            print("\nEnter numbers only")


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

def view_students():

    print("\nALL STUDENTS\n")

    cursor.execute(
        """
        SELECT * FROM students
        """
    )

    rows = cursor.fetchall()

    print("ID | Name | Math | Science | English")

    for row in rows:

        print(
            f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}"
        )

def result_summary():

    print("\nRESULT SUMMARY\n")

    cursor.execute(
        """
        SELECT name, math, science, english
        FROM students
        """
    )

    rows = cursor.fetchall()

    if not rows:

        print("\nNo students found")

        return

    for row in rows:

        total = row[1] + row[2] + row[3]

        percentage = total / 3

        print(
            f"{row[0]} → {percentage:.2f}%"
        )

def grade_student():

    print("\nGRADE REPORT\n")

    cursor.execute("""
    SELECT name, math, science, english
    FROM students
    """)

    rows = cursor.fetchall()


    if not rows:

        print("\nNo students found")

        return


    for row in rows:

        total = row[1] + row[2] + row[3]

        percentage = total / 3

        if percentage >= 90:

            grade = "A"

        elif percentage >= 75:

            grade = "B"

        elif percentage >= 60:

            grade = "C"

        else:

            grade = "D"

        print(
            f"{row[0]} → {percentage:.2f}% → Grade {grade}"
        )

def topper_report():

    print("\nTOPPER REPORT\n")

    cursor.execute(
        """
        SELECT name, math, science, english
        FROM students
        """
    )

    rows = cursor.fetchall()


    if not rows:

        print("No students found")

        return


    best_name = ""

    best_percentage = 0


    for row in rows:

        percentage = (
            row[1] + row[2] + row[3]
        ) / 3


        if percentage > best_percentage:

            best_percentage = percentage

            best_name = row[0]


    print(
        f"Topper: {best_name}"
    )

    print(
        f"Percentage: {best_percentage:.2f}%"
    )

def main():

    while True:

        print("\nSTUDENT RESULT ANALYZER")

        print("1 - Add Student")
        print("2 - View Students")
        print("3 - Result Summary")
        print("4 - Search Student")
        print("5 - Delete Student")
        print("6 - Grade Report")
        print("7 - Topper Report")
        print("8 - Exit")

        choice = input("\nEnter choice: ")


        if choice == "1":

            add_student()

        elif choice == "2":

            view_students()

        elif choice == "3":

            result_summary()

        elif choice == "4":

            search_student()

        elif choice == "5":

            delete_student()

        elif choice == "6":

            grade_student()

        elif choice == "7":

            topper_report()

        elif choice == "8":

            print("\nGoodbye")

            break

        else:

            print("\nInvalid choice")

def delete_student():

    name = input("\nEnter student name: ")

    cursor.execute(
        """
        DELETE FROM students
        WHERE lower(name)=lower(?)
        """,
        (name,)
    )

    connection.commit()

    if cursor.rowcount:

        print("\nStudent deleted")

    else:

        print("\nStudent not found")

def search_student():

    name = input("\nEnter student name: ")

    cursor.execute(
        """
        SELECT *
        FROM students
        WHERE lower(name)=lower(?)
        """,
        (name,)
    )

    rows = cursor.fetchall()


    if rows:

        for row in rows:

            print(
                f"\n{row[1]} | Math:{row[2]} | Science:{row[3]} | English:{row[4]}"
            )

    else:

        print("\nStudent not found")

main()

connection.close()