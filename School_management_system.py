print("welcome to school manangement system")

student={}
while True:
    print("\n1.add student ")
    print("2.search student ")
    print("3.update student")
    print("4.delete student")
    print("5.show all students")
    print("6.exit")
    
    n=int(input())
    match n:
        case 1:
            name=input("enter name of student")
            roll_num=input("enter roll number of student")
            student[roll_num]=name
            print("successfully added the student")
        case 2:
            print("enter student roll number to search")
            roll_num=input()
            if roll_num in student:
                print("student found",student[roll_num])
            else:
                print("student does not exsists")
        case 3:
            print("enter the roll number to update")
            roll_num=input("enter roll number")
            if roll_num in student:
                new_name=input("enter new name")
                student[roll_num]=new_name
                print("student record upadted successfully")
            else:
                print("student not found")
        case 4:
            print("enter the roll number to delete")
            roll_num=input("enter roll number")
            if roll_num in student:
                del student[roll_num]
                print("student deleted successfully ")
            else:
                print("student not found")
        case 5:
            if len(student)==0:
                print("no students to display")
            else:
                print("all student reocrds in dictionary are:")
                for i,v in student.items():
                    print(i,v)
        case 6:
            print("thank you")
            exit()
