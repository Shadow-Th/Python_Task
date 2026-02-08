import json, os
FILE_NAME = "bank_data.json"

class Customer():
    def __init__(self, name, branch, ifscode, accno, cust_id, amount, pin, credit_score, bank_db):
        self.name = name
        self.branch = branch
        self.ifscode = ifscode
        self.accno = accno
        self.cust_id = cust_id
        self.__amount = amount
        self.__pin = pin
        self.credit_score = credit_score
        self.bank_db = bank_db
        self.isBlocked = False
        self.loan_status = "None" 
        self.transactions = [] 
        bank_db[self.cust_id] = self

    @property
    def amount(self): 
        return self.__amount

    @amount.setter
    def amount(self, value): 
        self.__amount = value

    def to_dict(self):
        return {
            "name": self.name,
            "branch": self.branch,
            "ifscode": self.ifscode,
            "accno": self.accno,
            "cust_id": self.cust_id,
            "amount": self.__amount,
            "pin": self.__pin,
            "credit_score": self.credit_score,
            "loan_status": self.loan_status,
            "transactions": self.transactions
        }

    def update_pin(self, old_pin, new_pin):
        if self.__pin == old_pin:
            self.__pin = new_pin
            print("PIN updated successfully.")
        else:
            print("Old PIN incorrect.")

    def _log_transaction(self, t_type, amount, detail=""):
        self.transactions.append({"type": t_type, "amount": amount, "detail": detail})

    def credit_self(self, amount):
        self.amount += amount
        self._log_transaction("Self-Credit", amount, "Deposit")
        print(f"Deposited ${amount}. New Balance: ${self.amount}")

    def credit_other(self, amount, target_accno):
        receiver = next((c for c in self.bank_db.values() if c.accno == target_accno), None)
        if receiver and self.amount >= amount:
            self.amount -= amount
            receiver.amount += amount
            self._log_transaction("Transfer Sent", amount, f"To: {target_accno}")
            receiver._log_transaction("Transfer Received", amount, f"From: {self.accno}")
            print("Transfer Successful.")
        else:
            print("Transfer Failed.")

    def apply_loan(self):
        if self.credit_score > 700:
            self.loan_status = "Requested"
            print("Loan application submitted for review.")
        else:
            print("Credit score too low for loan application.")

class Bankadmin():
    def __init__(self, admin_name, bank_db):
        self.admin_name = admin_name
        self.bank_db = bank_db

    def search_customer(self, query):
        found = [c for c in self.bank_db.values() if query in c.name or query == c.cust_id]
        for c in found:
            print(f"Found: {c.name} | ID: {c.cust_id} | Acc: {c.accno}")

    def approve_loan(self, cust_id):
        customer = self.bank_db.get(cust_id)
        if customer and customer.loan_status == "Requested":
            customer.loan_status = "Approved"
            customer.amount += 5000 
            customer._log_transaction("Loan Approved", 5000, "Bank Credit")
            print(f"Loan approved for {customer.name}.")
        else:
            print("No pending loan request.")

def save_json(database):
    serializable_db = {cid: obj.to_dict() for cid, obj in database.items()}
    with open(FILE_NAME, "w") as f:
        json.dump(serializable_db, f, indent=4)

def load_db():
    database = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            raw_data = json.load(f)
            for cid, data in raw_data.items():
                Customer(data['name'], data['branch'], data['ifscode'], 
                         data['accno'], data['cust_id'], data['amount'], 
                         data['pin'], data['credit_score'], database,
                         data['loan_status'], data['transactions'])
    return database

db = load_db()
admin = Bankadmin("SuperUser", db)

while True:
    print("\n1. Create Account | 2. Customer Login | 3. Admin Login | 4. Exit")
    choice = input("Choice: ")

    if choice == "1":
        Customer(input("Name: "), "Main", "BK01", input("Acc No: "), input("ID: "), 
                 float(input("Deposit: ")), input("PIN: "), 750, db)
        save_json(db)

    elif choice == "2":
        cid = input("Enter ID: ")
        if cid in db:
            user = db[cid]
            print(f"\nWelcome {user.name} | a. Self-Credit | b. Transfer | c. Loan | d. Update PIN | e. Delete Account")
            sub = input("Select: ")
            if sub == "a": 
                user.credit_self(float(input("Amount: ")))
            elif sub == "b": 
                user.credit_other(float(input("Amount: ")), input("Target Acc: "))
            elif sub == "c": 
                user.apply_loan()
            elif sub == "d": 
                user.update_pin(input("Old PIN: "), input("New PIN: "))
            elif sub == "e": 
                if input("Confirm Delete? (y/n): ") == 'y': del db[cid]; print("Account Deleted.")
        else: print("User not found.")

    elif choice == "3":
        print("\nAdmin Mode | a. Search | b. Approve Loan | c. View History")
        sub = input("Select: ")
        if sub == "a": 
            admin.search_customer(input("Search Name/ID: "))
        elif sub == "b": 
            admin.approve_loan(input("Customer ID: "))
        elif sub == "c": 
            admin.view_customer_transactions(input("Customer ID: "))

    elif choice == "4": break