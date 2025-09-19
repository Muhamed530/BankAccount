from bankAccount import BankAccount

class CheckingAccount(BankAccount):
    """
    Checking Account class with transfer limitations.
    Inherits from BankAccount and adds transfer functionality with limitations.
    """
    
    def __init__(self, customer_name, current_balance, minimum_balance, account_number=None, routing_number=None, transfer_limit=3):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit  # Maximum transfers per month
        self.transfers_made = 0  # Track number of transfers made
        
    def transfer(self, amount, destination_account):
        """Transfer money to another account with limitations."""
        if self.transfers_made >= self.transfer_limit:
            print(f"Transfer failed: Monthly transfer limit of {self.transfer_limit} reached.")
            return False
            
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False
            
        if self.current_balance - amount < self.minimum_balance:
            print("Transfer failed: balance would fall below minimum.")
            return False
            
        # Perform the transfer
        self.current_balance -= amount
        self.transfers_made += 1
        print(f"Transfer successful: ${amount:.2f} transferred to {destination_account}")
        print(f"Remaining balance: ${self.current_balance:.2f}")
        print(f"Transfers remaining this month: {self.transfer_limit - self.transfers_made}")
        return True
    
    def reset_transfer_count(self):
        """Reset monthly transfer count (typically called at the beginning of each month)."""
        self.transfers_made = 0
        print("Monthly transfer count has been reset.")
    
    def get_remaining_transfers(self):
        """Get the number of transfers remaining for the month."""
        return self.transfer_limit - self.transfers_made
    
    def set_transfer_limit(self, new_limit):
        """Set a new transfer limit."""
        if new_limit >= 0:
            self.transfer_limit = new_limit
            print(f"Transfer limit updated to: {new_limit}")
        else:
            print("Transfer limit must be non-negative.")
    
    def withdraw(self, amount):
        """Override withdraw to track it separately from transfers."""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.current_balance - amount < self.minimum_balance:
            print("Cannot withdraw: balance would fall below minimum.")
        else:
            self.current_balance -= amount
            print(f"Withdrew ${amount:.2f}. New balance: ${self.current_balance:.2f}")
    
    def print_customer_information(self):
        """Override parent method to include transfer information."""
        super().print_customer_information()
        print(f"Transfer Limit: {self.transfer_limit} per month")
        print(f"Transfers Made: {self.transfers_made}")
        print(f"Transfers Remaining: {self.get_remaining_transfers()}")