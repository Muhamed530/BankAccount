# Bank Account System

A Python-based bank account management system demonstrating object-oriented programming concepts including inheritance, encapsulation, and polymorphism.

## Features

- **Base BankAccount Class**: Core functionality for all account types
- **SavingsAccount**: Inheritance with interest calculation capabilities
- **CheckingAccount**: Inheritance with transfer limitations
- **Protected and Private Members**: Secure access to account and routing numbers
- **Multiple Account Management**: Support for multiple instances of each account type

## Class Structure

### BankAccount (Base Class)
- Customer name, balance, and minimum balance management
- Protected account number (`_account_number`)
- Private routing number (`__routing_number`)
- Basic deposit and withdrawal functionality
- Getter/setter methods for secure access

### SavingsAccount (Inherits from BankAccount)
- Interest rate management
- Interest calculation and application
- Enhanced account information display

### CheckingAccount (Inherits from BankAccount)
- Transfer functionality with monthly limits
- Transfer tracking and validation
- Transfer limit management

## Files

- `bankAccount.py` - Base BankAccount class
- `savings_account.py` - SavingsAccount subclass
- `checking_account.py` - CheckingAccount subclass
- `main.py` - Demonstration program with scenarios

## Usage

Run the main program to see the system in action:

```bash
python main.py
```

## Example Output

The program demonstrates:
- Creating multiple account instances
- Deposit and withdrawal operations
- Interest calculations for savings accounts
- Transfer operations with limitations for checking accounts
- Protected and private member access
- Inheritance and polymorphism concepts

## Requirements

- Python 3.x

## Author

M.M. Ahmad & Co. Banking System