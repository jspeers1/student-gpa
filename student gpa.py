# ------------------------------------------------------------
# Name: Jayden Speers
# File Name: student_gpa_check.py
# Description:
#   This app accepts student names and GPAs and determines if
#   each student qualifies for the Dean's List or the Honor Roll.
#   The program continues to process student records until
#   the user enters 'ZZZ' for the last name.
# ------------------------------------------------------------

while True:
    # Ask for the student's last name
    last_name = input("Enter the student's last name (or 'ZZZ' to quit): ")
    if last_name.upper() == "ZZZ":
        print("\nExiting program. Goodbye!")
        break

    # Ask for the student's first name
    first_name = input("Enter the student's first name: ")

    # Ask for the student's GPA
    try:
        gpa = float(input("Enter the student's GPA: "))
    except ValueError:
        print("Invalid input. Please enter a numeric GPA.\n")
        continue

    # Check GPA and print the appropriate message
    if gpa >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List.\n")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll.\n")
    else:
        print(f"{first_name} {last_name} did not qualify for the Dean's List or Honor Roll.\n")
