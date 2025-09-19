from bankAccount import BankAccount

class SavingsAccount(BankAccount):
    """
    Savings Account class with interest functionality.
    Inherits from BankAccount and adds interest calculation and application.
    """
    
    def __init__(self, customer_name, current_balance, minimum_balance, account_number=None, routing_number=None, interest_rate=0.02):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.interest_rate = interest_rate  # Default 2% annual interest rate
        
    def apply_interest(self):
        """Apply interest to the current balance."""
        interest_amount = self.current_balance * self.interest_rate
        self.current_balance += interest_amount
        print(f"Interest applied: ${interest_amount:.2f}")
        print(f"New balance after interest: ${self.current_balance:.2f}")
        return interest_amount
    
    def calculate_interest(self):
        """Calculate interest without applying it."""
        return self.current_balance * self.interest_rate
    
    def set_interest_rate(self, new_rate):
        """Set a new interest rate."""
        if new_rate >= 0:
            self.interest_rate = new_rate
            print(f"Interest rate updated to: {new_rate * 100:.2f}%")
        else:
            print("Interest rate must be non-negative.")
    
    def get_interest_rate(self):
        """Get the current interest rate."""
        return self.interest_rate
    
    def print_customer_information(self):
        """Override parent method to include interest rate information."""
        super().print_customer_information()
        print(f"Interest Rate: {self.interest_rate * 100:.2f}%")
        print(f"Potential Interest: ${self.calculate_interest():.2f}")