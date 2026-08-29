
class Attendance:
    def __init__(self):
        self.present=0
        self.absent=0

    def mark_present(self):
        self.present+=1

    def mark_absent(self):
        self.absent+=1

    def attendance_percentage(self):
        total = self.present + self.absent
        return self.present/total*100

    def show_details(self):
        print("Present",self.present)
        print("Absent",self.absent)
        print("Percentage",self.attendance_percentage()) 

       