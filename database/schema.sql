-- Student Records Database - schema
--
-- A normalised schema (third normal form): every fact is stored in
-- exactly one place. Students and courses are never repeated inside
-- enrollments; enrollments only hold the keys of the two, plus the
-- marks scored in that course.
--
-- Written for MySQL. To try it in SQLite instead, drop the first two
-- lines and remove AUTO_INCREMENT from the id columns.

CREATE DATABASE IF NOT EXISTS student_records;
USE student_records;

CREATE TABLE departments (
    dept_id   INT PRIMARY KEY AUTO_INCREMENT,
    dept_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE students (
    student_id      INT PRIMARY KEY AUTO_INCREMENT,
    first_name      VARCHAR(50)  NOT NULL,
    last_name       VARCHAR(50)  NOT NULL,
    email           VARCHAR(120) NOT NULL UNIQUE,
    dept_id         INT NOT NULL,
    enrollment_year INT NOT NULL,
    FOREIGN KEY (dept_id) REFERENCES departments (dept_id)
);

CREATE TABLE courses (
    course_id   INT PRIMARY KEY AUTO_INCREMENT,
    course_code VARCHAR(20)  NOT NULL UNIQUE,
    course_name VARCHAR(120) NOT NULL,
    credits     INT NOT NULL,
    dept_id     INT NOT NULL,
    FOREIGN KEY (dept_id) REFERENCES departments (dept_id)
);

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id    INT NOT NULL,
    course_id     INT NOT NULL,
    semester      VARCHAR(20) NOT NULL,
    marks         INT,
    FOREIGN KEY (student_id) REFERENCES students (student_id),
    FOREIGN KEY (course_id)  REFERENCES courses (course_id),
    UNIQUE (student_id, course_id, semester)
);

-- Indexes for the lookups the queries do most often: finding one
-- student's enrollments, one course's enrollments, and the students
-- of a department. Without these, those queries scan the whole table.
CREATE INDEX idx_enrollments_student ON enrollments (student_id);
CREATE INDEX idx_enrollments_course  ON enrollments (course_id);
CREATE INDEX idx_students_dept       ON students (dept_id);
