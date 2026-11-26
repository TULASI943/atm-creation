
# ATM Menu-Driven Banking Simulation

balance = 5000
minimum_balance = 500
deposit_limit = 20000
withdrawal_limit = 10000

transactions = []

total_deposit = 0
total_withdrawal = 0

while True:

    print("\n========== ATM MENU ==========")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Balance Inquiry")
    print("4. Transaction Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Deposit operation
    if choice == "1":

        amount = float(input("Enter deposit amount: "))

        if amount > 0 and amount <= deposit_limit:

            balance = balance + amount
            total_deposit = total_deposit + amount

            transactions.append("Deposited: Rs." + str(amount))

            print("Deposit successful!")
            print("Updated Balance: Rs.", balance)

        else:
            print("Invalid amount or deposit limit exceeded!")

    # Withdrawal operation
    elif choice == "2":

        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0 or amount > withdrawal_limit:
            print("Invalid amount or withdrawal limit exceeded!")

        elif balance - amount < minimum_balance:
            print("Insufficient balance!")
            print("Minimum balance of Rs.500 must be maintained.")

        else:
            balance = balance - amount
            total_withdrawal = total_withdrawal + amount

            transactions.append("Withdrawn: Rs." + str(amount))

            print("Withdrawal successful!")
            print("Remaining Balance: Rs.", balance)

    # Balance inquiry
    elif choice == "3":

        print("Current Account Balance: Rs.", balance)

    # Transaction summary
    elif choice == "4":

        print("\n====== TRANSACTION SUMMARY ======")

        if len(transactions) == 0:
            print("No transactions available.")

        else:
            for transaction in transactions:
                print(transaction)

        print("Total Deposits: Rs.", total_deposit)
        print("Total Withdrawals: Rs.", total_withdrawal)
        print("Available Balance: Rs.", balance)

    # Exit operation
    elif choice == "5":

        print("\nThank you for using our ATM!")
        print("Final Balance: Rs.", balance)
        break

    else:
        print("Invalid choice! Please select 1 to 5.")

