from data.database import Database

class CourseService:
    def addcourse(self,course):
        Database.add_course(course) 

    def removecourse(self,id):
            course = self.searchcourse(id)
            if course is not None :
                Database.remove_course(course)        
    
    def searchcourse(self,id):
        for course in Database.get_course():
            if course.get_id() == id:
                return course 
        return None 

    def show_display(self):
        for course in Database.get_course():
            course.display_details()
    
