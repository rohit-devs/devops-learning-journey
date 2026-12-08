"""
Task 2: Student Grades
A menu-driven program that manages student grades using a dictionary.
Options: add a student, update a grade, print all grades, or quit.
"""

student_grades = {}  # name -> grade


def print_all(records):
    if not records:
        print("No students in the record yet.")
        return
    print("\n--- Student Grades ---")
    for name, grade in records.items():
        print(f"{name}: {grade}")
    print("----------------------\n")


def main():
    while True:
        print("1. Add a new student")
        print("2. Update an existing student's grade")
        print("3. Print all student grades")
        print("4. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if name in student_grades:
                print(f"'{name}' already exists. Use option 2 to update.\n")
            else:
                try:
                    grade = int(input(f"Enter grade for {name} (0-100): "))
                    if 0 <= grade <= 100:
                        student_grades[name] = grade
                        print(f"Added {name} with grade {grade}.\n")
                    else:
                        print("Grade must be between 0 and 100.\n")
                except ValueError:
                    print("Invalid grade. Please enter a number.\n")

        elif choice == "2":
            name = input("Enter student name to update: ").strip()
            if name in student_grades:
                try:
                    grade = int(input(f"Enter new grade for {name}: "))
                    if 0 <= grade <= 100:
                        student_grades[name] = grade
                        print(f"Updated {name}'s grade to {grade}.\n")
                    else:
                        print("Grade must be between 0 and 100.\n")
                except ValueError:
                    print("Invalid grade. Please enter a number.\n")
            else:
                print(f"No student named '{name}' found.\n")

        elif choice == "3":
            print_all(student_grades)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-4.\n")


if __name__ == "__main__":
    main()
