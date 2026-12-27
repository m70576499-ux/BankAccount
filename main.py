
from BankAccount import BankAccount


def main():

    print("===== BANK ACCOUNT MANAGEMENT SYSTEM =====")

    # 1. Create first account
    account = BankAccount("Ali", 5000)

    print("\n--- Account Information ---")
    print(account)
    print(repr(account))

    # 2. Deposit and Withdraw
    print("\n--- Transactions ---")

    account.deposit(2000)
    account.withdraw(1000)

    print("History:", account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    # 3. Test negative balance
    print("\n--- Balance Validation ---")

    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    # 4. Create second account
    acc2 = BankAccount("Reza", 3000)

    print("\n--- Second Account ---")
    print(acc2)

    # 5. Compare accounts
    print("\n--- Account Comparison ---")

    print("Equal:", account == acc2)
    print("Account > acc2:", account > acc2)
    print("Account < acc2:", account < acc2)

    # 6. Add two accounts
    print("\n--- Adding Accounts ---")

    acc3 = account + acc2
    print(acc3)

    # Test +=
    account += 1000
    print("After += 1000:", account)

    # 7. Close account
    print("\n--- Closing Account ---")

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)

    # 8. Type Conversion
    print("\n--- Type Conversion ---")

    print("Float balance:", float(account))

    if account:
        print("Account is active and has balance")
    else:
        print("Account is inactive or has no balance")


if __name__ == "__main__":
    main()

from BankAccount import BankAccount


def main():

    print("===== BANK ACCOUNT MANAGEMENT SYSTEM =====")

    # 1. Create first account
    account = BankAccount("Ali", 5000)

    print("\n--- Account Information ---")
    print(account)
    print(repr(account))

    # 2. Deposit and Withdraw
    print("\n--- Transactions ---")

    account.deposit(2000)
    account.withdraw(1000)

    print("History:", account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    # 3. Test negative balance
    print("\n--- Balance Validation ---")

    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    # 4. Create second account
    acc2 = BankAccount("Reza", 3000)

    print("\n--- Second Account ---")
    print(acc2)

    # 5. Compare accounts
    print("\n--- Account Comparison ---")

    print("Equal:", account == acc2)
    print("Account > acc2:", account > acc2)
    print("Account < acc2:", account < acc2)

    # 6. Add two accounts
    print("\n--- Adding Accounts ---")

    acc3 = account + acc2
    print(acc3)

    # Test +=
    account += 1000
    print("After += 1000:", account)

    # 7. Close account
    print("\n--- Closing Account ---")

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)

    # 8. Type Conversion
    print("\n--- Type Conversion ---")

    print("Float balance:", float(account))

    if account:
        print("Account is active and has balance")
    else:
        print("Account is inactive or has no balance")


if __name__ == "__main__":
    main()
