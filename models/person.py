class Person:
    def __init__(self,id,name,age=0):
        self.__id=id
        self.__name=name
        self.__age=age 

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self,name):
        self.__name = name

    def set_age(self,age):
        if age>0:
            self.__age=age


    