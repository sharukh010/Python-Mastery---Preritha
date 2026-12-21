ids = [1,2,3,4] 
names = ["Alex","Bob","Charlie","David"] 
marks = [67,75,88,99] 
next_id = 5

options = """Options: 
1. Add a student
2. Search a student
3. Remove a student
4. Display all the students
5. Add Marks
6. Exit"""

while True: 
    print("Student Management System: ")
    print(options)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Adding a student: ")
            name = input("Name: ")
            ids.append(next_id)
            next_id += 1 
            names.append(name)
            marks.append(None)
            print(f"Student with id: {ids[-1]} is added..")
        case 2: 
            print("Searching a student: ")
            student_id = int(input("ID: "))
            if student_id in ids: 
                index = ids.index(student_id)
                print(f"ID: {student_id}")
                print(f"Name: {names[index]}")
                print(f"Marks: {marks[index]}")
            else: 
                print("Student not found..")
        case 3: 
            print("Removing a student: ")
            student_id = int(input("ID: "))
            if student_id in ids: 
                index = ids.index(student_id)
                ids.pop(index)
                names.pop(index)
                marks.pop(index)
                print(f"Student data with ID: {student_id} is deleted..")
            else: 
                print("Student not found..")
        case 4: 
            print("Displaying all the students: ")
            for student_id,name,mark in zip(ids,names,marks): 
                print(f"ID: {student_id}")
                print(f"Name: {name}")
                print(f"Marks: {mark}")
                print("-"*20)
        case 5: 
            print("Adding Marks: ")
            student_id = int(input("ID: "))
            if student_id in ids: 
                index = ids.index(student_id)
                mark = int(input("Marks: "))
                marks[index] = mark 
                print("Marks got updated..")
            else: 
                print("Student Not found..")
        case 6: 
            print("Exiting..")
            break 
        case _: 
            print("Invalid choice, Try again.")
    print("="*30)