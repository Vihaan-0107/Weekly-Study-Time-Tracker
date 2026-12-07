import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes
def add_session():
    try:
        day = int(input("Enter day (1-7): "))
        subject = input("Enter subject: ")
        minutes = int(input("Enter minutes: "))
        if day < 1 or day > 7:
            print("Invalid day!")
            return
        if subject == "" or minutes <= 0:
            print("Invalid subject or minutes!")
            return
        session = StudySession(day, subject, minutes)
        with open("study_log.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([session.day, session.subject, session.minutes])
        print("Session added successfully!")
    except ValueError:
        print("Please enter valid numbers!")
    except FileNotFoundError:
        print("CSV file not found!")
def view_sessions():
    try:
        with open("study_log.csv", "r") as file:
            reader = csv.reader(file)
            print("\nDay | Subject | Minutes")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("CSV file not found!")
def show_summary():
    try:
        data = pd.read_csv("study_log.csv")
        minutes = np.array(data["minutes"])
        print("\nTotal Study Time:", np.sum(minutes))
        print("Average Time:", np.mean(minutes))
        print("Longest Session:", np.max(minutes))
        print("\nStudy Time by Subject:")
        print(data.groupby("subject")["minutes"].sum())
        print("\nStudy Time by Day:")
        print(data.groupby("day")["minutes"].sum())
    except FileNotFoundError:
        print("CSV file not found!")
def show_charts():
    try:
        data = pd.read_csv("study_log.csv")
        subject = data.groupby("subject")["minutes"].sum()
        plt.figure()
        subject.plot(kind="bar")
        plt.title("Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Minutes")
        plt.savefig("subject_chart.png")
        plt.show()
        plt.close()
        day = data.groupby("day")["minutes"].sum()
        day = day.reindex(range(1, 8), fill_value=0)
        plt.figure()
        plt.plot(day.index, day.values, marker="o")
        plt.title("Daily Study Time")
        plt.xlabel("Day")
        plt.ylabel("Minutes")
        plt.xticks(range(1, 8))
        plt.savefig("day_chart.png")
        plt.show()
        plt.close()
        print("Both charts saved successfully!")
    except FileNotFoundError:
        print("CSV file not found!")
def main():
    while True:
        print("\n===== WEEKLY STUDY TIME TRACKER =====")
        print("1. Add Study Session")
        print("2. View All Sessions")
        print("3. Show Study Summary")
        print("4. Display Charts")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_charts()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")
main()