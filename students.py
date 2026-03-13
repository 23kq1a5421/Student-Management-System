students = {}

def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    marks = input("Enter Marks: ")
    
    students[sid] = {"Name": name, "Marks": marks}
    print("Student Added Successfully\n")

def show_students():
    if len(students) == 0:
        print("No Students Found\n")
    else:
        for sid in students:
            print("ID:", sid, "Name:", students[sid]["Name"], "Marks:", students[sid]["Marks"])
    print()

def search_student():
    sid = input("Enter Student ID: ")
    
    if sid in students:
        print(students[sid])
    else:
        print("Student Not Found")
    print()

def delete_student():
    sid = input("Enter Student ID to delete: ")
    
    if sid in students:
        del students[sid]
        print("Student Deleted")
    else:
        print("Student Not Found")
    print()

while True:
    print("1.Add Student")
    print("2.Show Students")
    print("3.Search Student")
    print("4.Delete Student")
    print("5.Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        show_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        break