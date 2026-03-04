CREATE TABLE IF NOT EXISTS student_information (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    department TEXT NOT NULL,
    faculty TEXT NOT NULL,
    matric_number TEXT NOT NULL UNIQUE
);