class Customer:


    def __init__(self,name:str,acc_no:int,ph_no:int):
        self.name = name #public
        self.__acc_no = acc_no  #private
        self._ph_no = ph_no     #protected
        



if  __name__ == "__main__" :
     cus1 = Customer("Sanjay",12345678900987654,6789012345)
     cus1.acc_no = None
     print(cus1._ph_no)
     
