# Grade Book

A grade book built with Python classes: students and courses with methods to add marks, averages turned into grades with a clear table, everything saved as JSON, and unit tests.

**Built for:** Workora Python Development, Task 3 (Student Grade Book with Classes)

![The tool running in a terminal](screenshot.png)

## What it does

- Student and Course classes with methods to add marks and work out averages.
- A grading table that turns an average into a grade, A+ to F.
- Marks outside 0 to 100, text and invalid values are refused with a clear error.
- Saves and loads the whole grade book as readable JSON.
- A class report with course averages and the top student in each course.
- Unit tests with unittest, including edge cases and errors.

## Run it

1. Install Python 3.10 or newer.
2. Show the practice class: `python report.py data/class-bsc-cs-sem3.json`.
3. One report card: `python report.py data/class-bsc-cs-sem3.json --student R07`.
4. Record a mark: `python report.py data/class-bsc-cs-sem3.json --add R07 DB 64`.
5. Run the unit tests: `python -m unittest -v`.
6. Run the checks: `python check.py`.

## How I checked it

- Ran `python check.py` and successfully passed all 13 checks.
- Ran `python -m unittest -v` to verify all seven unit tests.
- Manually tested the class report, an individual student's report card, and adding a mark using the report commands.

## The classes

**Student:** Stores a student's roll number, name and marks. Its methods add marks, calculate the average, find the grade and convert student details into a dictionary.

**Course:** Stores a course code, title and enrolled students. Its methods enrol students, record marks and calculate the course average.

**GradeBook:** Stores all students and courses. Its methods add students and courses, convert the grade book into dictionaries, and save and load the data using JSON.

## Grading table

| Minimum average | Grade | Description |
|---:|:---:|---|
| 90 | A+ | Outstanding |
| 80 | A | Excellent |
| 70 | B | Very good |
| 60 | C | Good |
| 50 | D | Fair |
| 40 | E | Pass |
| 0 | F | Not yet passed |

## Tests

Run all unit tests using `python -m unittest -v`.

- `test_90_is_a_plus`: Checks that an average of 90 receives A+.
- `test_average_of_three`: Checks the average of three subject marks.
- `test_80_is_a`: Checks the A grade boundary.
- `test_70_is_b`: Checks the B grade boundary.
- `test_invalid_mark`: Checks that a mark above 100 raises a ValueError.
- `test_empty_student_average`: Checks that a student without marks returns None.
- `test_course_average`: Checks the average of marks recorded in a course.

## What this project taught me

I learned how to use Python classes and objects to organise students, courses and marks. Working with JSON files and writing unit tests helped me understand data storage and error handling. Testing different cases also improved my debugging and problem-solving skills.

