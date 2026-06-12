balance = 1000

while True:
    print("===== ATM MACHINE =====\n")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit\n")

    try:
        num = int(input("Enter the choice: "))

    except ValueError:
        print("Enter only numbers")
        continue

    if num == 1:
        print(f"BALANCE: ₹{balance}")

    elif num == 2:
        try:
            dep = int(input("Enter Deposit Money: "))

            if dep <= 0:
                print("Deposit amount must be greater than 0")

            else:
                balance += dep
                print(f"₹{dep} deposited successfully")
                print(f"Current Balance: ₹{balance}")

        except ValueError:
            print("Enter numbers only")

    elif num == 3:
        try:
            dep = int(input("Enter Withdraw Money: "))

            if dep <= 0:
                print("Withdraw amount must be greater than 0")

            elif dep > balance:
                print("Insufficient balance")
                print(f"Current Balance: ₹{balance}")

            else:
                balance -= dep
                print(f"₹{dep} withdrawn successfully")
                print(f"Current Balance: ₹{balance}")

        except ValueError:
            print("Enter numbers only")

    elif num == 4:
        print("Exited successfully")
        break

    else:
        print("Enter number between 1 - 4")