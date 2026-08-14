class Database:
    __students=[]
    __teachers=[]
    __courses=[] 
    __attendance=[]
    __fee=[]
    __result=[]
    __report=[]

    @classmethod
    def get_students(cls):
        return cls.__students.copy()

    @classmethod
    def get_teachers(cls):
        return cls.__teachers.copy()

    @classmethod
    def get_courses(cls):
        return cls.__courses.copy()

    @classmethod
    def add_student(cls,student):
        cls.__students.append(student)

    @classmethod
    def remove_student(cls,student):
        cls.__students.remove(student)

    @classmethod
    def add_teacher(cls,teacher):
        cls.__teachers.append(teacher)

    @classmethod
    def remove_teacher(cls,teacher):
        cls.__teachers.remove(teacher)

    @classmethod
    def add_course(cls,course):
        cls.__courses.append(course)

    @classmethod
    def remove_course(cls,course):
        cls.__courses.remove(course)

