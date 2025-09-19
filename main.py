from bankAccount import BankAccount
from savings_account import SavingsAccount
from checking_account import CheckingAccount

def main():
    account1 = BankAccount("Muhamed", 12000, 100)
    account2 = BankAccount("Amira", 8000, 200)

    account1.print_customer_information()
    account1.deposit(200)
    account1.withdraw(100000)
    account1.withdraw(500)

    account2.print_customer_information()
    account2.deposit(300)
    account2.withdraw(9000)
    account2.withdraw(700)

    print("=== Savings Accounts ===")
    savings_muhamed = SavingsAccount("Muhamed", 10000, 500, "SA1001", "RN1001", 0.05)
    savings_amira = SavingsAccount("Amira", 8000, 400, "SA1002", "RN1002", 0.03)

    savings_muhamed.print_customer_information()
    savings_muhamed.apply_interest()
    print()
    savings_amira.print_customer_information()
    savings_amira.apply_interest()
    print("\n---------------------------\n")

    print("=== Checking Accounts ===")
    checking_muhamed = CheckingAccount("Muhamed", 3000, 200, "CA2001", "RN2001", 1500)
    checking_amira = CheckingAccount("Amira", 7000, 500, "CA2002", "RN2002", 2000)

    checking_muhamed.print_customer_information()
    print()
    checking_amira.print_customer_information()
    print()

    checking_muhamed.transfer(1000, checking_amira)
    print()
    checking_muhamed.print_customer_information()
    print()
    checking_amira.print_customer_information()

if __name__ == "__main__":
    main()