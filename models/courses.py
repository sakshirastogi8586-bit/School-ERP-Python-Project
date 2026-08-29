class Course:
    def __init__(self,id,course_name,duration,fees):
        self._id=id
        self._course_name=course_name 
        self._duration=duration 
        self._fees=fees 

    def get_id(self):
        return self._id

    def get_course_name(self):
        return self._course_name

    def get_duration(self):
        return self._duration

    def set_course_name(self,course_name):
        self._course_name = course_name

    def set_duration(self,duration):
        self._duration = duration

    def get_fees(self):
        return self._fees

    def display_details(self):
            print('ID =',self._id)
            print('Course_Name = ',self._course_name)
            print('Duration =',self._duration)
        
        
     