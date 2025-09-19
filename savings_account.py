from bankAccount import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, interest_rate):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.current_balance * self.interest_rate
        self.current_balance += interest
        print(f"Interest of ${interest:.2f} applied. New balance is now ${self.current_balance:.2f}")
        
    def calculate_interest(self):
        return self.current_balance * self.interest_rate
    
    def set_interest_rate(self, new_rate):
        if new_rate >= 0:
            self.interest_rate = new_rate
            print(f"Interest rate updated to: {new_rate * 100:.2f}%")
        else:
            print("Interest rate must be non-negative.")
    
    def get_interest_rate(self):
        return self.interest_rate
    
    def print_customer_information(self):
        super().print_customer_information()
        print(f"Interest Rate: {self.interest_rate * 100:.2f}%")
        print(f"Potential Interest: ${self.calculate_interest():.2f}")