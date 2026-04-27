def withdraw(balance):
    amount = int(input("Enter amount to withdraw: "))
    
    if amount <= balance:
        balance = balance - amount
        print("✅ Money withdrawn")
    else:
        print("❌ Not enough balance")
    
    return balance