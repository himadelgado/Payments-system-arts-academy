import sqlite3

DB_NAME = "academy.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Insert sample students
cursor.executemany(
    "INSERT INTO students (id, full_name, email) VALUES (?, ?, ?)",
    [
        ("101010101", "Ana Gomez", "ana@example.com"),
        ("202020202", "Luis Perez", "luis@example.com"),
        ("303030303", "Maria Rodriguez", "maria@example.com"),
    ],
)

# Insert sample plans
cursor.executemany(
    "INSERT INTO plans (name, price) VALUES (?, ?)",
    [
        ("Basic", 20000),
        ("Intermediate", 35000),
        ("Advanced", 50000),
    ],
)

# Assign plans to students
cursor.executemany(
    "INSERT INTO student_plans (student_id, plan_id) VALUES (?, ?)",
    [
        ("101010101", 1),
        ("101010101", 2),
        ("202020202", 2),
        ("303030303", 3),
    ],
)

conn.commit()
conn.close()
print("Database seeded successfully.")
