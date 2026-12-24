#Report card...
import json as js

main_db={}
def save_data(main_db):
    with open("student.json","w")as file:
        js.dump(main_db,file)
    print("DATA SAVED SUCESSFULLY")

def load_data():
    try:
        with open("student.json","r")as file:
           data=js.load(file)
        return data
    except FileNotFoundError:
        return {}
main_db=load_data()    

def get_vaild_marks(subject):

    while True:
        try :
            mark=int(input(f"ENTER THE MARKS IN {subject}: "))
            if mark<0:
                raise ValueError("NUMBER CAN'T BE NEGATIVE")
            elif mark>100:
                raise ValueError("NUMBER CAN'T BE GREATER THAN 100")
        except ValueError as e:
            print("INVALID MARKS ENTERED!",e)
        else:
            return mark
    
def add_student():
    student_id=input("ENTER STUDENT ID: ").strip()

    if student_id in main_db:
        print("STUDENT ID ALREADY EXIST")
        return

    name=input("ENTER THE NAME OF THE STUDENT: ")
    student_marks={}

    n=int(input("ENTER TOTAL NUMBER OF SUBJECT: "))
    for i in range(n):
        subject=input(f"ENTER THE SUBJECT {i+1}: ")
        subject=subject.upper()

        marks=get_vaild_marks(subject)
        student_marks[subject]=marks
        """marks=int(input(f"ENTER THE MARKS IN {subject}: "))

        if 0<=marks<=100:
            student_marks[subject]=marks
        else:
            print("invalid marks!! ")
            return"""

    main_db[student_id]={
        "NAME":name,
        "MARKS":student_marks
    }
    print("STUDENT ADDED SUCESSFULLY ")
    save_data(main_db)

def view_student():
    if not main_db:
        print("STUDENT RECORD NOT AVAILABLE :")

    for student_id,info in main_db.items():
        print("STUDENT ID ", student_id)
        print("NAME ", info["NAME"])

        for subject,marks in info["MARKS"].items():
            print(subject, ":" ,marks)

def search_student():
    student_id=input("ENTER THE ID OF STUDENT: ")

    if student_id in main_db:
        info=main_db[student_id]
        print("NAME ", info["NAME"])
        print("MARKS ", info["MARKS"])
    else:
        print("STUDENT NOT FOUND!")

def delete_student():
    student_id=input("ENTER THE STUDENT ID TO BE REMOVED: ")

    if student_id in main_db:
        del main_db[student_id]
        print("STUDENT REMOVED SUCESSFULLY")
        save_data(main_db)
    else:
        print("STUDENT NOT FOUND!")

def update_student():
    student_id=input("ENTER THE ID OF STUDENT: ")

    if student_id in main_db:
        info=main_db[student_id]
        print("NAME ", info["NAME"])
        for subject,mrk in info["MARKS"].items():
            print(subject ,":", mrk)

        print("1. UPDATE NAME")
        print("2. UPDATE MARKS")
        
        ch=input("ENTER YOUR CHOICE: ")

        if ch=="1":
           new_name=input("ENTER THE UPDATED NAME: ")
           main_db[student_id]["NAME"]=new_name
           print("DATA UPDATED SUCESSFULLY")
           save_data(main_db)
        elif ch=="2":
           sub=input("ENTER THE SUBJECT TO UPDATE MARKS: ").upper()
           if sub in info["MARKS"]:
               m=int(input("ENTER THE MARKS TO BE UPDATED: "))
               if 0<=m<=100:
                   main_db[student_id]["MARKS"][sub]=m
                   print("DATA UPDATED SUCESSFULLY")
                   save_data(main_db)
           else:
               print("SUBJECT NOT FOUND! ")
        else:
            print("ENTER THE VALID CHOICE ")
    else:
        print("STUDENT NOT FOUND! ")

def calculate_result():
    student_id=input("ENTER THE ID OF STUDENT: ")
    t_mark,maximum=0,0

    if student_id in main_db:
        print("-------------------------")
        print("      REPORT CARD")
        print("-------------------------")
        print("STUDENT ID ", student_id)

        info=main_db[student_id]
        print("NAME ", info["NAME"])

        for subject,mrk in info["MARKS"].items():
            print(subject ,":" ,mrk)
            t_mark=t_mark+mrk
        maximum=len(info["MARKS"])*100
        print(f"TOTAL MARKS {t_mark}/{maximum} ")   
        
        per=(t_mark/maximum)*100 
        print(f"PERCENTAGE SCORED {per}")

        if 90<=per<=100:
            print("GRADE A+")
        elif 80<=per<=89.99:
            print("GRADE A")
        elif 70<=per<=79.99:
            print("GRADE B")
        elif 60<=per<=69.99:
            print("GRADE C")
        elif 40<=per<=59.99:
            print("GRADE D")
        elif 0<=per<=39.99:
            print("GRADE F")
        print("-"*30)
    else:
        print("INVALID NOT FOUND!")

def view_ranking():

    if not main_db:
        print("NO STUDENT RECORDS FOUND")
        return

    ranking = []

    # Collect student details
    for student_id, info in main_db.items():

        name = info["NAME"]
        marks = info["MARKS"]

        total = sum(marks.values())
        maximum = len(marks) * 100

        if maximum == 0:
            percentage = 0
        else:
            percentage = (total / maximum) * 100

        ranking.append((student_id, name, percentage))

    ranking.sort(key=lambda student: student[2], reverse=True)

    print("\n========== STUDENT RANKING ==========")
    print(f"{'RANK':<8}{'ID':<12}{'NAME':<20}{'PERCENTAGE'}")
    print("-" * 55)

    for rank, student in enumerate(ranking, start=1):
        print(f"{rank:<8}{student[0]:<12}{student[1]:<20}{student[2]:.2f}%")

def main():
    while True:
        print("=============================================")
        print("         STUDENT MANAGEMENT SYSTEM")
        print("=============================================")
        print("1. ADD STUDENT")
        print("2. VIEW ALL STUDENT")
        print("3. SEARCH STUDENT")
        print("4. DELETE STUDENT")
        print("5. UPDATE STUDENT")
        print("6. CALCULATE RESULT")
        print("7. VIEW RANKING")
        print("8. EXIT")

        choice=input("ENTER YOUR CHOICE: ")
        if choice=="1":
            add_student()
        elif choice=="2":
            view_student()
        elif choice=="3":
            search_student()
        elif choice=="4":
            delete_student()
        elif choice=="5":
            update_student()
        elif choice=="6":
            calculate_result()
        elif choice=="7":
            view_ranking()
        elif choice=="8":
            print("THANK YOU FOR USING THIS SYSTEM ")
            break
        else:
            print("INVALID CHOICE! ")

main()
