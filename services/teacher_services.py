from data.database import Database

class TeacherService:
    def addteacher(self,teacher):
        Database.add_teacher(teacher)

    def removeteacher(self,id):
            teacher = self.searchteacher(id)
            if teacher is not None :
                Database.remove_teacher(teacher)        
    
    def searchteacher(self,id):
        for teacher in Database.get_teacher():
            if teacher.get_id() == id:
                return teacher
        return None 

    def show_display(self):
        for teacher in Database.get_teacher():
            teacher.display_details()

    def show_teacher_salary(self):
        print("new teacher salary")
        print("new print")
    
