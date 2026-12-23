num = int(input("Enter Number of Students:"))
l2 = []
for i in range(num):
    print(f"Enter Students Details{i+1}:")
    name = input("Enter Name:")
    age = int(input("Enter Age:"))
    roll = int(input("Enter Roll Number:"))
    college = input("Enter College Name:")
    d = {
    "Name" : name,
    "Age" : age,
    "Rollno" : roll,
    "College" : college
    }
    l2.append(d)
    all_average = []
for student in l2:
    print(f"Enter Marks {student['Name']}:")
    l1 = []
    m1 = int(input("Enter Marks1:"))
    l1.append(m1)
    m2 = int(input("Enter Marks2:"))
    l1.append(m2)
    m3 = int(input("Enter Marks3:"))
    l1.append(m3)
    m4 = int(input("Enter Marks4:"))
    l1.append(m4)
    m5 = int(input("Enter Marks5:"))
    l1.append(m5)
    student["Marks"] = l1
    total = sum(l1)
    avg = total/5
    student["Avg"] = avg
    all_average.append(avg)
    print("Highest = ",max(l1))
    print("Lowest = ",min(l1))
    if(m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35):
        print("RESULT = PASS")
    else:
        print("RESULT = FAIL")
    print("Student Name = ",student["Name"].upper())
    print("Name Length = ",len(student["Name"]))
    print("First Three Character of Name are = ",student["Name"][:3]) 
    print("Age = ",student["Age"])
    print("RollNumber = ",student["Rollno"])      
    print("All Five Subjects Marks = ",l1) 
    print("Total = ",total)
    print("Average = ",avg)
print("All Student Names: ",[s["Name"] for s in l2])
print("Total Number of Students: ",num)
# all_average = []
#all_average.append(avg)
print("Highest Average = ",max(all_average))
print("Class Average = ",sum(all_average)/len(all_average))
print("Names of student who passed are : ")
for student in l2:
    if min(student["Marks"]) >= 35:
        print(student["Name"])
print("Names of student who failed are : ") 
for student in l2:
    if min(student["Marks"]) < 35:
        print(student["Name"])    
ages = set()
for a in l2:
    ages.add(a["Age"])  
print("Unique ages are : ",ages)     
t1 = ("Science","Maths","Social","English","Hindi")
print("Subjects Name are : ",t1)
print("Length of tuple = ",len(t1))
search = input("Enter student name to search: ")
found = False
for student in l2:
    if student["Name"].lower() == search.lower():
        print("\n-----Student Information------")
        print("Name = ",student["Name"])
        print("Age = ",student["Age"])
        print("Roll Number = ",student["Rollno"])
        print("College = ",student["College"])
        print("Marks = ",student["Marks"])
        print("Average = ",student["Avg"])
        found = True
if not found:
    print("Student not Found!") 
print("----Final Report-----")
print("Total Students : ",num)
print("Class Average : ",sum(all_average)/len(all_average))
print("Highest-Performing Student = ",max(all_average))
topper = max(l2, key=lambda s: s["Avg"])
print("Highest-Performing Student = ",topper["Name"])
passed_count = sum(1 for s in l2 if min(s["Marks"]) >= 35)
print("Number of passed student = ",passed_count)
failed_count = sum(1 for s in l2 if min(s["Marks"]) < 35)
print("Number of failed student = ",failed_count)



