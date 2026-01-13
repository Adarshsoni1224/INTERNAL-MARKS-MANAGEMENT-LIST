STUDENT_FILE = "students.txt"
MARKS_FILE = "internal_marks.txt"
RESULT_FILE = "result.txt"


# 1. Create student list
def create_student_list():
    n = int(input("Enter number of students: "))
    with open(STUDENT_FILE, "w") as f:
        for i in range(n):
            name = input(f"Enter name of student {i+1}: ")
            f.write(name + "\n")
    print("Student list created successfully.")


# 2. Add internal marks I1, I2, I3
def add_internal_marks():
    try:
        with open(STUDENT_FILE, "r") as f:
            students = f.readlines()
    except FileNotFoundError:
        print("Student list not found. Create it first.")
        return

    with open(MARKS_FILE, "w") as f:
        for student in students:
            student = student.strip()
            print(f"\nEnter marks for {student}")
            i1 = int(input("I1: "))
            i2 = int(input("I2: "))
            i3 = int(input("I3: "))

            f.write(f"{student},{i1},{i2},{i3}\n")

    print("Internal marks saved successfully.")
    print("\nCurrent Internal Marks:")

    with open(MARKS_FILE, "r") as f:
        print(f.read())

# Grade allocation
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B+"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"


# 3. Generate result (best 2 of 3)
def generate_result():
    try:
        with open(MARKS_FILE, "r") as f:
            records = f.readlines()
    except FileNotFoundError:
        print("Internal marks file not found.")
        return

    with open(RESULT_FILE, "w") as f:
        f.write("Name,Best1,Best2,Total,Percentage,Grade\n")

        for record in records:
            name, i1, i2, i3 = record.strip().split(",")
            marks = [int(i1), int(i2), int(i3)]
            marks.sort(reverse=True)

            best1, best2 = marks[0], marks[1]
            total = best1 + best2
            percentage = (total / 200) * 100  # assuming each internal is out of 100
            grade = calculate_grade(percentage)

            f.write(f"{name},{best1},{best2},{total},{percentage:.2f},{grade}\n")

    print("Result generated successfully.")
    with open(RESULT_FILE, "r") as f :
        print(f.read())

# Menu-driven program
while True:
    print("\n--- College Internal Marks Management System ---")
    print("1. Create Student List")
    print("2. Add Internal Marks (I1, I2, I3)")
    print("3. Generate Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_student_list()
    elif choice == "2":
        add_internal_marks()
    elif choice == "3":
        generate_result()
    elif choice == "4":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")
