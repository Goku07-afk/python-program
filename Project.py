import csv
import pandas as pd


# Add Task

def add_task():
    task_id = input("Enter Task ID: ")
    task_name = input("Enter Task Name: ")
    due_date = input("Enter Due Date (DD-MM-YYYY): ")
    status = "Pending"

    file = open("tasks.csv", "a", newline="")
    writer = csv.writer(file)
    writer.writerow([task_id, task_name, due_date, status])
    file.close()

    print("Task Added Successfully!\n")



# View Tasks

def view_tasks():
    file = open("tasks.csv", "r")
    reader = csv.reader(file)

    print("\n------ TASK LIST ------")
    for row in reader:
        print(row)

    file.close()
    print()



# Update Task Status

def update_task():

    task_id = input("Enter Task ID to Mark Completed: ")

    rows = []

    file = open("tasks.csv", "r")
    reader = csv.reader(file)

    for row in reader:
        if row[0] == task_id:
            row[3] = "Completed"
        rows.append(row)

    file.close()

    file = open("tasks.csv", "w", newline="")
    writer = csv.writer(file)
    writer.writerows(rows)
    file.close()

    print("Task Updated Successfully!\n")



# Analyze Tasks

def analyze_tasks():
    # Fix: Provide explicit column names since the CSV has no header row
    df = pd.read_csv("tasks.csv", header=None, names=["Task ID", "Task Name", "Due Date", "Status"])

    print("\n------ TASK ANALYSIS ------")
    print("Total Tasks:", len(df))
    print("Completed Tasks:", len(df[df["Status"] == "Completed"]))
    print("Pending Tasks:", len(df[df["Status"] == "Pending"]))
    print()


# Generate Report

def generate_report():

    df = pd.read_csv("tasks.csv")

    print("\n------ TASK REPORT ------")
    print(df)
    print()

    df.to_csv("task_report.csv", index=False)

    print("Report Saved as task_report.csv\n")



# Main Menu

while True:

    print("====================================")
    print(" Personal Task Management System")
    print("====================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Analyze Tasks")
    print("5. Generate Report")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        analyze_tasks()

    elif choice == "5":
        generate_report()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice\n")