#!/usr/bin/env python3
"""
Main program to demonstrate the bank account system with inheritance.
This file imports and uses both SavingsAccount and CheckingAccount classes.
"""

from savings_account import SavingsAccount
from checking_account import CheckingAccount

def main():
    print("=" * 60)
    print("Welcome to M.M. Ahmad & Co. Bank Account System")
    print("=" * 60)
    
    # Create multiple instances of SavingsAccount
    print("\n--- Creating Savings Accounts ---")
    savings1 = SavingsAccount("Alice Johnson", 5000, 100, "SAV001", "123456789", 0.025)  # 2.5% interest
    savings2 = SavingsAccount("Bob Smith", 10000, 500, "SAV002", "123456789", 0.03)    # 3% interest
    
    # Create multiple instances of CheckingAccount
    print("\n--- Creating Checking Accounts ---")
    checking1 = CheckingAccount("Carol Williams", 3000, 50, "CHK001", "123456789", 5)   # 5 transfers per month
    checking2 = CheckingAccount("David Brown", 7500, 100, "CHK002", "123456789", 3)     # 3 transfers per month
    
    # Scenario 1: User opens a checking account and withdraws money
    print("\n" + "=" * 60)
    print("SCENARIO 1: David opens a checking account and makes transactions")
    print("=" * 60)
    
    print("\n--- Initial Account Information ---")
    checking2.print_customer_information()
    
    print("\n--- David withdraws $500 ---")
    checking2.withdraw(500)
    
    print("\n--- David makes transfers ---")
    checking2.transfer(200, "Friend's Account")
    checking2.transfer(300, "Utility Company")
    checking2.transfer(150, "Online Purchase")
    checking2.transfer(100, "Another Transfer")  # This should fail due to limit
    
    print("\n--- Final Account Status ---")
    checking2.print_customer_information()
    
    # Scenario 2: Savings account with interest
    print("\n" + "=" * 60)
    print("SCENARIO 2: Alice manages her savings account with interest")
    print("=" * 60)
    
    print("\n--- Initial Savings Account Information ---")
    savings1.print_customer_information()
    
    print("\n--- Alice deposits $1000 ---")
    savings1.deposit(1000)
    
    print("\n--- Applying monthly interest ---")
    savings1.apply_interest()
    
    print("\n--- Alice withdraws $500 ---")
    savings1.withdraw(500)
    
    print("\n--- Final Savings Account Status ---")
    savings1.print_customer_information()
    
    # Demonstrate multiple instances working correctly
    print("\n" + "=" * 60)
    print("DEMONSTRATING MULTIPLE INSTANCES")
    print("=" * 60)
    
    print("\n--- All Savings Accounts ---")
    print("\nSavings Account 1:")
    savings1.print_customer_information()
    print(f"Interest calculation: ${savings1.calculate_interest():.2f}")
    
    print("\nSavings Account 2:")
    savings2.print_customer_information()
    print(f"Interest calculation: ${savings2.calculate_interest():.2f}")
    
    print("\n--- All Checking Accounts ---")
    print("\nChecking Account 1:")
    checking1.print_customer_information()
    
    print("\nChecking Account 2:")
    checking2.print_customer_information()
    
    # Demonstrate protected and private member access
    print("\n" + "=" * 60)
    print("DEMONSTRATING PROTECTED AND PRIVATE MEMBERS")
    print("=" * 60)
    
    print("\n--- Accessing account information through getter methods ---")
    print(f"Savings1 Account Number (protected): {savings1.get_account_number()}")
    print(f"Savings1 Routing Number (private): {savings1.get_routing_number()}")
    
    print(f"Checking1 Account Number (protected): {checking1.get_account_number()}")
    print(f"Checking1 Routing Number (private): {checking1.get_routing_number()}")
    
    # Demonstrate inheritance
    print("\n--- Demonstrating Inheritance ---")
    print("Both SavingsAccount and CheckingAccount inherit from BankAccount")
    print(f"Savings1 is instance of SavingsAccount: {isinstance(savings1, SavingsAccount)}")
    print(f"Checking1 is instance of CheckingAccount: {isinstance(checking1, CheckingAccount)}")
    print(f"Both inherit deposit/withdraw from BankAccount")
    
    # Additional operations to show different behaviors
    print("\n--- Additional Operations ---")
    print("\nBob (savings2) applies interest and makes a large deposit:")
    savings2.apply_interest()
    savings2.deposit(2000)
    
    print("\nCarol (checking1) attempts multiple transfers:")
    checking1.transfer(100, "Rent Payment")
    checking1.transfer(200, "Grocery Store")
    checking1.transfer(150, "Gas Station")
    checking1.transfer(75, "Coffee Shop")
    checking1.transfer(50, "Parking Fee")
    checking1.transfer(25, "Another Payment")  # Should exceed limit
    
    print("\n" + "=" * 60)
    print("Bank Account System Demo Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()