from bankAccount import BankAccount

class CheckingAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, transfer_limit):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit
        self.transfers_made = 0
        self.monthly_transfer_limit = 3

    def transfer(self, amount, recipient_account):
        if self.transfers_made >= self.monthly_transfer_limit:
            print(f"Transfer failed: Monthly transfer limit of {self.monthly_transfer_limit} reached.")
            return False
            
        if amount > self.transfer_limit:
            print(f"Transfer failed: Amount ${amount} exceeds transfer limit of ${self.transfer_limit}.")
            return False
            
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False
            
        if self.current_balance - amount < self.minimum_balance:
            print("Transfer failed: balance would fall below minimum.")
            return False
            
        self.current_balance -= amount
        self.transfers_made += 1
        
        if hasattr(recipient_account, 'deposit'):
            recipient_account.deposit(amount)
            print(f"Transfer successful: ${amount} transferred to {recipient_account.customer_name}.")
        else:
            print(f"Transfer successful: ${amount} transferred to {recipient_account}.")
            
        print(f"Remaining balance: ${self.current_balance}")
        print(f"Transfers remaining this month: {self.monthly_transfer_limit - self.transfers_made}")
        return True
    
    def reset_transfer_count(self):
        self.transfers_made = 0
        print("Monthly transfer count has been reset.")
    
    def get_remaining_transfers(self):
        return self.monthly_transfer_limit - self.transfers_made
    
    def set_transfer_limit(self, new_limit):
        if new_limit >= 0:
            self.transfer_limit = new_limit
            print(f"Transfer limit updated to: ${new_limit}")
        else:
            print("Transfer limit must be non-negative.")
    
    def print_customer_information(self):
        super().print_customer_information()
        print(f"Transfer Limit: ${self.transfer_limit} per transaction")
        print(f"Monthly Transfer Limit: {self.monthly_transfer_limit}")
        print(f"Transfers Made: {self.transfers_made}")
        print(f"Transfers Remaining: {self.get_remaining_transfers()}")