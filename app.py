import sqlite3

DB_NAME = "academy.db"

# -----------------------
# Database connection
# -----------------------
def get_connection():
    return sqlite3.connect(DB_NAME)

# -----------------------
# Initialize database and seed data
# -----------------------
def init_db():
    with open("schema.sql", "r", encoding="utf-8") as f:
        schema = f.read()
    with get_connection() as conn:
        conn.executescript(schema)
    print("Database initialized.")
    seed_data()

def seed_data():
    with get_connection() as conn:
        # Insert sample students
        conn.executemany(
            "INSERT INTO students (id, full_name, email) VALUES (?, ?, ?)",
            [
                ("101010101", "Ana Gomez", "ana@example.com"),
                ("202020202", "Luis Perez", "luis@example.com"),
                ("303030303", "Maria Rodriguez", "maria@example.com"),
            ],
        )

        # Insert sample plans
        conn.executemany(
            "INSERT INTO plans (name, price) VALUES (?, ?)",
            [
                ("Basic", 20000),
                ("Intermediate", 35000),
                ("Advanced", 50000),
            ],
        )

        # Assign plans to students
        conn.executemany(
            "INSERT INTO student_plans (student_id, plan_id) VALUES (?, ?)",
            [
                ("101010101", 1),
                ("101010101", 2),
                ("202020202", 2),
                ("303030303", 3),
            ],
        )
    print("Seed data loaded successfully.")

# -----------------------
# Student Management
# -----------------------
def add_student():
    student_id = input("National ID: ")
    full_name = input("Full Name: ")
    email = input("Email: ")

    with get_connection() as conn:
        try:
            conn.execute(
                "INSERT INTO students (id, full_name, email) VALUES (?, ?, ?)",
                (student_id, full_name, email)
            )
            print(f"Student {full_name} added successfully.")
        except sqlite3.IntegrityError:
            print("Error: ID or email already exists.")

def list_students():
    with get_connection() as conn:
        students = conn.execute("SELECT * FROM students").fetchall()
    print("Students List:")
    for s in students:
        print(s)

# -----------------------
# Plan Management
# -----------------------
def add_plan():
    name = input("Plan Name: ")
    price = float(input("Price: "))
    with get_connection() as conn:
        conn.execute("INSERT INTO plans (name, price) VALUES (?, ?)", (name, price))
    print(f"Plan {name} added successfully.")

def list_plans():
    with get_connection() as conn:
        plans = conn.execute("SELECT * FROM plans").fetchall()
    print("Plans List:")
    for p in plans:
        print(p)

# -----------------------
# Assign plan to student
# -----------------------
def assign_plan_to_student():
    student_id = input("Student National ID: ")
    list_plans()
    plan_id = int(input("Plan ID to assign: "))
    with get_connection() as conn:
        try:
            conn.execute(
                "INSERT INTO student_plans (student_id, plan_id) VALUES (?, ?)",
                (student_id, plan_id)
            )
            print("Plan assigned to student successfully.")
        except sqlite3.IntegrityError:
            print("Plan already assigned or student/plan does not exist.")

def view_student_plans():
    student_id = input("Student National ID: ")
    with get_connection() as conn:
        plans = conn.execute("""
            SELECT p.id, p.name, p.price
            FROM student_plans sp
            JOIN plans p ON sp.plan_id = p.id
            WHERE sp.student_id = ?
        """, (student_id,)).fetchall()
    print(f"Plans for student {student_id}:")
    for p in plans:
        print(p)

# -----------------------
# Calculate monthly amount
# -----------------------
def calculate_monthly_amount():
    student_id = input("Student National ID: ")
    with get_connection() as conn:
        row = conn.execute("""
            SELECT SUM(p.price) as total
            FROM student_plans sp
            JOIN plans p ON sp.plan_id = p.id
            WHERE sp.student_id = ?
        """, (student_id,)).fetchone()
    print(f"Monthly amount to pay: {row[0] if row[0] else 0}")

# -----------------------
# Main menu
# -----------------------
def main_menu():
    init_db()
    while True:
        print("\n=== Main Menu ===")
        print("1. Add Student")
        print("2. List Students")
        print("3. Add Plan")
        print("4. List Plans")
        print("5. Assign Plan to Student")
        print("6. View Student Plans")
        print("7. Calculate Monthly Amount")
        print("0. Exit")
        choice = input("Option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            list_students()
        elif choice == "3":
            add_plan()
        elif choice == "4":
            list_plans()
        elif choice == "5":
            assign_plan_to_student()
        elif choice == "6":
            view_student_plans()
        elif choice == "7":
            calculate_monthly_amount()
        elif choice == "0":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main_menu()
