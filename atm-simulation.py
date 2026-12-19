#! تنبيه: النسخة المعدلة من برنامج الصراف الآلي (ATM) باستخدام مكتبة decimal لضمان دقة العمليات المالية
from decimal import Decimal, InvalidOperation

correct_pin = "1234"
max_attempts = 3
attempts = 0
authenticated = False

while attempts < max_attempts:
    pin = input("Enter PIN: ").strip()
    if pin == correct_pin:
        authenticated = True
        print("Welcome! PIN verified.")
        break
    attempts += 1
    remaining = max_attempts - attempts
    if remaining > 0:
        print(f"Wrong PIN. Remaining attempts: {remaining}")

if not authenticated:
    print("Invalid PIN. Maximum attempts exceeded.")
else:
    balance = Decimal("1000.00")
    while True:
        print("\n1. Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Choose: ").strip()

        match choice:
            case "1":
                print("Current balance check")
                print(f"Balance: {balance:.2f}")
                print("THANK YOU FOR USING OUR ATM")

            case "2":
                print("Deposit operation")
                try:
                    amount = Decimal(input("Amount: ").strip())
                except InvalidOperation:
                    print("Invalid input. Please enter a numeric amount.")
                    continue

                if not amount.is_finite() or amount <= Decimal("0"):
                    print("Invalid amount. Amount must be greater than zero.")
                else:
                    balance += amount
                    print(f"Deposited: {amount:.2f} | New balance: {balance:.2f}")
                    print("ALL DONE\nTHANK YOU FOR USING OUR ATM")

            case "3":
                print("Withdraw operation")
                try:
                    amount = Decimal(input("Amount: ").strip())
                except InvalidOperation:
                    print("Invalid input. Please enter a numeric amount.")
                    continue

                if not amount.is_finite() or amount <= Decimal("0"):
                    print("Invalid amount. Amount must be greater than zero.")
                elif amount > balance:
                    print("Insufficient funds.")
                else:
                    balance -= amount
                    print(f"Withdrew: {amount:.2f} | Remaining balance: {balance:.2f}")
                    print("ALL DONE\nTHANK YOU FOR USING OUR ATM")

            case "4":
                print("Session termination")
                print("Goodbye!")
                break

            case _:
                print("Invalid choice. Please select a number from 1 to 4.")