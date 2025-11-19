2import mysql.connector
from tabulate import tabulate

# ------------------- DATABASE CONNECTION -------------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1",
    database="student_db"
)
cur = con.cursor()


# ------------------- ADD STUDENT -------------------
def add_student():
    roll = int(input("Enter Roll Number: "))

    cur.execute("SELECT * FROM students WHERE roll_no=%s", (roll,))
    if cur.fetchone():
        print("\n❌ Roll number already exists. Try another.\n")
        return

    name = input("Enter Name: ")
    cls = input("Enter Class/Section: ")

    cur.execute("INSERT INTO students (roll_no, name, class) VALUES (%s, %s, %s)",
                (roll, name, cls))
    con.commit()

    print("\nEnter subject marks below:")
    English = int(input("English: "))
    CHE = int(input("CHE: "))
    CPS = int(input("CPS: "))
    MATHS = int(input("MATHS: "))
    EEE = int(input("EEE: "))
    ADM = int(input("ADM: "))

    Total = English + CHE + CPS + MATHS + EEE + ADM

    cur.execute("""
        INSERT INTO marks (roll_no, English, CHE, CPS, MATHS, EEE, ADM, Total)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (roll, English, CHE, CPS, MATHS, EEE, ADM, Total))

    con.commit()

    print("\n✔ Student Added Successfully!\n")


# ------------------- DISPLAY ALL STUDENTS -------------------
def display_all():
    query = """
        SELECT 
            students.roll_no, 
            students.name, 
            students.class,
            marks.English,
            marks.CHE,
            marks.CPS,
            marks.MATHS,
            marks.EEE,
            marks.ADM,
            marks.Total
        FROM students
        INNER JOIN marks ON students.roll_no = marks.roll_no
        ORDER BY students.roll_no;
    """

    cur.execute(query)
    data = cur.fetchall()

    if not data:
        print("\nNo records found.\n")
        return

    print("\n==================== ALL STUDENT MARKS ====================")
    print(tabulate(
        data,
        headers=["Roll No", "Name", "Class", "English", "CHE", "CPS", "MATHS", "EEE", "ADM", "Total"],
        tablefmt="fancy_grid"
    ))
    print("===========================================================\n")


# ------------------- SEARCH STUDENT -------------------
def search_student():
    r = int(input("Enter Roll Number: "))

    query = """
        SELECT 
            students.roll_no, 
            students.name, 
            students.class,
            marks.English,
            marks.CHE,
            marks.CPS,
            marks.MATHS,
            marks.EEE,
            marks.ADM,
            marks.Total
        FROM students
        INNER JOIN marks ON students.roll_no = marks.roll_no
        WHERE students.roll_no = %s
    """

    cur.execute(query, (r,))
    stu = cur.fetchone()

    if not stu:
        print("\nStudent not found.\n")
        return

    print("\n================ STUDENT DETAILS ================")
    print(tabulate(
        [stu],
        headers=["Roll No", "Name", "Class", "English", "CHE", "CPS", "MATHS", "EEE", "ADM", "Total"],
        tablefmt="fancy_grid"
    ))
    print("=================================================\n")


# ------------------- UPDATE SUBJECT MARKS -------------------
def update_marks():
    roll = int(input("Enter Roll Number: "))

    cur.execute("SELECT * FROM students WHERE roll_no=%s", (roll,))
    if not cur.fetchone():
        print("\nStudent not found.\n")
        return

    print("\nEnter new marks (leave blank to skip):")

    subjects = ["English", "CHE", "CPS", "MATHS", "EEE", "ADM"]
    new_values = {}

    for sub in subjects:
        val = input(f"{sub}: ")
        if val.strip() != "":
            new_values[sub] = int(val)

    # Update each subject individually
    for sub, val in new_values.items():
        cur.execute(f"UPDATE marks SET {sub}=%s WHERE roll_no=%s", (val, roll))

    # Recalculate total
    cur.execute("""
        UPDATE marks
        SET Total = English + CHE + CPS + MATHS + EEE + ADM
        WHERE roll_no = %s
    """, (roll,))

    con.commit()

    print("\n✔ Marks updated successfully!\n")


# ------------------- DELETE STUDENT -------------------
def delete_student():
    roll = int(input("Enter Roll Number to delete: "))
    
    cur.execute("DELETE FROM marks WHERE roll_no=%s", (roll,))
    cur.execute("DELETE FROM students WHERE roll_no=%s", (roll,))
    con.commit()

    print("\n✔ Student record deleted.\n")


# ------------------- MAIN MENU -------------------
while True:
    print("\n====== STUDENT MARK RECORD SYSTEM ======")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        add_student()
    elif ch == 2:
        display_all()
    elif ch == 3:
        search_student()
    elif ch == 4:
        update_marks()
    elif ch == 5:
        delete_student()
    elif ch == 6:
        break
    else:
        print("Invalid option. Try again.")
