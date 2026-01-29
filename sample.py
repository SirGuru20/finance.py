class BankAccount:
    """Represents a simple bank account."""
    def __init__(self, account_number, owner_name, initial_balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = initial_balance
        print(f"Account {self.account_number} created for {self.owner_name}.")

    def deposit(self, amount):
        """Deposits funds into the account."""
        if amount > 0:
            self.balance += amount
            return True, f"Deposited ${amount}. New balance: ${self.balance}"
        else:
            return False, "Deposit amount must be positive."

    def withdraw(self, amount):
        """Withdraws funds from the account, if sufficient funds are available."""
        if 0 < amount <= self.balance:
            self.balance -= amount
            return True, f"Withdrew ${amount}. New balance: ${self.balance}"
        else:
            return False, "Insufficient funds or invalid amount."

    def check_balance(self):
        """Returns the current balance."""
        return f"{self.owner_name}'s current balance: ${self.balance}"


# transactions.py

def transfer_funds(from_account, to_account, amount):
    """Transfers funds between two BankAccount objects."""
    if from_account.balance >= amount:
        success, msg_from = from_account.withdraw(amount)
        if success:
            success_to, msg_to = to_account.deposit(amount)
            if success_to:
                return True, f"Transferred ${amount} from account {from_account.account_number} to account {to_account.account_number}."
    return False, "Insufficient funds for transfer."
# user_interface.py

def display_menu():
    """Displays the interactive menu options."""
    print("\n*** Simple Banking Program Menu ***")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Transfer Funds")
    print("5. Exit")

def get_valid_amount():
    """Prompts the user for a valid monetary amount."""
    while True:
        try:
            amount = float(input("Enter amount: $"))
            if amount <= 0:
                print("Amount must be positive. Please try again.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a numerical value.")

def get_account_number():
    """Prompts the user for an account number."""
    return input("Enter account number: ")
# main.py
from account import BankAccount
from transactions import transfer_funds
from user_interface import display_menu, get_valid_amount, get_account_number

def main():
    # Initialize sample accounts
    accounts = {
        "123": BankAccount("123", "Alice", 1000),
        "456": BankAccount("456", "Bob", 500)
    }

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            acc_num = get_account_number()
            if acc_num in accounts:
                amount = get_valid_amount()
                success, message = accounts[acc_num].deposit(amount)
                print(message)
            else:
                print("Account not found.")

        elif choice == '2':
            acc_num = get_account_number()
            if acc_num in accounts:
                amount = get_valid_amount()
                success, message = accounts[acc_num].withdraw(amount)
                print(message)
            else:
                print("Account not found.")

        elif choice == '3':
            acc_num = get_account_number()
            if acc_num in accounts:
                print(accounts[acc_num].check_balance())
            else:
                print("Account not found.")

        elif choice == '4':
            from_acc_num = get_account_number()
            to_acc_num = get_account_number()
            if from_acc_num in accounts and to_acc_num in accounts:
                amount = get_valid_amount()
                success, message = transfer_funds(accounts[from_acc_num], accounts[to_acc_num], amount)
                print(message)
            else:
                print("One or both accounts not found.")

        elif choice == '5':
            print("Thank you for using the banking program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
