# ATM projecT
# --- Initial Details ---
correct_pin = "2012"
balance = 35000 # Starting balance

print("= Welcome to your cash flow ATM =")
# --- PIN Verification ---
pin = input("Please enter your PIN: ")

if pin != correct_pin:
    print("Incorrect PIN. Access Denied.")
else:
    print("Login successful!\n")

    while True:
        print("===== MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        # Check balance
        if choice == "1":
            print("Your balance is: R", balance)

        # Deposit money
        elif choice == "2":
            amount = float(input("Enter amount to deposit: R "))
            balance += amount
            print("Deposit successful! New balance: R", balance)

        # Withdraw money
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: R "))
            if amount > balance:
                print("Insufficient funds!")
            else:
                balance -= amount
                print("Withdrawal successful! New balance: R", balance)

        # Exit
        elif choice == "4":
            print("Thank you for using Cash flow ATM.")
            break

        else:
            print("Invalid option, please try again.")

        print()  # Empty line for spacing