def create_account(initial_balance: float = 0.0) -> float: #initialize the bank account
    if initial_balance < 0:
        raise ValueError("\nError. Initial balance cannot be negative")
    return float(initial_balance)

def check_balance(balance: float) -> float: #returns the balance on the account
    return float(balance)

#checkBalance = check_balance

def deposit(balance: float, amount: float) -> float: #deposit money into an account
    if amount <= 0:
        raise ValueError("\nError. Deposit amount must be a positive number greater than 0")
    return float(balance) + float(amount)

def withdraw(balance: float, amount: float) -> float:  #withdraw money from an account
    if amount <= 0:
        raise ValueError("\nError. Withdrawal amount must be a positive number greater than 0")
    if amount > balance:
        raise ValueError("\nError. Insufficient funds")
    return float(balance) - float(amount)

if __name__ == "__main__":
    balance = create_account(150.0)
    print(f"\nStarting balance of ${check_balance(balance):.2f}")

    balance = deposit(balance, 240.56)
    print(f"\nAfter deposit, balance is ${check_balance(balance):.2f}")

    balance = withdraw(balance, 40.0)
    print(f"\nAfter withdrawal, balance is ${check_balance(balance):.2f}")