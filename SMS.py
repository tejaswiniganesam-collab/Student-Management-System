

print(" Student Management System ".center(50,"="))
students = []

try:
    with open("student.txt","r")as file:
        for line in file:

            data = line.strip().split(",")
            student ={
                "ID" : data[0],
                "Name" : data[1],
                "Branch" : data[2],
                "Age" : int(data[3])
            }
            students.append(student)

except FileNotFoundError:
    pass


while True:

 print("1. Add student")
 print("2. View All Students")
 print("3. Search Student")
 print("4. Delete Student")
 print("5. Exit")

 menu = int(input("Enter Your Choice: "))
 
 if menu == 1:
    student_id = input("Enter student id:")

    found = False

    for student in students:
        if student["ID"] == student_id:
            print("\nStudent ID already exists!\n")
            found = True
            break

    if found:
        print("\nStudent ID already exists!\n")
    else:
       student_name = input("Enter student name:")
       student_branch = input("Enter student branch:")
       student_age = input("Enter student age:")

       print("\nStudent added successfully!\n")

       student = {
         "ID": student_id,
         "Name": student_name,
         "Branch": student_branch,
         "Age": int(student_age)
       }

       students.append(student)

       with open("student.txt","a") as file:
          file.write(f"{student_id},{student_name},{student_branch},{student_age}\n")
    
 elif menu == 2:
    if len(students) == 0:
        print("\n No Student Found!\n")

    else: 
        print("Student List".center(50,"="))

        for student in students:
            print("ID",student["ID"])
            print("Name",student["Name"])
            print("Branch",student["Branch"])
            print("Age",student["Age"])
            print("-" * 20)


 elif menu == 3:

    search_id = input("Enter Student ID to search:")

    found = False

    for student in students:
         if student["ID"] == search_id:
             print("\nStudent Found\n")
             print("ID" ,student["ID"])
             print("Name",student["Name"])
             print("Branch",student["Branch"])
             print("Age",student["Age"])

             found = True
             break
         if found == False:
             print("\nStudent Not Found\n")

 elif menu == 4:

    delete_id = input("Enter Student ID to delete: ")

    found = False
    for student in students:
        if student["ID"] == delete_id:
            students.remove(student)
            print("\nStudent Deleted Successfully!\n")
            found = True
            break 

        if found == False:
            print("Student not found!")

 elif menu == 5:
    print("\nThank You for using Student Management System!\n")
    break



