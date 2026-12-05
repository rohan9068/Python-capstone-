
import matplotlib.pyplot as plt

# Sample study sessions
sessions = [
    {"day": 1, "subject": "Python", "minutes": 45},
    {"day": 1, "subject": "Maths", "minutes": 30},
    {"day": 2, "subject": "Physics", "minutes": 60},
    {"day": 2, "subject": "Python", "minutes": 40},
    {"day": 3, "subject": "Maths", "minutes": 50},
    {"day": 3, "subject": "Physics", "minutes": 35},
    {"day": 4, "subject": "Python", "minutes": 60},
    {"day": 4, "subject": "Maths", "minutes": 45},
    {"day": 5, "subject": "Physics", "minutes": 55},
    {"day": 5, "subject": "Python", "minutes": 30}
]

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


# Add a new study session
def add_session():
    day = int(input("Enter day (1-7): "))

    if day < 1 or day > 7:
        print("Invalid day!")
        return

    subject = input("Enter subject: ").strip()

    if subject == "":
        print("Subject cannot be empty!")
        return

    minutes = int(input("Enter study minutes: "))

    if minutes <= 0:
        print("Minutes must be positive!")
        return

    sessions.append({
        "day": day,
        "subject": subject,
        "minutes": minutes
    })

    print("Session added successfully!")


# View all study sessions
def view_sessions():
    print("\n--- SAVED STUDY SESSIONS ---")

    for i, session in enumerate(sessions, start=1):
        print(i, days[session["day"]],
              session["subject"],
              session["minutes"], "minutes")


# Show study summary
def show_summary():
    total = 0
    subject_totals = {}

    for session in sessions:
        total += session["minutes"]

        subject = session["subject"]

        if subject in subject_totals:
            subject_totals[subject] += session["minutes"]
        else:
            subject_totals[subject] = session["minutes"]

    print("\n--- STUDY SUMMARY ---")
    print("Total study time:", total, "minutes")
    print("Total hours:", round(total / 60, 2))

    print("\nSubject-wise study time:")

    for subject, minutes in subject_totals.items():
        print(subject, ":", minutes, "minutes")


# Display charts
def display_charts():
    subject_totals = {}
    day_totals = {}

    for session in sessions:
        subject = session["subject"]
        day = days[session["day"]]
        minutes = session["minutes"]

        subject_totals[subject] = subject_totals.get(subject, 0) + minutes
        day_totals[day] = day_totals.get(day, 0) + minutes

    # Subject-wise chart
    plt.figure()
    plt.bar(subject_totals.keys(), subject_totals.values())
    plt.title("Study Time by Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Minutes")
    plt.show()

    # Day-wise chart
    plt.figure()
    plt.bar(day_totals.keys(), day_totals.values())
    plt.title("Study Time by Day")
    plt.xlabel("Days")
    plt.ylabel("Minutes")
    plt.show()


# Main menu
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
