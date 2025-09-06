import random
class Bank:
    promo_prize = 2_000
    notification_types = "sms", "email"
    def __init__(self, acct_name, amount, contact, mode_of_msg, promo=False):
        acct_numbers = {}
        if promo:
            amount += self.promo_prize
        self.acct_name = acct_name
        self.acct_number = self.generate_acct_number()
        self.contact = contact
        self.acct_balance = amount
        self.notification_type = mode_of_msg
        self.transaction_history = []
        self.frozen = False



    def generate_acct_number(self):
        return random.randint(10000, 99999)
    
    def deposit(self, amount ):
        if self.frozen == True:
            print("account is frozen")
            return False
        elif amount < 0:
            print("deposit amount must be greater than 0")
        else:
            new_balance = amount + self.acct_balance
            return new_balance
        message = f"Deposit successful! ${amount:.2f} deposited. New balance: ${self.balance:.2f}" 


    def withdraw(self,amount):
        if self.frozen == True:
            print("account frozen")
            return False 
        elif amount > self.acct_balance:
            print("insufficient amount")
        else:
            return self.acct_balance - amount        
            
    def transfer(self,amount):
        if amount > self.acct_balance:
            print("insufficient amount to transfer")


    def notification(self, contact, message):
        if self.contact:
            if self.notification_type in self.notification_types:
                if self.notification_type == "email":
                    return f"email to {contact}: {message}"
                elif self.notification_type == "sms":
                    return f"sms sent to {contact}: {message}"
                else:
                    return "not a valid mode of notification"
            else:
                return "not a valid mode"
        return True    
    def details(self):
        return f"Account number: {self.acct_number}\nAccount name: {self.acct_name}\nAccount balancr: {self.acct_balance}"        



Kan = Bank("kaka",20000, True )
Son = Bank("hui", 900, False )
print(Kan.deposit(9000))
print(Kan.details())
print(Kan.withdraw(500))

