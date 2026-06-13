print("**Student Result  Management System**")
students=[]
marks=[]
while True:
    print("1.Add student result:")
    print("2.View results")
    print("3.Search student")
    print("4.Calculate Topper")
    print("5.Exit")

    choice=input("Enter your choice")
    if choice=="1":
        print("Student result:")
        student=input("Enter student name:")
        tam=float(input("Enter tamil mark:"))
        eng=float(input("Enter english mark:"))
        py=float(input("Enter python mark:"))
        mat=float(input("Enter maths mark:"))
        total= tam+eng+py+mat
        students.append(student)
        marks.append(total)
        print("Total mark =",total)
    elif choice=="2":
        print("View result:")
        for i in range(len(students)):
            print(i+1".",students[i],"=",marks[i])
    elif choice=="3":
        print("Search student:")
        student=input("Enter student name:")
        if student in students:
            print("Match found!")
        else:
            print("Not found!")
    elif choice=="4":
        top=max(marks)
        index=marks.index(top)
        print("Topper =",students[index])
        print("Mark =",top)
    elif choice=="5":
        print("Thank you!!")
        break
    else:
        print("In-valid syntax")
