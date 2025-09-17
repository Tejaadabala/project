import csv
import os

FILE = "students.csv"

# Initialize file with headers if not exists
def init_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Roll No", "Name", "Marks1", "Marks2", "Marks3", "Total", "Percentage", "Grade"])

def calculate_result(m1, m2, m3):
    total = m1 + m2 + m3
    percentage = total / 3
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "F"
    return total, percentage, grade

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    m1 = int(input("Enter Marks in Subject 1: "))
    m2 = int(input("Enter Marks in Subject 2: "))
    m3 = int(input("Enter Marks in Subject 3: "))

    total, percentage, grade = calculate_result(m1, m2, m3)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([roll, name, m1, m2, m3, total, percentage, grade])

    print("✅ Student record added successfully!\n")

def view_students():
    if not os.path.exists(FILE):
        print("⚠️ No records found.\n")
        return

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print("\t".join(row))
    print()

def search_student():
    roll = input("Enter Roll No to search: ")
    found = False
    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Roll No"] == roll:
                print("\nStudent Found:")
                print(f"Roll No: {row['Roll No']}")
                print(f"Name: {row['Name']}")
                print(f"Marks: {row['Marks1']}, {row['Marks2']}, {row['Marks3']}")
                print(f"Total: {row['Total']}")
                print(f"Percentage: {row['Percentage']}")
                print(f"Grade: {row['Grade']}\n")
                found = True
                break
    if not found:
        print("⚠️ Student not found!\n")

def update_student():
    roll = input("Enter Roll No to update: ")
    rows = []
    updated = False

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Roll No"] == roll:
                print("Existing record found. Enter new details:")
                name = input(f"Enter Name [{row['Name']}]: ") or row["Name"]
                m1 = int(input(f"Enter Marks1 [{row['Marks1']}]: ") or row["Marks1"])
                m2 = int(input(f"Enter Marks2 [{row['Marks2']}]: ") or row["Marks2"])
                m3 = int(input(f"Enter Marks3 [{row['Marks3']}]: ") or row["Marks3"])
                total, percentage, grade = calculate_result(m1, m2, m3)
                row = {
                    "Roll No": roll,
                    "Name": name,
                    "Marks1": m1,
                    "Marks2": m2,
                    "Marks3": m3,
                    "Total": total,
                    "Percentage": percentage,
                    "Grade": grade
                }
                updated = True
            rows.append(row)

    if updated:
        with open(FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        print("✅ Student record updated successfully!\n")
    else:
        print("⚠️ Student not found.\n")

def delete_student():
    roll = input("Enter Roll No to delete: ")
    rows = []
    deleted = False

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Roll No"] == roll:
                deleted = True
            else:
                rows.append(row)

    if deleted:
        with open(FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys() if rows else ["Roll No", "Name", "Marks1", "Marks2", "Marks3", "Total", "Percentage", "Grade"])
            writer.writeheader()
            if rows:
                writer.writerows(rows)
        print("✅ Student record deleted successfully!\n")
    else:
        print("⚠️ Student not found.\n")

def main():
    init_file()
    while True:
        print("\n--- Student Result Management System ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll No")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
