
class BankAccount:
    def __init__(self, holder_name, initial_balance):
        self.holder_name = holder_name
        self.balance = initial_balance

    def deposit(self, amount):
        """Adds the specified amount to the account balance."""
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be greater than zero.")

    def withdraw(self, amount):
        """Withdraws the specified amount from the account if sufficient balance exists."""

        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def check_balance(self):
        """Displays the current account balance."""
        print(f"Current balance: {self.balance}")


# Menu for user interaction
def main():
    account = None

    while True:
        print("\n1. Create an account")
        print("2. Deposit")

        print("3. Withdraw")
        print("4. Check account balance")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter the account holder's name: ")
            balance = float(input("Enter the initial balance: "))
            account = BankAccount(name, balance)
            print("Account created successfully.")
        
        elif choice == "2":
            if account:
                amount = float(input("Enter the amount to deposit: "))
                account.deposit(amount)

            else:
                print("No account found. Create an account first.")
        
        elif choice == "3":
            if account:
                amount = float(input("Enter the amount to withdraw: "))
                account.withdraw(amount)
            else:
                print("No account found. Create an account first.")
        
        elif choice == "4":
            if account:
                account.check_balance()
            else:
                print("No account found. Create an account first.")
        
        elif choice == "5":

            print("Exiting the program. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main()
