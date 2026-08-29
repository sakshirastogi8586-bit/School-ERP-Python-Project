from models.person import Person
from models.result import Result
from models.fees import Fees
from models.attendance import Attendance 

class Student(Person):
    def __init__(self,id,name,age):
        super().__init__(id,name,age)
        self.__course = [] 
        self.__result = Result()
        self.__fees = None
        self.__attendance = Attendance()

    def get_course(self):
        return self.__course.copy() 

    def set_course(self,course):
        if course in self.__course:
            return
        
        self.__course.append(course) 

        if self.__fees is None:
            self.__fees = Fees(course.get_fees())
        else:
            self.__fees.add_fees(course.get_fees())

    def get_totalfees(self):
        total = 0
        for i in self.course:
            total += i.get_fees()

        return total 

    def get_fees(self):
        return self.__fees

    def get_result(self):
        return self.__result

    def get_attendance(self):
        return self.__attendance

    def show_details(self):
        print('ID =',self._id)
        print('Name = ',self._name)
        print('Age =',self._age)
        print('Course =',end="")
        if len(self.__course)==0:
            print("Course Not Assigned")
            return 0
        for c in self.__course:
            print(c.get_course_name(),end=",")
        print()




    


      

