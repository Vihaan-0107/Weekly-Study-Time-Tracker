# Weekly Study Time Tracker

A menu-driven Python application that helps students record, manage, and analyse their weekly study time.

The project allows users to add study sessions, view saved records, calculate study statistics, and generate charts to understand their study habits.

## Features

- Add study sessions by entering the day, subject, and study duration.
- Store study records in a CSV file.
- View all previously saved study sessions.
- Calculate total study time, average session duration, and longest session.
- Display study time grouped by subject and day.
- Generate a bar chart showing study time by subject.
- Generate a line chart showing daily study time.
- Handle invalid inputs and missing CSV files.

## Technologies Used

- **Python** – Main programming language.
- **NumPy** – Mathematical calculations.
- **Pandas** – Reading and analysing CSV data.
- **Matplotlib** – Creating charts.
- **CSV** – Storing study session records.

## Project Structure

```text
Weekly-Study-Time-Tracker/
│
├── study_tracker.py
├── study_log.csv
├── subject_chart.png
├── day_chart.png
├── README.md
│
└── screenshots/
```

## How to Run

### 1. Install Python

Make sure Python is installed on your computer.

### 2. Install Required Libraries

Open the terminal and run:

```bash
py -m pip install numpy pandas matplotlib
```

### 3. Run the Program

Navigate to the project folder and execute:

```bash
py study_tracker.py
```

## Application Menu

The program provides the following options:

1. Add Study Session
2. View All Sessions
3. Show Study Summary
4. Display Charts
5. Exit

## Sample Data

Each study session contains three fields:

| Field | Description |
|---|---|
| Day | Day number from 1 to 7 |
| Subject | Name of the subject |
| Minutes | Duration of the study session |

## Sample Results

The current sample dataset contains 11 study sessions.

- **Total Study Time:** 570 minutes
- **Average Session Duration:** 51.82 minutes
- **Longest Session:** 90 minutes
- **Highest Study Time by Subject:** Python – 230 minutes
- **Highest Study Time by Day:** Day 4 – 135 minutes

## Learning Outcomes

Through this project, I practised:

- Python functions and conditional statements.
- Loops and user input handling.
- Object-oriented programming using classes.
- CSV file handling.
- Exception handling.
- NumPy and Pandas operations.
- Data visualisation using Matplotlib.

## Author

**Vihaan Parmar**  
B.Tech CSE (AI & ML)  
K.R. Mangalam University

**Roll Number:** 2601730367  
**Section:** C
