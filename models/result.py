class Result:
    def __init__(self):
        self.__subject =dict()

    def add_marks(self,marks,subject):
        self.__subject[subject]=marks 

    def percentage(self):
        total = sum(self.__subject.values()) 
        return total/len(self.__subject) 

    def grade(self):
        p=self.percentage()
        if p>90:
            return "Grade A"
        elif p>75:
            return "Grade B"
        elif p>55:
            return"Grade C"
        elif p>40:
            return"Grade D"
        else:
            return"Fail"
        
    def show_detail(self):
        for a,b in self.__subject.items():
            print(a,":",b) 

        print("Total : ", self.percentage())
        print("Grade :", self.grade()) 

        


    
        




        