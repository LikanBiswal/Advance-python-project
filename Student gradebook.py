students = {}

def add_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student already exists!\n")
        return

    name = input("Enter Student Name: ")


    marks = []
    for i in range(1, 4):
        mark = float(input(f"Enter marks for subject {i}: "))
        marks.append(mark)

    total = sum(marks)
    average = total / len(marks)


    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"


    students[student_id] = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    print("Student added successfully!\n")


def display_students():
    if not students:
        print("No student records found!\n")
        return

    print("\n--- Student Gradebook ---")
    print(f"{'ID':<10}{'Name':<15}{'Marks':<20}{'Total':<10}{'Average':<10}{'Grade':<5}")
    print("-"*70)

    for sid, info in students.items():
        marks_str = ', '.join(str(m) for m in info['marks'])
        print(f"{sid:<10}{info['name']:<15}{marks_str:<20}{info['total']:<10}{info['average']:<10.2f}{info['grade']:<5}")

def search_student():
    sid = input("Enter Student ID to search: ")
    if sid in students:
        info = students[sid]
        print(f"\nStudent Name: {info['name']}")
        print(f"Marks: {info['marks']}")
        print(f"Total: {info['total']}")
        print(f"Average: {info['average']:.2f}")
        print(f"Grade: {info['grade']}")
    else:
        print("Student not found!\n")

while True:
    print("\n===== STUDENT GRADEBOOK =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        print("Exiting Gradebook. Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")