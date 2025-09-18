-- Drop tables if they exist
DROP TABLE IF EXISTS student_plans;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS plans;

-- Students table
CREATE TABLE students (
    id TEXT PRIMARY KEY,        -- National ID as primary key
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);

-- Plans table
CREATE TABLE plans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
);

-- Many-to-many relationship between students and plans
CREATE TABLE student_plans (
    student_id TEXT,
    plan_id INTEGER,
    PRIMARY KEY (student_id, plan_id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (plan_id) REFERENCES plans(id)
);
