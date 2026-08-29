from data.database import Database

class ResultServices:
    def marks_add(self,student):
        subject = input("Enter Subject :")
        mark = input("Enter Marks :")
        student.get_result().add_marks(subject,mark)

    def show_details(self,student):
        student.get_result().show_details()
