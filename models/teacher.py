from person import Person

class Teacher(Person):
    def __init__(self,id,name,age,subject,salary):
        super.__init__(id,name,age)
        self.__subject=subject 
        self.__salary=salary

    def get_subject(self):
        return self.__subject

    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        self.__salary = salary

    def display_details(self):
        print('ID =',self.__id)
        print('Name = ',self.__name)
        print('Age =',self.__age)
        print('Subject =',self.__subject)
        print('Salary =',self.__salary)
