from models.person import Person

class Teacher(Person):
    def __init__(self,id,name,age,salary):
        super().__init__(id,name,age)
        self.__course=[] 
        self.__salary=salary

    def get_course(self):
        return self.__course
    
    def set_course(self,course):
        self.__course.append(course)

    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        self.__salary = salary

    def show_details(self):
        print('ID =',self._id)
        print('Name = ',self._name)
        print('Age =',self._age)
        print('Salary =',self.__salary) 
        print('Course =' ,end="")
        if len(self.__course)==0:
            print("Course Not Assigned.")
            return 0
        for c in self.__course:
            print(c.get_course_name(),end=",")
        print()
