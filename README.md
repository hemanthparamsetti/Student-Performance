# Student Performance Analyzer

A beginner-friendly Python project that stores student marks and generates a simple performance report.

## Features
- Add student names and marks for Python, Maths, and English
- Validate marks (0–100)
- Calculate total and average marks
- Show PASS when every subject mark is at least 35
- Find the top student
- Calculate subject-wise class averages
- Store records in a CSV file so they remain available after closing the program

## Requirements
- Python 3.8 or later
- No external libraries required

## How to run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

4. Choose an option from the menu.

## Project structure
```text
student-performance-analyzer/
├── main.py
├── README.md
└── .gitignore
```

The `students.csv` file is created automatically when you add the first student.

## Concepts used
Python functions, loops, conditionals, lists, dictionaries, exception handling, file handling, and CSV data storage.

## Future improvements
- Add a graphical dashboard
- Export reports to PDF
- Use Pandas and Matplotlib for data analysis and visualization
