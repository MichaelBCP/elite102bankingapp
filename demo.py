import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        balance REAL DEFAULT 0.0
    )
''')

cursor.execute('''
    CREATE TABLE transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        account_id INTEGER,
        type TEXT,
        amount REAL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (account_id) REFERENCES accounts(id)
    )
''')

conn.commit()
print("Databses Created")
print("Account and Transactions Tables")

import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()
cursor.execute('CREATE TABLE accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, balance REAL DEFAULT 0.0)')
cursor.execute('CREATE TABLE transactions (id INTEGER PRIMARY KEY AUTOINCREMENT, account_id INTEGER, type TEXT, amount REAL, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)')
conn.commit()

#function that creates an account
def create_account(name, initial_deposit=0.0):

    cursor.execute("INSERT INTO accounts (name, balance) VALUES (?, ?)", (name, initial_deposit))
    conn.commit()
    account_id = cursor.lastrowid

    if initial_deposit > 0:
        cursor.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?, 'deposit', ?)", (account_id, initial_deposit))
        conn.commit()

    print(f"Account created for {name} (ID: {account_id}) with balance ${initial_deposit:.2f}")
    return account_id

#function that deposits money into an account
def deposit(account_id, amount):
    if amount <= 0:
        print("Error: Deposit amount must be positive.")
        return

    cursor.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, account_id))
    cursor.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?, 'deposit', ?)", (account_id, amount))
    conn.commit()

    balance = check_balance(account_id)
    print(f"Deposited ${amount:.2f}. New balance: ${balance:.2f}")

#function that withdraws money from an account
def withdraw(account_id, amount):
    if amount <= 0:
        print("Error: Withdrawal amount must be more than zero")
        return

    balance = check_balance(account_id)

    if amount > balance:
        print(f"Error: Insufficient funds, Balance: ${balance:.2f}, Requested: ${amount:.2f}")
        return

    cursor.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, account_id))
    cursor.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?, 'withdrawal', ?)", (account_id, amount))
    conn.commit()
    new_balance = check_balance(account_id)

    print(f"Withdrew ${amount:.2f}. New balance: ${new_balance:.2f}")

#function that checks balance of an account
def check_balance(account_id):
    cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))
    row = cursor.fetchone()
    if row is None:
        print(f"Error: Account {account_id} not found.")
        return 0.0
    return row[0]

#Main Menu loop
def main():
    while True:

        password = input("*Enter password to access bank*: ")
        if password != "abc":
            print("Invalid password")
            continue

        print("")
        print("**Bank of Texas**")
        print("1) Signup")
        print("2) Deposit Funds")

        print("3) Withdraw Funds")
        print("4) See Funds")
        print("5) Exit Program")

        choice = input("Choose action: ")

        if choice == "1":
            name = input("Account name: ")
            amount = float(input("Deposit amount: "))
            create_account(name, amount)

        elif choice == "2":
            account_id = int(input("Account ID: "))
            amount = float(input("Deposit amount: "))
            deposit(account_id, amount)

        elif choice == "3":
            account_id = int(input("Account ID: "))
            amount = float(input("Withdrawal amount: "))
            withdraw(account_id, amount)

        elif choice == "4":
            account_id = int(input("Account ID: "))
            balance = check_balance(account_id)
            print(f"Balance: ${balance:.2f}")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()



#Story plans
# Have to make a unit test for each of the main functions in the main menu
#