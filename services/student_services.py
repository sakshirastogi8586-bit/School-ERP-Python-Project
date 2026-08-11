from data.database import Database

class StudentService:
    def addstudent(self,student):
        Database.add_student(student)

    def removestudent(self,id): 
        student = self.searchstudent(id)
        if student is not None :
            Database.remove_student(student)        

    def searchstudent(self,id):
        for student in Database.get_students():
            if student.get_id() == id:
                return student
        return None 

    def show_display(self):
        for student in Database.get_students():
            student.display_details()
