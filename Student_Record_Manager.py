student = []
def add_function(student): 
    num_student = int(input("Enter Number of Student: "))
    for i in range(num_student):
        print(f"----STUDENT DETAILS{i+1}----")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = int(input("Enter Marks: "))
        student_dictionary = {
            "Name" : name,
            "Age" : age,
            "Course" : course,
            "Marks" : marks
        }
        student.append(student_dictionary)
def display_student(student):
    for students in student:
        print("---------------------------")
        print("Name: ",students["Name"])
        print("Age: ",students["Age"])
        print("Course: ",students["Course"])
        print("Marks: ",students["Marks"])
        #print("---------------------------")             
def search_students(student):
    search_student = input("Enter Student Name to Serach: ")
    found = False
    for students in student:
        if(search_student == students["Name"]):
            print("Name: ",students["Name"])
            print("Age: ",students["Age"])
            print("Course: ",students["Course"])
            print("Marks: ",students["Marks"])
            found = True
    if not found:
        print("Student not Found! ")
# add_function(student)
# display_student(student)
# search_students(student)    
while True:
    print("\n=======STUDENT MANAGEMENT MENU=======")
    print("1. Add Student")
    print("2. Display All Student")
    print("3. Search Student")
    print("4. Exit")
    choice = input("Enter Your Choice(1-4):")
    if choice == "1":
        add_function(student)
    elif choice == "2":
        display_student(student)
    elif choice == "3":
        search_students(student)
    elif choice == "4":
        print("Exiting program. GoodBye!")
        break
    else:
        print("Invalid Choice! Please enter a 1,2,3 or 4.")                     

