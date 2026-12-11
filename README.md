# Student Result System

A simple Python project that manages student results using Object-Oriented Programming.

## Features

- `Student` class with name and marks
- Constructor (`__init__`) to initialize values
- Method to calculate grade
- Invalid marks handling (marks must be between 0 and 100)
- Stores multiple students in a list and displays each result

## Grading Rules

| Marks | Grade |
|---|---|
| 90 - 100 | A |
| 75 - 89 | B |
| 50 - 74 | C |
| Below 50 | Needs improvement |

## Concepts Used

Class, object, constructor, method, conditionals, list, exception handling

## How to Run

```bash
python student_result.py
```

## Sample Output

```
Error: Invalid marks for Ravi: 150

--- Student Results ---
Name: Arun | Marks: 92 | Grade: A
Name: Priya | Marks: 78 | Grade: B
Name: Karthik | Marks: 55 | Grade: C
Name: Divya | Marks: 40 | Grade: Needs improvement
