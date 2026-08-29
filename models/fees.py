class Fees:
    def __init__(self,totalfees):
        self.totalfees=totalfees
        self.paidfees=0

    def pay_fees(self,amount):
        if self.paidfees==self.totalfees:
            print("There is no pending fees.")
        elif amount>0 and amount<=self.totalfees:
            self.paidfees+=amount
        else:
            print("Amount is invaild")

    def due_fees(self):
        return self.totalfees-self.paidfees

    def add_fees(self,amount):
        self.__total_fee += amount 

    def show_details(self):
        print("Total Fees :",self.totalfees)
        print("Pay Fees :",self.pay_fees())
        print("Due Fees :",self.due_fees())


            