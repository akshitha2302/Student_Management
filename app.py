import sqlite3

# ---------- Add Student ----------
def add_student():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    name = input("Enter Student Name: ")
    department = input("Enter Department: ")
    year = int(input("Enter Year: "))
    email = input("Enter Email: ")

    cursor.execute("""
        INSERT INTO students(name, department, year, email)
        VALUES (?, ?, ?, ?)
    """, (name, department, year, email))

    conn.commit()
    conn.close()

    print("\nStudent Added Successfully!\n")


# ---------- View Students ----------
def view_students():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n========= Student List =========")

    if len(students) == 0:
        print("No Students Found.")
    else:
        for student in students:
            print("--------------------------------")
            print("ID         :", student[0])
            print("Name       :", student[1])
            print("Department :", student[2])
            print("Year       :", student[3])
            print("Email      :", student[4])

    conn.close()


# ---------- Search ----------
def search_student():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    name = input("Enter Student Name: ")

    cursor.execute("SELECT * FROM students WHERE name LIKE ?",('%'+name+'%',))
    students = cursor.fetchall()

    if len(students)==0:
        print("\nStudent Not Found.\n")
    else:
        for student in students:
            print("--------------------------------")
            print("ID         :", student[0])
            print("Name       :", student[1])
            print("Department :", student[2])
            print("Year       :", student[3])
            print("Email      :", student[4])

    conn.close()


# ---------- Update ----------
def update_student():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    sid = int(input("Enter Student ID: "))

    name = input("New Name: ")
    department = input("New Department: ")
    year = int(input("New Year: "))
    email = input("New Email: ")

    cursor.execute("""
    UPDATE students
    SET name=?, department=?, year=?, email=?
    WHERE id=?
    """,(name,department,year,email,sid))

    conn.commit()
    conn.close()

    print("\nStudent Updated Successfully!\n")


# ---------- Delete ----------
def delete_student():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    sid = int(input("Enter Student ID to Delete: "))

    cursor.execute("DELETE FROM students WHERE id=?",(sid,))

    conn.commit()
    conn.close()

    print("\nStudent Deleted Successfully!\n")


# ---------- Menu ----------
while True:

    print("\n========== Student Management ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice!\n")