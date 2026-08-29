
from services.student_services import StudentService 
from services.teacher_services import TeacherService
from services.course_services import CourseService
from services.attendance_services import AttendanceService
from services.fee_services import FeeServices
from services.result_services import ResultServices

from models.students import Student 
from models.teacher import Teacher 
from models.attendance import Attendance
from models.courses import Course
from models.fees import Fees


class Menu:
    def main_menu(self):
        while True: 
            print("========== School ERP ========")
            print("1. Students Management")
            print("2. Teacher Management")
            print("3. Course Management")
            print("4. Attendance")
            print("5. Fees")
            print("6. Results") 
            print("7. Exits") 

            choice=int(input("Enter Your Choice : "))
            match choice:
                case 1:
                    self.students_menu()
                case 2:
                    self.teacher_menu()
                case 3:
                    self.course_menu()
                case 4:
                    self.attendance_menu()
                case 5:
                    self.fees_menu()
                case 6:
                    self.results_menu()                    
                case 7:
                    print("Thank you For Visit !")
                case _:
                    print("Invalid Choice")
        
    def students_menu(self):
        s = StudentService() 
        c = CourseService()
        while True:
            print("======= Students Management =========")
            print("1. Add Student")
            print("2. Remove Student")
            print("3. Assign Course")
            print("4. Search Student")
            print("5. Display") 
            print("6. Back")        
            choice = int(input("Enter Choice: "))

            match choice:
                case 1:
                    print("===== Add Students =======")
                    id = int(input("Enter your ID :"))
                    name = input("Enter your Name :")
                    age = int(input("Enter Your Age :")) 
                    studentt = Student(id,name,age) 
                    s.addstudent(studentt)                    
                case 2:
                    print("===== Remove Students =========")
                    id = int(input("Enter Your ID :"))
                    s.removestudent(id)
                case 3:
                    print("======== Assign Courses ==========")
                    student_ID = int(input("Enter student id :"))
                    course_ID = int(input("Enter course id :"))
                    stu = s.searchstudent(student_ID)
                    coursee = c.searchcourse(course_ID)

                    if stu is not None and coursee is not None:
                        s.assign_course(stu,coursee)
                    else:
                        print("Student or Course not found.")

                case 4:
                    print("==== Search students =======")
                    id = int(input("Enter Your ID :"))
                    stu = s.searchstudent(id)
                    if stu is None:
                        print("This Student Id doesn't exit.")
                    else:
                        s.show_display(stu)
                case 5:
                    print("========= Display ============")
                    s.show_display()
                case 6:
                    break
                case _:
                    print("Invalid Choice") 
    


    def teacher_menu(self): 
        t = TeacherService()
        c = CourseService()

        while True:
            print("======= Teachers Management =========")
            print("1. Add Teacher")
            print("2. Remove Teacher")
            print("3. Assign Course")
            print("4. Search Student")
            print("5. Display")
            print("6. Back")        
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    id = int(input("Enter Your ID :"))
                    name = input("Enter Your Name :")
                    age = int(input("Enter Your Age :"))
                    salary = input("Enter Your Salary :")
                    teacher = Teacher(id,name,age,salary) 
                    t.addteacher(teacher) 
                case 2: 
                    id = int(input("Enter Your ID :"))
                    t.removeteacher(id)
                case 3:
                    teacher_ID = int(input("Enter Teacher id :"))
                    course_ID = int(input("Enter course id :"))
                    teacherr = t.searchteacher(teacher_ID) 
                    coursee = c.searchcourse(course_ID) 

                    if teacherr is not None and coursee is not None:
                        t.assign_course(teacherr,coursee)
                    else:
                        print("Teacher or Course not found.")

                case 4:
                    id = int(input("Enter Your ID :"))
                    teacherr = t.searchteacher(id)
                    if teacherr is None:
                        print("This Teacher ID doesn't exit.")
                    else:
                        t.show_display(teacherr)             
                case 5:
                    t.show_display()
                case 6:
                    break
                case _:
                    print("Invalid Choice") 

    def course_menu(self): 
            c = CourseService()
            while True:
                print("======= Course Management =========")
                print("1. Add Course")
                print("2. Remove Course")
                print("3. Search Course")
                print("4. Display")
                print("5. Back")        
                choice = int(input("Enter Choice: "))
                match choice:
                    case 1:
                        print("===== Add Course ======")
                        id = int(input("Enter Course ID :"))
                        course_name = input("Enter Course Name :")
                        duration = int(input("Enter Duration : "))
                        fees = int(input("Enter Your Fees :"))
                        course = Course(id,course_name,duration,fees) 
                        c.addcourse(course) 
                    case 2:
                        print("====== Remove Course ======")
                        id = int(input("Enter Student ID :"))
                        c.removecourse(id) 
                    case 3:
                        print("====== Search Course =======")
                        id = int(input("Enter Student ID :"))
                        course = c.searchcourse(id)
                        if course is None:
                            print("This Course ID doesn't exist")
                        else:
                            c.show_display(course)   
                    case 4:
                        print("======== Show Display =========")
                        c.show_display()                        
                    case 5:
                        break
                    case _:
                        print("Invalid Choice") 

    def attendance_menu(self):
        a = AttendanceService()
        while True:
            print("====== Attendance Management =======")
            print("1. Mark Present")
            print("2. Mark Absent")
            print("3. Show Details")
            print("4. Back")
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    id = int(input("Enter Your ID :"))
                    attendance = Attendance(id)  
                    a.mark_present(attendance)
                case 2:
                    id = int(input("Enter Your ID :"))
                    attendance = Attendance(id)  
                    a.mark_absent(attendance)
                case 3:
                    a.show_details()
                case 4:
                    break
                case _:
                    print("Invalid Choice")

    def fees_menu(self): 
        f = FeeServices()
        while True:
            print("======= Fee Management =========")
            print("1. Pay Fees")
            print("2. Due Fees")
            print("3. Show Details")
            print("4. Back")        
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    student = input("Enter Your Name :")
                    amount = int(input("Enter Pay Amount :"))
                    fee = Fees(student,amount)
                    f.paycourse_fees(fee) 
                case 2:
                    f.duecourse_fees()                
                case 3:
                    f.show_details()                   
                case 4:
                    break
                case _:
                    print("Invalid Choice") 

    def results_menu(self):
        r = ResultServices()
        while True:
            print("===== Results Management ======")
            print("1. Add Marks")
            print("2. Show Details")
            print("3. Back")
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    r.marks_add()
                case 2:
                    r.show_details()
                case 3:
                    break
                case _:
                    print("Invalid Choice")

    