#ATM WITHDRAWAL SYSTEM
def atm_withdrawal():
    balance = 10000

    while True:
        try:
            print("\nCurrent Balance:", balance)
            amount = input("Enter withdrawal amount (or type 'exit' to quit): ")

            if amount.lower() == "exit":
                print("Thank you for using ATM.")
                break

            amount = float(amount)

            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            if amount > balance:
                raise Exception("Insufficient balance.")

            balance -= amount
            print("Withdrawal successful!")
            print("Remaining Balance:", balance)

        except ValueError as ve:
            print("Invalid Input:", ve)

        except Exception as e:
            print("Error:", e)

atm_withdrawal()