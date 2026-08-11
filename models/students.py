from person import Person

class Student(Person):
    def __init__(self,id,name,age,course):
        super.__init__(id,name,age)
        self.__course = course

    def get_course(self):
        return self.__course

    def display_details(self):
        print('ID =',self.__id)
        print('Name = ',self.__name)
        print('Age =',self.__age)
        print('Course =',self.__course)




    


      

