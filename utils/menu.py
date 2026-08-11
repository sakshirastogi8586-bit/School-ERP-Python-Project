
from services.student_services import StudentService

class Menu:
    def students_menu(self):
        s = StudentService()
        while True:
            print("======= Students Management =========")
            print("1. Add Student")
            print("2. Remove Student")
            # print("3. Search Student")
            print("3. Display")
            print("4. Back")        
            choice = int(input("Enter Choice: "))

            match choice:
                case 1:
                    s.addstudent(student)
                case 2:
                    s.removestudent()
                # case 3:
                #     s.searchstudent()
                case 3:
                    s.show_display()
                case 4:
                    break
                case _:
                    print("Invalid Choice") 
    


    # def teacher_menu():
    #     while True:
    #         print("======= Teachers Management =========")
    #         print("1. Add Teacher")
    #         print("2. Remove Teacher")
    #         # print("3. Search Student")
    #         print("3. Display")
    #         print("4. Back")        
    #         choice = int(input("Enter Choice: "))
            

