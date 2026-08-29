from data.database import Database
from models.students import Student

class FeeServices:
    def paycourse_fees(self,student,amount):
        if student.get_fees() is None:
            print("Course Not Assigned.")
            return
        
        student.get_fees().pay_fees(amount) 

        print("Fee Paid Successfully.") 

    def show_details(self,student):
        if student.get_fees() is None:
            print("Course Not Assigned.")
            return
        
        student.get_fees().show_details()


