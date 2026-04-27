def deposit(balance):
    amount = int(input("Enter amount to deposit: "))
    balance = balance + amount
    print("✅ Money deposited")
    return balance