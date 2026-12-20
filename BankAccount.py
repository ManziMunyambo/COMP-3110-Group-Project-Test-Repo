def create_account(initial_balance: float = 0.0) -> float: #initialize the bank account
    if initial_balance < 0:
        raise ValueError("\nError. Initial balance cannot be negative")
    return float(initial_balance)

def open_savings_account(initial_balance: float = 0.0) -> float: #open an optional savings account
    if initial_balance < 0:
        raise ValueError("\nError. Initial savings balance cannot be negative")
    return float(initial_balance)

def check_balance(balance: float) -> float: #returns the balance on the account
    return float(balance)

checkBalance = check_balance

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

def transfer(chequing: float, savings: float | None, amount: float, direction: str) -> tuple[float, float]: #user can transfer money between chequing and savings account
    if savings is None:
        raise ValueError("\nError. You only have one account. If you wish to transfer funds, please open a savings account")
    if amount <= 0:
        raise ValueError("\nError. Transfer amount must be positive")

    if direction == "to_savings":
        if amount > chequing:
            raise ValueError("\nError. Insufficient funds in chequing account")
        new_chequing = withdraw(chequing, amount)
        new_savings = deposit(savings, amount)
        return new_chequing, new_savings

    if direction == "to_chequing":
        new_savings = withdraw(savings, amount)
        new_chequing = deposit(chequing, amount)
        return new_chequing, new_savings

    raise ValueError("\nError. Direction must be \"to_savings\" or \"to_chequing\"")

if __name__ == "__main__":
    balance = create_account(150.0)
    print(f"\nStarting balance of ${check_balance(balance):.2f}")

    balance = deposit(balance, 240.56)
    print(f"\nAfter deposit, balance is ${check_balance(balance):.2f}")

    balance = withdraw(balance, 40.0)
    print(f"\nAfter withdrawal, balance is ${check_balance(balance):.2f}")

    chequing = create_account(863)
    savings: float | None = None

    wants_savings = input("\nOpen a savings account? (Y\\N) -> ").strip().lower()== "y"
    if wants_savings:
        savings = open_savings_account(200)
        chequing, savings = transfer(chequing, savings, 75.0, direction="to_savings")
        print(f"\nChequing: {check_balance(chequing):.2f}")
        print(f"\nSavings:  {check_balance(savings):.2f}")