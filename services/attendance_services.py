from data.database import Database
from models.students import Student 

class AttendanceService:
    def mark_present(self,student):
        Database.get_attendance().mark_present(student) 

    def mark_absent(self,student):
        student.get_attendance().mark_absent()

    def show_details(self,student):
        student.get_attendance().show_details()

        
