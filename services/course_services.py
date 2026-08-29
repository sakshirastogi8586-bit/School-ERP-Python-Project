from data.database import Database

class CourseService:
    def addcourse(self,course):
        Database.add_course(course) 

    def removecourse(self,id):
            course = self.searchcourse(id)
            if course is not None :
                Database.remove_course(course)        
    
    def searchcourse(self,id):
        for course in Database.get_courses():
            if course.get_id() == id:
                return course 
        return None 

    def show_display(self,course=None):
        if course is None:
            for course in Database.get_courses():
                course.display_details()
        else:
              course.display_details()
    
