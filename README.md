
## Project Overview

This is a simple menu-driven Python application that manages student records (Add, View, Search, Update, Delete). 

All student data is stored in a students.json file so the records are saved
even after the program is closed. The program also generates a summary
report (report.txt) each time it is run.


## Features

- Add new student records
- View all student records
- Search a student by ID
- Update student information
- Delete student records
- Store records in a JSON file
- Automatically create students.json if it does not exist
- Handle invalid user input using exception handling
- Generate a report containing:
  - Total records
  - Records added
  - Records updated
  - Records deleted
  - Timestamp


## How to Run

1. Open the project folder in VS Code.
2. Open Terminal.
3. Run: python main.py

## Folder Structure

StudentRecordManager/
│── main.py
│── student_manager.py
│── students.json
│── report.txt
│── README.md

## Concepts Used

- Python Fundamentals
- Object-Oriented Programming (OOP)
- File Handling
- JSON Handling
- CRUD Operations
- Exception Handling
- datetime Module
