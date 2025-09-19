class Account:
       def __init__(self,account_no,account_bal,security_code):
        self.__account_no=account_no
        self.__account_bal=account_bal
        self.__security_code=security_code

       def setAccNo(self,account_no):
           self.__account_no=account_no 

       def getAccNo(self):
           print(self.__account_no)

       def setAccBal(self,account_bal):
           self.__account_bal=account_bal 

       def getAccBal(self):
           print(self.__account_bal)

       def setSecurityCode(self,security_code):
           self.__security_code= security_code

       def getSecurityCode(self):
           print(self.__security_code)         

acc= Account(12345678, 202500, 5006)
acc.setAccNo(12345678)
acc.getAccNo()
acc.setAccBal(202500)
acc.getAccBal()
acc.setSecurityCode(5006)
acc.getSecurityCode()
    