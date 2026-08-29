from data.database import Database

class TeacherService:
    def addteacher(self,teacher):
        Database.add_teacher(teacher)
        print("Teacher Added  Successfully.")

    def removeteacher(self,id):
        teacher = self.searchteacher(id)
        if teacher is not None :
            Database.remove_teacher(teacher)        
            print("Teacher Removed Successfully.")

    def assign_course(self,teacher,course):
        teacher.set_course(course)

    def searchteacher(self,id):
        for teacher in Database.get_teachers():
            if teacher.get_id() == id:
                return teacher
        return None 

    def show_display(self,teacher=None):
        if teacher is None:
            for t in Database.get_teachers():
                t.show_details()
        else:
            teacher.show_details()

    
    
