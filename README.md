# unversity
# University Scholarship Allocation System

## Project Overview

The University Scholarship Allocation System is a Python-based application designed to evaluate student scholarship applications based on academic performance, attendance, subject-wise marks, and family income.

The system identifies eligible students, ranks them based on predefined rules, and resolves ties fairly.

## Objectives

- Evaluate student scholarship applications.
- Check aggregate marks eligibility.
- Verify minimum subject-wise marks.
- Check attendance percentage.
- Verify annual family income.
- Rank eligible students.
- Resolve ranking ties using predefined rules.

## Eligibility Criteria

| Criteria | Minimum / Maximum Requirement |
|---|---|
| Aggregate Marks | Minimum 75% |
| Subject-wise Marks | Minimum 60% |
| Attendance | Minimum 75% |
| Annual Family Income | Maximum ₹2,50,000 |

## Tie-Breaking Rules

When students have equal aggregate marks, the system follows these rules:

1. Higher lowest subject mark.
2. Higher attendance percentage.
3. Lower annual family income.
4. Application ID in alphabetical order.

## Technologies Used

- Python 3
- Lists and Dictionaries
- Conditional Statements
- Loops
- Functions
- Sorting Algorithms

## Project Structure

```text
University-Scholarship-Allocation/
│
├── scholarship.py
└── README.md
```

## How to Run the Project

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python scholarship.py
```

6. Enter the number of students.
7. Enter each student's details.
8. View the scholarship eligibility results and rankings.

## Expected Output

The system displays:

- Eligible students.
- Ranked scholarship applicants.
- Students who do not satisfy eligibility requirements.
- Final ranking based on tie-breaking rules.

## Advantages

- Reduces manual scholarship evaluation.
- Provides consistent eligibility checking.
- Makes student ranking transparent.
- Handles tie-breaking systematically.
- Saves time and effort.

## Future Enhancements

- Store student records in a database.
- Generate scholarship result reports.
- Develop a web-based application.
- Add an administrator login system.
- Export results to Excel or PDF.

## Conclusion

The University Scholarship Allocation System provides a simple and systematic way to evaluate scholarship applications. It ensures that student eligibility and rankings are determined using predefined academic, attendance, and income criteria.

---

**Project Name:** University Scholarship Allocation System

**Language:** Python 3

**Project Type:** Student Management / Scholarship Allocation
