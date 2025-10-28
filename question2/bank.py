class InsufficientFundsError(Exception):
    pass
def withdraw(balance,amount):
    try:
        if amount > balance:
            raise ValueError("Insufficient balance")
        balance -=amount
        return balance
    except ValueError as e:
        raise InsufficientFundsError("withdraw failed") from e
try:
    new_balance=withdraw(1000,1500)
    print("New balance:",new_balance)
except InsufficientFundsError as e:
    print("Error:",e)