from balance import show_balance
from deposit import deposit
from withdraw import withdraw

balance = 50000
pin = "2547004"
print("=== W E L C O M E ===")

print("===== CGC ATM Machine =====")

entered_pin = input("Enter PIN: ")

if entered_pin == pin:
    print("✅ Login Successful")

    while True:
        print("\n1. Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_balance(balance)

        elif choice == "2":
            balance = deposit(balance)

        elif choice == "3":
            balance = withdraw(balance)

        elif choice == "4":
            print("Thank you for visit!")
            break

        else:
            print(" Invalid choice")

else:
    print(" Wrong PIN")