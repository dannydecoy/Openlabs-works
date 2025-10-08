# import json
# import os


# #Create a json file to store account data
# DATA_FILE= "bank.json"

# if not os.path.exists(DATA_FILE):
#     with open(DATA_FILE, "w") as file:
#         json.dump({}, file)


# def load_data():
#     with open(DATA_FILE, "r") as file:
#         return json.load(file)



# #functon  to load data into json file 
# def save_data(data):
#     with  open(DATA_FILE, "W") as file:
#         json.dump.load(file)






# class bankaccount:
#     def __init__(self,account_no,name,balance):
#         self.account_no=account_no
#         self.name=name
#         self.balance=balance

#     def deposit(self,amount):
#         if amount>0:
#             self.balance +=amount
#             print(f"Deposited{amount}.New balance {self.balance}")
#         else:
#          print("Deposit cannot be less than 0")   


#     def withdrawal(self,amount):
#         if 0<amount<=self.balance:

#             self.balance-=amount
#             print(f"withdraw:${amount}.New balance:{self.balance}")

#         else:
#             print("Insufficient balance")

#     def to_dic(self):
#      return{
#          "account_no": self.account_no,
#          "name": self.name,
#          "balance": self.balance
#      }

# @staticmethod
# def from_dic(data):
#     return bankaccount(data["account_number"], data["name"], data["balance"])

# def Create_account(account_no, name, initial_balance=0.0):
#     data= load_data()
#     #check if acc number already exists
#     if account_no in data:
#         print("Account already exists")
#         return

#     #Check if acc name exists as well
#     for acc in data.values():
#         if acc["name"].lower == name.lower():
#             print("Account with holder name already exists")
#             return
    
#     account = bankaccount(account_no, name, initial_balance)
#     data[account_no]= account.to_dic()
#     save_data(data)
#     print("Account created successfully")

# def deposit(account_no, amount):
#     data= load_data()
#     if account_no in data:
#         account = bankaccount.from_dic(data(account_no))
#         account.deposit(amount)
#         data[account_no]= account.to_dic()
#         save_data(data)
#     else:
#         print("Account not found")





# # For main menu
# def main():
#     while True:
#         print('\n Bank Account System')
#         print('1. Create account')
#         print('2.Deposit')
#         print('3.Withdraw')
#         print('4.Exit')
#         choice = input('select your choice')
        
#         if choice =='1':
#             acc_num= input('Input account number: ')
#             name = input('Enter Accout holder name: ')
#             balance = float (input('Enter initial balance'))
#             create_acount(acc_num, name ,balance)
#         elif choice == '2':
#             acc_num= input('Input account 

# number: ')
#             amount= float (input('Enter deposit amount'))
#             deposit(acc_num, amount)
#         elif choice == '3':
#             acc_num= input('Input account number: ')
#             amount= float (input('Enter withdrawwal amount'))
#             withdraw(acc_num, amount)
#         elif choice == '4':
#             print('Thak you for using our system')
#             break
#         else:
#             print('Invalid choice')
# if __name__ == "__main__":
#     main()


import json
import os

# Create a JSON file to store account data
DATA_FILE = "bank.json"

# Create an empty JSON and write an empty dictionary to it
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as file:
        json.dump({}, file)

# Function to load data from file
def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


# Function to save data into JSON file
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Bank Account System
class BankAccount:
    def __init__(self, account_no, name, balance=0.0):
        self.account_no = account_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f'Deposited: {amount}. New balance: {self.balance}')
        else:
            print('Deposit must be greater than')



    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f'Withdrew {amount}. New balance: {self.balance}')
        else:
            print('Invalid amount or Insufficient balance')

    def to_dict(self):
        return {
            'account_number': self.account_no,
            'name': self.name,
            'balance': self.balance
        }

    @staticmethod
    def from_dict(data):
        return 

BankAccount(data["account_number"], data['name'], data['balance'])

def create_account(account_no, name, initial_balance=0.0):
    data = load_data()
    
    # Check if account number already exists
    if account_no in data:
        print('Account already exists')
        return
    
    # Check if the account name exists as well
    for acc in data.values():
        if acc['name'].lower() == name.lower():
            print('Account with holder name already exists')
            return
    

    # Creating a new account and saving the data
    account = BankAccount(account_no, name, initial_balance)
    data[account_no] = account.to_dict()
    save_data(data)
    print('Account created successfully')

def deposit(account_no, amount):
    data = load_data()
    if account_no in data:
        account = BankAccount.from_dict(data[account_no])
        account.deposit(amount)
        data[account_no] = account.to_dict()
        save_data(data)
    else:
        print('Account not found')

def withdraw(account_no, amount):
    data = load_data()

    if account_no in data:
        account = BankAccount.from_dict(data[account_no])
        account.withdraw(amount)
        data[account_no] = account.to_dict()
        save_data(data)
    else:
        print('Account not found')

# Main menu
def main():
    while True:
        print('\nBank Account System')
        print('1. Create account')
        print('2. Deposit')
        print('3. Withdraw')
        print('4. Exit')
        choice = input('Select your choice: ')
        
        if choice == '1':
            acc_num = input('Input account number: ')


            name = input('Enter account holder name: ')
            try:
                balance = float(input('Enter initial balance: '))
                create_account(acc_num, name, balance)
            except ValueError:
                print("Invalid balance input. Please use numbers.")
        elif choice == '2':
            acc_num = input('Input account number: ')
            try:
                amount = float(input('Enter deposit amount: '))
                deposit(acc_num, amount)
            except ValueError:
                print("Invalid amount input. Please use numbers.")

        elif choice == '3':
            acc_num = input('Input account number: ')
            try:
                amount = float(input('Enter withdrawal amount: '))
                withdraw(acc_num, amount)
            except ValueError:
                print("Invalid amount input. Please use numbers.")
        elif choice == '4':
            print('Thank you for using our system')
            break
        else:
            print('Invalid choice. Please try again.')

if __name__ == "__main__":
    main()
