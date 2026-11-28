-- 12 queries over the student records database.
-- Covers multi-table JOINs, subqueries and aggregation functions.
-- Run schema.sql and sample_data.sql first.

USE student_records;

-- Q1. Every student with their department name (JOIN).
SELECT s.student_id, s.first_name, s.last_name, d.dept_name
FROM students s
JOIN departments d ON d.dept_id = s.dept_id
ORDER BY s.student_id;

-- Q2. Full marksheet: student, course and marks (3-table JOIN).
SELECT s.first_name, s.last_name, c.course_code, c.course_name, e.marks
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN courses  c ON c.course_id  = e.course_id
ORDER BY s.last_name, c.course_code;

-- Q3. Students who have not enrolled in any course yet (LEFT JOIN).
SELECT s.first_name, s.last_name
FROM students s
LEFT JOIN enrollments e ON e.student_id = s.student_id
WHERE e.enrollment_id IS NULL;

-- Q4. Average marks per course, highest first (GROUP BY + JOIN).
SELECT c.course_code, c.course_name,
       COUNT(e.student_id) AS students_enrolled,
       ROUND(AVG(e.marks), 2) AS avg_marks
FROM courses c
JOIN enrollments e ON e.course_id = c.course_id
GROUP BY c.course_id, c.course_code, c.course_name
ORDER BY avg_marks DESC;

-- Q5. Courses whose class average is above 80 (GROUP BY + HAVING).
SELECT c.course_code, ROUND(AVG(e.marks), 2) AS avg_marks
FROM courses c
JOIN enrollments e ON e.course_id = c.course_id
GROUP BY c.course_id, c.course_code
HAVING AVG(e.marks) > 80;

-- Q6. How many students each department has (aggregation + JOIN).
SELECT d.dept_name, COUNT(s.student_id) AS total_students
FROM departments d
LEFT JOIN students s ON s.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY total_students DESC;

-- Q7. Students who scored above the overall average (subquery).
SELECT s.first_name, s.last_name, e.marks
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
WHERE e.marks > (SELECT AVG(marks) FROM enrollments)
ORDER BY e.marks DESC;

-- Q8. The highest marks scored in each course (subquery in WHERE).
SELECT c.course_code, s.first_name, s.last_name, e.marks
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN courses  c ON c.course_id  = e.course_id
WHERE e.marks = (
    SELECT MAX(e2.marks)
    FROM enrollments e2
    WHERE e2.course_id = e.course_id
)
ORDER BY c.course_code;

-- Q9. Top-scoring student of each department (JOIN + subquery).
SELECT d.dept_name, s.first_name, s.last_name, MAX(e.marks) AS top_marks
FROM enrollments e
JOIN students s    ON s.student_id = e.student_id
JOIN departments d ON d.dept_id = s.dept_id
GROUP BY d.dept_id, d.dept_name, s.student_id, s.first_name, s.last_name
HAVING MAX(e.marks) = (
    SELECT MAX(e2.marks)
    FROM enrollments e2
    JOIN students s2 ON s2.student_id = e2.student_id
    WHERE s2.dept_id = d.dept_id
)
ORDER BY d.dept_name;

-- Q10. Second-highest marks in the whole database (nested subquery).
SELECT MAX(marks) AS second_highest_marks
FROM enrollments
WHERE marks < (SELECT MAX(marks) FROM enrollments);

-- Q11. Students enrolled in more than 2 courses (GROUP BY + HAVING).
SELECT s.first_name, s.last_name, COUNT(e.course_id) AS course_count
FROM students s
JOIN enrollments e ON e.student_id = s.student_id
GROUP BY s.student_id, s.first_name, s.last_name
HAVING COUNT(e.course_id) > 2
ORDER BY course_count DESC;

-- Q12. Grade bands for every enrollment (CASE expression).
SELECT s.first_name, s.last_name, c.course_code, e.marks,
       CASE
           WHEN e.marks >= 90 THEN 'A'
           WHEN e.marks >= 75 THEN 'B'
           WHEN e.marks >= 60 THEN 'C'
           ELSE 'D'
       END AS grade
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN courses  c ON c.course_id  = e.course_id
ORDER BY e.marks DESC;
