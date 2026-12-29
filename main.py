from datetime import datetime

class Transaction:
    def  __init__(self,amount,transaction_type,note=""):
        self.amount=amount
        self.transaction_type=transaction_type
        self.timestamp=datetime.now()
        self.note=note
                   
    def __str__(self):
        return f"{self.transaction_type} with ${self.amount} at {self.timestamp} \n note: {self.note}"    


class Wallet:
     def __init__(self,owner_name):
         self.owner_name=owner_name
         self.__balance=0.0
         self.__transactions=[]
         
     @property
     def balance(self):   
           return self.__balance
     
     @property
     def transactions(self):   
         return list(self.__transactions) 
     def deposit(self,amount, note=""):
             if amount <= 0:
                 raise ValueError("Amount must be a positive value!!") 
             else:
                 self.__balance+=amount
                 self.note=note
                 self.__transactions.append(Transaction(amount,"DEPOSIT",note)) 
     def withdraw(self,amount, note=""):
                 if amount <= 0:
                     raise ValueError("Amount must be a positive value!!") 
                 elif amount>self.__balance:
                      raise ValueError("Insufficient funds!") 
                 else:
                     self.__balance+=amount
                     self.note=note
                     self.__transactions.append(Transaction(amount,"WITHDRAW",note)) 
     def transfer_to(self,target_wallet, amount, note=""):
             
             if not isinstance(target_wallet,Wallet): 
                 raise ValueError("Target wallet is not valid!") 
             elif self.__balance >= amount:
                 self.withdraw(amount)
                 target_wallet.deposit(amount)
                 self.note=note
                 target_wallet.note=note
                 self.__transactions.append(Transaction(amount,"TRANSFER",note))
             else:
                 raise ValueError("The amount is not valid")
                      
                 
     def get_statement(self):
                 print(f"{self.owner_name} with ${self.__balance} \n Transactions list:") 
                 for t in self.transactions:
                     print(t)   
                 
                 
                 
if __name__ == "__main__":
    w1 = Wallet("Fereshteh") 
    w2 = Wallet("Zainab")
    w1.deposit(200,"add 200 to fereshteh")   
    w1.transfer_to(w2,150)
    w1.get_statement()
    w2.get_statement()            
                
                    