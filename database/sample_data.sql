-- Sample data for the student records database.
-- Run schema.sql first, then this file, then queries.sql.

USE student_records;

INSERT INTO departments (dept_id, dept_name) VALUES
    (1, 'Computer Science'),
    (2, 'Electronics'),
    (3, 'Mechanical'),
    (4, 'Mathematics');

INSERT INTO students (student_id, first_name, last_name, email, dept_id, enrollment_year) VALUES
    (1, 'Aarav',  'Sharma', 'aarav.sharma@example.com',  1, 2024),
    (2, 'Priya',  'Singh',  'priya.singh@example.com',   1, 2024),
    (3, 'Rohan',  'Verma',  'rohan.verma@example.com',   2, 2023),
    (4, 'Sneha',  'Patel',  'sneha.patel@example.com',   1, 2023),
    (5, 'Arjun',  'Mehta',  'arjun.mehta@example.com',   3, 2024),
    (6, 'Kavya',  'Nair',   'kavya.nair@example.com',    2, 2024),
    (7, 'Vikram', 'Rao',    'vikram.rao@example.com',    4, 2023),
    (8, 'Ananya', 'Iyer',   'ananya.iyer@example.com',   4, 2024),
    (9, 'Rahul',  'Kumar',  'rahul.kumar@example.com',   1, 2025);

INSERT INTO courses (course_id, course_code, course_name, credits, dept_id) VALUES
    (1, 'CS101', 'Introduction to Programming', 4, 1),
    (2, 'CS201', 'Data Structures',             4, 1),
    (3, 'CS301', 'Database Systems',            3, 1),
    (4, 'EC101', 'Digital Circuits',            3, 2),
    (5, 'ME101', 'Thermodynamics',              3, 3),
    (6, 'MA101', 'Calculus',                    4, 4);

INSERT INTO enrollments (student_id, course_id, semester, marks) VALUES
    (1, 1, '2024-odd', 88),
    (1, 2, '2025-even', 92),
    (1, 6, '2024-odd', 74),
    (2, 1, '2024-odd', 95),
    (2, 2, '2025-even', 81),
    (2, 3, '2025-even', 89),
    (3, 4, '2023-odd', 67),
    (3, 6, '2024-odd', 58),
    (4, 1, '2023-odd', 90),
    (4, 2, '2024-even', 85),
    (4, 3, '2024-even', 93),
    (5, 5, '2024-odd', 72),
    (5, 6, '2024-odd', 64),
    (6, 4, '2024-odd', 78),
    (7, 6, '2023-odd', 97),
    (7, 3, '2024-even', 69),
    (8, 6, '2024-odd', 83);
