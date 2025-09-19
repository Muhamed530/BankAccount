class BankAccount:
    bankName = "M.M. Ahmad & Co."

    def __init__(self, customer_name, current_balance, minimum_balance, account_number=None, routing_number=None):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance
        self._account_number = account_number  # Protected member
        self.__routing_number = routing_number  # Private member

    def deposit(self, amount):
        if amount > 0:
            self.current_balance += amount
            print(f"Deposited {amount}. New balance: {self.current_balance}")
        else:
            print("Deposit must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.current_balance - amount < self.minimum_balance:
            print("Cannot withdraw: balance would fall below minimum.")
        else:
            self.current_balance -= amount
            print(f"Withdrew {amount}. New balance: {self.current_balance}")

    def print_customer_information(self):
        print(f"Bank: {BankAccount.bankName}")
        print(f"Customer: {self.customer_name}")
        print(f"Current Balance: {self.current_balance}")
        print(f"Minimum Balance: {self.minimum_balance}")
        if self._account_number:
            print(f"Account Number: {self._account_number}")
        if self.__routing_number:
            print(f"Routing Number: {self.__routing_number}")

    # Getter methods for protected and private members
    def get_account_number(self):
        return self._account_number
    
    def get_routing_number(self):
        return self.__routing_number
    
    def set_account_number(self, account_number):
        self._account_number = account_number
    
    def set_routing_number(self, routing_number):
        self.__routing_number = routing_number

account1 = BankAccount("Muhamed", 12000, 100, "123456789", "987654321")
account2 = BankAccount("Amira", 8000, 200, "987654321", "123456789")

account1.print_customer_information()
account1.deposit(200)
account1.withdraw(100000)
account1.withdraw(500)

account2.print_customer_information()
account2.deposit(300)
account2.withdraw(9000)
account2.withdraw(700)