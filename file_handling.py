num = int(input("Enter number of students: "))
lis = []
for i in range(num):
    name = input("Enter NAme: ")
    course = input("Enter course: ")
    college  = input("Enter college: ")
    d = {
        "name":name,
        "course":course,
        "college":college
    }
    lis.append(d)
with open("student.txt","a+") as f:
    f.seek(0)
    data = f.read()
    for item in lis:
       if("Name: " + item["name"] + "\n" in data):
        print("Student already exist")
       else:
        f.write("Name: " + item["name"] + "\n")
        f.write("Course: " + item["course"] + "\n")
        f.write("college: " + item["college"] + "\n")
        f.write("\n")       
print("Thank you!")    