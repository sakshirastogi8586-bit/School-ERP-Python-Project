
from services.student_services import StudentService 
from services.teacher_services import TeacherService
from services.course_services import CourseService
from services.attendance_services import AttendanceService
from services.fee_services import FeeService
from services.result_services import ResultService
from services.report_services import ReportService 


class Menu:
    def main_menu(self):
        while True: 
            print("========== School ERP ========")
            print("1. Students Management")
            print("2. Teacher Management")
            print("3. Attendance")
            print("4. Fees")
            print("5. Results") 
            print("6. Reports")
            print("7. Exits") 

            choice=int(input("Enter Your Choice : "))
            match choice:
                case 1:
                    self.students_menu()
                case 2:
                    self.teacher_menu()
                case 3:
                    self.attendance_menu()
                case 4:
                    self.fees_menu()
                case 5:
                    self.results_menu() 
                case 6:
                    self.reports_menu()
                case 7:
                    print("Thank you For Visit !")
                case _:
                    print("Invalid Choice")
        
    def students_menu(self):
        s = StudentService() 
        while True:
            print("======= Students Management =========")
            print("1. Add Student")
            print("2. Update Student")
            print("3. Remove Student")
            print("4. Search Student")
            print("5. Display") 
            print("6. Back")        
            choice = int(input("Enter Choice: "))

            match choice:
                case 1:
                    s.addstudent()
                case 2:
                    s.updatestudent()
                case 3:
                    s.removestudent()
                case 4:
                    s.searchstudent()
                case 5:
                    s.show_display()
                case 6:
                    break
                case _:
                    print("Invalid Choice") 
    


    def teacher_menu(self): 
        t = TeacherService()
        while True:
            print("======= Teachers Management =========")
            print("1. Add Teacher")
            print("2. Remove Teacher")
            print("3. Search Student")
            print("4. Assign Course")
            print("5. Display")
            print("6. Back")        
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    t.addteacher() 
                case 2:
                    t.removeteacher()
                case 3:
                    t.searchteacher()
                case 4:
                    t.assigncourse()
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
                        c.addcourse() 
                    case 2:
                        c.removecourse()
                    case 3:
                        c.searchcourse()
                    case 4:
                        c.show_display()                        
                    case 5:
                        break
                    case _:
                        print("Invalid Choice") 

    def attendance_menu(self):
        a = AttendanceService()
        while True:
            print("====== Attendance Management =======")
            print("1. Mark Attandance")
            print("2. Attendance Report")
            print("3. Back")
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    a.markattendance()
                case 2:
                    a.attendancereport()
                case 3:
                    break
                case _:
                    print("Invalid Choice")

    def fees_menu(self): 
            f = FeeService()
            while True:
                print("======= Fee Management =========")
                print("1. Pay Fees")
                print("2. Due Fees")
                print("3. Fee Report")
                print("4. Back")        
                choice = int(input("Enter Choice: "))
                match choice:
                    case 1:
                        f.payfees() 
                    case 2:
                        f.duefees()
                    case 3:
                        f.show_display()                   
                    case 4:
                        break
                    case _:
                        print("Invalid Choice") 
    def results_menu(self):
        r = ResultService()
        while True:
            print("===== Results Management ======")
            print("1. Add Marks")
            print("2. Calculate Percentage")
            print("3. Grade")
            print("4. Show Display")
            print("5. Back")
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    r.addmarks()
                case 2:
                    r.calculatepercentage()
                case 3:
                    r.grade()
                case 4:
                    r.showdisplay()
                case 5:
                    break
                case _:
                    print("Invalid Choice")

    def reports_menu(self):
        re = ReportService()
        while True:
            print("===== Reports Management =======")
            print("1. Total Students")
            print("2. Average Attendance")
            print("3. Topper Student")
            print("4. Fee Pending")
            print("5. Show Display")
            print("6. Back")
            choice = int(input("Enter Choice: "))
            match choice:
                case 1:
                    re.totalstudent()
                case 2:
                    re.averageattendance()
                case 3:
                    re.topperstudent()
                case 4:
                    re.feepending()
                case 5:
                    re.showdisplay()
                case 6:
                    break
                case _:
                    print("Invalid Choice") 


