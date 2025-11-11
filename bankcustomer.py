class HDFCBank:
    def __init__(self,user_name,main_bal,pin=1234):
        self.name=user_name
        self.__mainbalance = main_bal
        self.__pin=pin
        self.accountactivestatus=True
        self.__isATMholder=False
        self.__raisecheckbook=False
        self.__Atmcardblock=False
        self.__Accountblock=False

    def __verifypin(self,pin):
        return self.__pin==pin
    def __update_main_bal(self,amount):
        self.__mainbalance-=amount
        print(f"your withdrawn amount is {amount} and  Avalibale balance is ",self.__mainbalance)
    def update_main_baldeposit(self,amount):
        self.__mainbalance+=amount
        print(f"your deposited amount is {amount} and  Avalibale balance is ",self.__mainbalance)
    def __showmainbal(self):
        print(f"this is the main bal : {self.__mainbalance}")
    def __requestATMcard(self):
        self.__isATMholder=True
        return f"atm card approved"
    def __requestcheckbook(self):
        self.__raisecheckbook=True
        return f"check book Approved"
    def __ATMcardfreezing(self):
        self.__Atmcardblock=True
        return f"ATM card is freezed "
    def __accountfreez(self):
        self.__Accountblock=True
        return f"Account is freezed"

    

    def withdraw(self,amount,pin):
        if self.accountactivestatus:
            if self.__verifypin(pin):
                if amount>self.__mainbalance:
                    print("insufficient balance")
                else:
                    self.__update_main_bal(amount)
            else:
                print("incorrect pin")    


    def deposit(self,amount,pin):
         if self.accountactivestatus:
            if self.__verifypin(pin):
                self.__update_main_baldeposit(amount)
            else:
                print("incorrect pin")
        
   
    def checkbalance(self,pin):
         if self.accountactivestatus:
            if self.__verifypin(pin):
                self.__showmainbal()
        

    

    # def ministatement(self):
    #     pass

    def requestATM(self):
        print(self.__requestATMcard())

    def requestcheckbook(self):
        print(self.__requestcheckbook())
        
    def ATMfreezing(self):
       print(self.__ATMcardfreezing())

    def Accountfreezing(self):
        print(self.__accountfreez())

class Savingaccount(HDFCBank):

    def __init__(self,name,balance):
       self.loanlimit=400000 #instance var of savacc
       super().__init__(name,balance)

    def personalloan(self,amount):
        if amount>self.loanlimit:
            print("you are exceed your loan limit")
        else:
            print("congratulations your loan Approved, money will credit your bank acount soon")
        
class BussinessAccount(HDFCBank):
    def __init__(self,name,balance):
        super().__init__(name,balance)
        self.loanlimitbusiness=200000
    def bussinessloans(self,amount):
        if amount>self.loanlimitbusiness:
            print("you are exceed your loan limit")
        else:
            print("congratulations your loan Approved, money will credit your bank acount soon")


saccount=Savingaccount("shivasai",100000)
bussiness=BussinessAccount("sai",100000)
amount = int(input("enter the amount : "))
pin =  int(input("enter the pin : "))
saccount.withdraw(amount,pin)
saccount.deposit(amount,pin)
saccount.checkbalance(pin)
saccount.requestATM()
saccount.requestcheckbook()
saccount.ATMfreezing()
saccount.Accountfreezing()
saccount.personalloan(amount)
bussiness.bussinessloans(amount)