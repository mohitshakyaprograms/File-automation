# File-automation

Two-part project: a Python script that automates file organization and batch renaming, and a student-records database with 12 SQL queries.

## Part 1: File automation (Python)

Python script that automates file organization and batch renaming using `os` and `shutil`.

### What it does

- Sorts files in a folder into subfolders by type (Images, Documents, Videos, Audio, Archives, Code, Others)
- Renames multiple files in one go (`photo_001.jpg`, `photo_002.jpg`, ...)
- Shows a preview of every change and asks before applying it, so nothing moves without your say-so
- Never overwrites a file: if a name already exists in the destination, it adds `_1`, `_2`, and so on

### Before / after

Before:

```
Downloads/
  photo.jpg  report.pdf  song.mp3  notes.txt
```

After organizing:

```
Downloads/
  Images/photo.jpg  Documents/report.pdf  Documents/notes.txt  Audio/song.mp3
```

### How it is organized

The code is split into 3 reusable modules, with a small class for each job:

- `file_automation/common.py` — file-type categories and shared helpers
- `file_automation/organizer.py` — `FileOrganizer`, sorts files into folders
- `file_automation/renamer.py` — `BatchRenamer`, renames files with a prefix
- `file_automation/cli.py` — the menu that ties them together

### Built with

Python 3 (standard library only: `os`, `shutil`). No packages to install.

### How to run

1. Install Python 3
2. Run: `python main.py` (or the old command, `python file_automation.py`, still works)
3. Enter the folder path when asked, then choose 1 to organize or 2 to rename

### What it does NOT do

- It never deletes files.
- It only looks at files directly inside the folder you give it, not subfolders.
- It never moves the script itself.
- Unknown file types go into an `Others` folder instead of being left behind.

## Part 2: Database Query Engine (SQL)

A student-records database in the `database/` folder, written for MySQL:

- `database/schema.sql` — normalised schema (3NF): `departments`, `students`, `courses` and `enrollments` tables linked by foreign keys, with indexes on the columns the queries join and filter on most
- `database/sample_data.sql` — sample data: 4 departments, 9 students, 6 courses, 17 enrollments
- `database/queries.sql` — 12 queries using JOINs, subqueries and aggregation functions: a full marksheet across 3 tables, average marks per course, students above the overall average, top scorer per course and per department, second-highest marks, grade bands with CASE, and more

### How to run

```
mysql -u root -p < database/schema.sql
mysql -u root -p student_records < database/sample_data.sql
mysql -u root -p student_records < database/queries.sql
```

### Example output

Average marks per course (query 4 in `queries.sql`):

```
CS101  Introduction to Programming   3 students   91.00
CS201  Data Structures               3 students   86.00
CS301  Database Systems              3 students   83.67
MA101  Calculus                      5 students   75.20
```

### Indexing note

Queries that look up one course's enrollments were checked with the query planner: without an index the plan was a full table scan (`SCAN enrollments`); after adding `idx_enrollments_course` the planner uses the index instead (`SEARCH enrollments USING INDEX idx_enrollments_course`). In MySQL the same check is done with `EXPLAIN`, watching for full-table scans on the columns you filter and join on. (Plans checked locally on SQLite; the SQL itself is written for MySQL.)
