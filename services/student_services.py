from data.database import Database

class StudentService:
    def addstudent(self,student):
        Database.add_student(student)
        print("Student Added Successfully.")

    def removestudent(self,id): 
        student = self.searchstudent(id)
        if student is not None :
            Database.remove_student(student)        
            print("Student Removed Successfully.")

    def assign_course(self,student,course):
        student.set_course(course)

    def searchstudent(self,id):
        for student in Database.get_students():
            if student.get_id() == id:
                return student
        return None 

    def show_display(self,stu=None):
        if stu is None:
            for student in Database.get_students():
                student.show_details()
        else:
            stu.show_details()
