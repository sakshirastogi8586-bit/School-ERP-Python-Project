class Course:
    def __init__(self,id,name,duration):
        self.__id=id
        self.__name=name
        self.__duration=duration 

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_duration(self):
        return self.__duration

    def set_name(self,name):
        self.__name = name

    def set_duration(self,duration):
        self.__duration = duration

    def display_details(self):
            print('ID =',self.__id)
            print('Name = ',self.__name)
            print('Duration =',self.__duration)
        
        
     