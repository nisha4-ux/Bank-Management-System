
import json


# PART 1: BANK ACCOUNT CLASS

class BankAccount:

    def __init__(self, name, account_number, balance):

        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

        self.transactions.append(
            f"Account opened with Rs. {balance}"
        )

    # PART 2: CHECK BALANCE

    def check_balance(self):

        print("\n----- Account Details -----")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Available Balance: Rs.", self.balance)

    # PART 3: DEPOSIT MONEY

    def deposit(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero!")
            return False

        self.balance += amount

        self.transactions.append(
            f"Deposited Rs. {amount}"
        )

        print("Money deposited successfully!")
        print("Updated Balance: Rs.", self.balance)

        return True

    # PART 4: WITHDRAW MONEY

    def withdraw(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero!")
            return False

        if amount > self.balance:
            print("Insufficient balance!")
            return False

        self.balance -= amount

        self.transactions.append(
            f"Withdrawn Rs. {amount}"
        )

        print("Money withdrawn successfully!")
        print("Remaining Balance: Rs.", self.balance)

        return True

    # PART 5: TRANSACTION HISTORY

    def transaction_history(self):

        print("\n----- Transaction History -----")

        if not self.transactions:
            print("No transactions found.")

        else:
            for transaction in self.transactions:
                print("-", transaction)

    # PART 6: CONVERT OBJECT TO DICTIONARY

    def to_dict(self):

        return {
            "name": self.name,
            "account_number": self.account_number,
            "balance": self.balance,
            "transactions": self.transactions
        }

    # PART 7: CONVERT DICTIONARY TO OBJECT

    @classmethod
    def from_dict(cls, data):

        account = cls(
            data["name"],
            data["account_number"],
            data["balance"]
        )

        account.transactions = data.get("transactions", [])

        return account


# PART 8: BANK CLASS

class Bank:

    def __init__(self):

        self.accounts = []

    # PART 9: SAVE AND LOAD JSON DATA

    def save_accounts(self):

        data = []

        for account in self.accounts:
            data.append(account.to_dict())

        with open("bank_data.json", "w") as file:

            json.dump(data, file, indent=4)

        print("Account data saved successfully!")

    def load_accounts(self):

        try:

            with open("bank_data.json", "r") as file:

                data = json.load(file)

                for item in data:

                    account = BankAccount.from_dict(item)
                    self.accounts.append(account)

            print("Account data loaded successfully!")

        except FileNotFoundError:

            print("No previous account data found. Starting fresh.")

        except json.JSONDecodeError:

            print("Saved file is empty or invalid. Starting fresh.")

    # CREATE ACCOUNT

    def create_account(self):

        print("\n----- Create Bank Account -----")

        name = input("Enter customer name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        account_number = input("Enter account number: ").strip()

        if not account_number:
            print("Account number cannot be empty!")
            return

        # Check duplicate account number

        for account in self.accounts:

            if account.account_number == account_number:

                print("Account number already exists!")
                return

        try:

            balance = float(input("Enter initial deposit: "))

            if balance < 0:
                print("Initial deposit cannot be negative!")
                return

        except ValueError:

            print("Please enter a valid amount!")
            return

        account = BankAccount(
            name,
            account_number,
            balance
        )

        self.accounts.append(account)

        self.save_accounts()

        print("Account created successfully!")

    # FIND ACCOUNT

    def find_account(self):

        account_number = input("Enter account number: ").strip()

        for account in self.accounts:

            if account.account_number == account_number:

                return account

        print("Account not found!")
        return None

    # CHECK BALANCE

    def check_balance(self):

        account = self.find_account()

        if account:

            account.check_balance()

    # DEPOSIT MONEY

    def deposit_money(self):

        account = self.find_account()

        if account:

            try:

                amount = float(input("Enter deposit amount: "))

                if account.deposit(amount):
                    self.save_accounts()

            except ValueError:

                print("Please enter a valid amount!")

    # WITHDRAW MONEY

    def withdraw_money(self):

        account = self.find_account()

        if account:

            try:

                amount = float(input("Enter withdrawal amount: "))

                if account.withdraw(amount):
                    self.save_accounts()

            except ValueError:

                print("Please enter a valid amount!")

    # SHOW TRANSACTION HISTORY

    def show_transaction_history(self):

        account = self.find_account()

        if account:

            account.transaction_history()

    # UPDATE ACCOUNT

    def update_account(self):

        account = self.find_account()

        if account:

            new_name = input("Enter new customer name: ").strip()

            if not new_name:
                print("Name cannot be empty!")
                return

            account.name = new_name

            self.save_accounts()

            print("Account name updated successfully!")

    # CLOSE ACCOUNT

    def close_account(self):

        account = self.find_account()

        if account:

            confirm = input(
                "Are you sure you want to close this account? (yes/no): "
            ).lower()

            if confirm == "yes":

                self.accounts.remove(account)

                self.save_accounts()

                print("Account closed successfully!")

            else:

                print("Account closure cancelled!")


# PART 10: MAIN MENU

def main():

    bank = Bank()

    # Load previously saved accounts
    bank.load_accounts()

    while True:

        print("       BANK MANAGEMENT SYSTEM")

        print("1. Create Account")
        print("2. Check Balance")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Transaction History")
        print("6. Update Account")
        print("7. Close Account")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":

            bank.create_account()

        elif choice == "2":

            bank.check_balance()

        elif choice == "3":

            bank.deposit_money()

        elif choice == "4":

            bank.withdraw_money()

        elif choice == "5":

            bank.show_transaction_history()

        elif choice == "6":

            bank.update_account()

        elif choice == "7":

            bank.close_account()

        elif choice == "8":

            bank.save_accounts()

            print("Thank you for using our banking system!")
            break

        else:

            print("Invalid choice! Please select between 1 and 8.")




if __name__ == "__main__":

    main()
