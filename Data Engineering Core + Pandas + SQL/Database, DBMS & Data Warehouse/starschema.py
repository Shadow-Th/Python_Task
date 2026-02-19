import sqlite3

def create_bank_star_schema():
    conn = sqlite3.connect('Bank.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Customer (
            CustomerKey INTEGER PRIMARY KEY AUTOINCREMENT,
            CustomerID TEXT,
            FullName TEXT,
            City TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Account (
            AccountKey INTEGER PRIMARY KEY AUTOINCREMENT,
            AccountNumber TEXT,
            AccountType TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Branch (
            BranchKey INTEGER PRIMARY KEY AUTOINCREMENT,
            BranchName TEXT,
            Location TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Employee (
            EmployeeKey INTEGER PRIMARY KEY AUTOINCREMENT,
            EmployeeName TEXT,
            Role TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS TransactionType (
            TypeKey INTEGER PRIMARY KEY AUTOINCREMENT,
            TypeName TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Transactions (
            TransactionID INTEGER PRIMARY KEY AUTOINCREMENT,
            CustomerKey INTEGER,
            AccountKey INTEGER,
            TransactionAmount REAL,
            TransactionDate DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (CustomerKey) REFERENCES Customer(CustomerKey),
            FOREIGN KEY (AccountKey) REFERENCES Account(AccountKey)
        )''')

    conn.commit()
    print("Bank Star Schema created successfully in Python.")
    return conn

connection = create_bank_star_schema()