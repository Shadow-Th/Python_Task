import json
class Customer():
    def __init__(self, name, branch, ifscode, accno, cust_id, amount, pin, credit_score, bank_db):
        self.name = name
        self.branch = branch
        self.ifscode = ifscode
        self.accno = accno
        self.cust_id = cust_id
        self.__amount = amount
        self.isBlocked = False
        self.isLoAp = False
        self.isLoapp = False
        self.__pin = pin
        self.credit_score = credit_score
        self.bank_db = bank_db
        bank_db[self.cust_id]=self

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        self.__amount = value

    @property
    def pin(self):
        return self.__pin

    def create_account(self):
        print(f"Account created successfully for {self.name} with Account No: {self.accno}")

    def delete_account(self, cust_id, bank_db, pin):
        if cust_id in bank_db:
            if self.accno == bank_db[cust_id].accno:
                for i in range(3):
                    if pin == bank_db[cust_id].pin:
                        break
                    if(pin!= bank_db[cust_id].pin and i==2):
                        pin = input("Invalid PIN. Please re-enter your PIN: ")
                    else:
                        bank_db[cust_id].isBlocked = True
                        print("Transaction blocked due to multiple invalid PIN attempts.")
                        return
                del bank_db[cust_id]
                print(f"Account with Account No: {self.accno} deleted successfully")
            else:
                print("Invalid account number")
                return
        else:
            print("Customer not found")
            return
        
    def credit_a(self, cust_id, accno, amount, Acc_no):
        if cust_id in self.bank_db:
            sender = self.bank_db[cust_id]
            if accno == sender.accno:
                receiver_found = None
                for potential_receiver in self.bank_db.values():
                    if potential_receiver.accno == Acc_no:
                        receiver_found = potential_receiver
                        break
                if receiver_found:
                    if sender.amount >= amount:
                        sender.amount -= amount           
                        receiver_found.amount += amount  
                        print(f"Amount {amount} successfully transferred to {Acc_no}")
                        return
                    else:
                        print("Insufficient balance for transfer")
                else:
                    print("Receiver Account doesn't exist")
            else:
                print("Sender Account number is invalid")
        else:
            print("Sender Customer ID not found")

    def credit(self, cust_id, amount):
        if cust_id in self.bank_db:
            if self.accno == self.bank_db[cust_id].accno:
                self.bank_db[cust_id].amount += amount
                print(f"Amount credited successfully. New balance: {self.bank_db[cust_id].amount}")
                credit_score+=100
                return
            else:
                print("Invalid account number")
        else:
            print("Customer not found")

    def debit(self, cust_id, accno, amount, pin):
        if self.cust_id in self.bank_db:
            if accno == self.bank_db[cust_id].accno:
                for i in range(3):
                    current_pin =  pin
                    if current_pin == self.bank_db[cust_id].pin:
                        break
                    if(current_pin!= self.bank_db[cust_id].pin and i==2):
                        current_pin = input("Invalid PIN. Please re-enter your PIN: ")
                    else:
                        print("Transaction blocked due to multiple invalid PIN attempts.")
                        self.bank_db[cust_id].isBlocked = True
                        return 
                if amount < self.bank_db[cust_id].amount:
                    self.bank_db[cust_id].amount -= amount
                    print(f"Amount debited successfully. New balance: {self.bank_db[cust_id].amount}")
                else:
                    print("Insufficient balance")
            else:
                print("Invalid account number")
    
    def check_balance(self, cust_id, accno, pin):
        if cust_id in self.bank_db:
            if accno == self.bank_db[cust_id].accno:
                for i in range(3):
                    if pin == self.bank_db[cust_id].pin:
                        break
                    if(pin!= self.bank_db[cust_id].pin and i==2):
                        pin = input("Invalid PIN. Please re-enter your PIN: ")
                    else:
                        print("Transaction blocked due to multiple invalid PIN attempts.")
                        return 
                print(f"Current balance: {self.bank_db[cust_id].amount}")

    def apply_loan(self, accno, cust_id):
        if cust_id in self.bank_db:
            if accno == self.bank_db[cust_id].accno:
                if self.bank_db[cust_id].credit_score > 700:
                    self.bank_db[cust_id].isLoap = True
                    self.bank_db[cust_id].isLoapp = False
                    return f"Loan applied for {accno}"
                else:
                    return f"Credit score too low. Can't apply for loan" 
            else:
                print("Invalid Account number")
        else:
            print("Customer do not exist")

class Bankadmin():
    def __init__(self, admin_name, branch, ifscode, bank_db):
        self.admin_name = admin_name
        self.branch = branch
        self.ifscode = ifscode
        self.bank_db = bank_db

    def get_customer(self, cust_id):
        if cust_id in self.bank_db:
            return self.bank_db[cust_id]
        else:
            print("Customer not found")
            return None
        
    def unblock_customer(self, cust_id):
        customer = self.get_customer(cust_id)
        if customer and customer.isBlocked == True:
            customer.isBlocked = False
            print(f"Customer {customer.name} with ID {cust_id} has been unblocked.")
        elif customer and customer.isBlocked == False:
            print(f"Customer {customer.name} with ID {cust_id} is not blocked.")
    
    def remove_customer(self, cust_id):
        if cust_id in self.bank_db:
            del self.bank_db[cust_id]
            print("Customer removed successfully")
        else:
            print("Customer not found")

    def view_all_customers(self):
        if not self.bank_db:
            print("No customers found.")
            return
        for cust_id, customer in self.bank_db.items():
            print(f"Customer ID: {cust_id}, Name: {customer.name}, Account No: {customer.accno}, Balance: {customer.amount}, Credit Score: {customer.credit_score}, Is_blocked: {customer.isBlocked}")

    def search_customer(self, cust_id):
        customer = self.get_customer(cust_id)
        if customer:
            print(f"Customer ID: {customer.cust_id}, Name: {customer.name}, Account No: {customer.accno}, Balance: {customer.amount}")

    def Approve_loan(self, cust_id):
        customer = self.get_customer(cust_id)
        if customer.isLoap == True:
            customer.isLoapp = True
            return f"Customer loan approved"
    
    def save_to_json(self, filename="bank_data.json"):
        data_to_save = {}
        for cust_id, customer in self.bank_db.items():
            data_to_save[cust_id] = {
                "name": customer.name,
                "branch": customer.branch,
                "ifscode": customer.ifscode,
                "accno": customer.accno,
                "amount": customer.amount,
                "isBlocked": customer.isBlocked,
                "isLoAp": customer.isLoAp,
                "isLoapp": customer.isLoapp,
                "credit_score": customer.credit_score}
        
        try:
            with open(filename, "w") as f:
                json.dump(data_to_save, f, indent=4)
            print(f"Successfully saved database to {filename}")
        except Exception as e:
            print(f"An error occurred while saving: {e}")
    
central = {}
cust1 = Customer("Alice", "Downtown", "BNK001", "123456789", "CUST001", 1000, "1111", 1, central)
cust2= Customer("Ali", "town", "BNK002", "09876543", "CUST002", 1000, "1112", 1,  central)
admin = Bankadmin("SuperAdmin", "HeadOffice", "IFSC000", central)
admin.view_all_customers()
cust1.create_account()
cust2.debit("CUST002", "09876543", 200, "1112")
cust1.debit("CUST001", "123456789", 5, "2222")
admin.view_all_customers("CUST001")
admin.unblock_customer()
cust1.apply_loan("123456789", "CUST001")
cust1.check_balance("CUST001","123456789", "1111")
cust1.credit_a("CUST001", "123456789", 100, "09876543")
admin.save_to_json("bank_data.json")









    
