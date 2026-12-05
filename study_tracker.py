
import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


FILE = "study_log.csv"

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


# StudySession class
class StudySession:

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes


# Create sample CSV if it does not exist
def create_sample_file():

    if not os.path.exists(FILE):

        sample_data = [
            [1, "Python", 45],
            [1, "Maths", 30],
            [2, "Physics", 60],
            [2, "Python", 40],
            [3, "Maths", 50],
            [3, "Physics", 35],
            [4, "Python", 60],
            [4, "Maths", 45],
            [5, "Physics", 55],
            [5, "Python", 30]
        ]

        with open(FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["day", "subject", "minutes"])
            writer.writerows(sample_data)


# Add a study session
def add_session():

    try:
        day = int(input("Enter day (1-7): "))

        if day < 1 or day > 7:
            print("Invalid day!")
            return

        subject = input("Enter subject: ").strip()

        if subject == "":
            print("Subject cannot be empty!")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be positive!")
            return

        session = StudySession(day, subject, minutes)

        with open(FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                session.day,
                session.subject,
                session.minutes
            ])

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input! Enter numbers correctly.")


# View saved sessions
def view_sessions():

    try:
        df = pd.read_csv(FILE)

        print("\n--- SAVED STUDY SESSIONS ---")

        df["Day"] = df["day"].map(days)
        print(df[["Day", "subject", "minutes"]].to_string(index=False))

    except FileNotFoundError:
        print("Error: Study CSV file not found.")

    except Exception as e:
        print("Error:", e)


# Study time analysis
def show_summary():

    try:
        df = pd.read_csv(FILE)

        # Convert minutes into NumPy array
        minutes = np.array(df["minutes"])

        print("\n--- STUDY SUMMARY ---")

        print("Total study time:", np.sum(minutes), "minutes")

        print("Average study time:",
              round(np.mean(minutes), 2), "minutes")

        print("Longest study session:",
              np.max(minutes), "minutes")

        print("\n--- SUBJECT-WISE TOTAL ---")
        print(df.groupby("subject")["minutes"].sum())

        print("\n--- DAY-WISE TOTAL ---")

        day_summary = df.groupby("day")["minutes"].sum()
        day_summary.index = day_summary.index.map(days)

        print(day_summary)

    except FileNotFoundError:
        print("Error: Study CSV file not found.")

    except Exception as e:
        print("Error:", e)


# Display charts
def display_charts():

    try:
        df = pd.read_csv(FILE)

        # Subject-wise bar chart
        subject_data = df.groupby("subject")["minutes"].sum()

        plt.figure()
        plt.bar(subject_data.index, subject_data.values)
        plt.title("Study Time by Subject")
        plt.xlabel("Subjects")
        plt.ylabel("Minutes")
        plt.tight_layout()
        plt.savefig("subject_chart.png")
        plt.show()

        # Day-wise line chart
        day_data = df.groupby("day")["minutes"].sum()
        day_data = day_data.sort_index()

        plt.figure()
        plt.plot(
            [days[d] for d in day_data.index],
            day_data.values,
            marker="o"
        )

        plt.title("Study Time by Day")
        plt.xlabel("Days")
        plt.ylabel("Minutes")
        plt.tight_layout()
        plt.savefig("day_chart.png")
        plt.show()

        print("Both charts saved successfully!")

    except FileNotFoundError:
        print("Error: Study CSV file not found.")

    except Exception as e:
        print("Error:", e)


# Main menu
def main():

    create_sample_file()

    while True:

        print("\n===== WEEKLY STUDY TIME TRACKER =====")
        print("1. Add Study Session")
        print("2. View Saved Sessions")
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
            display_charts()

        elif choice == "5":
            print("Thank you for using Study Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


main()
