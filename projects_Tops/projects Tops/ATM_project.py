
import random
from datetime import datetime

# Store all customer accounts
customers = {}

# Main ATM Program
while True:


    print("       WELCOME TO SMART ATM"      )

    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n--- CREATE NEW ACCOUNT ---")

        name = input("Enter your name: ")

        account_number = str(random.randint(10000, 99999))

        pin = input("Create 4-digit ATM PIN: ")

        if len(pin) != 4 or not pin.isdigit():
            print("Invalid PIN! Please enter 4 digits.")
            continue

        if account_number in customers:
            print("Account creation failed. Try again.")
            continue

        customer = {
            "name": name,
            "account": account_number,
            "pin": pin,
            "balance": 0.0,
            "history": []
        }

        customers[account_number] = customer

        print("\nAccount Created Successfully!")
        print("Your Account Number:", account_number)

    elif choice == "2":

        print("\n--- ATM LOGIN ---")

        account_number = input("Enter Account Number: ")
        pin = input("Enter ATM PIN: ")

        if account_number in customers:

            customer = customers[account_number]

            if customer["pin"] == pin:

                print("\nLogin Successful!")
                print("Welcome", customer["name"])

                while True:

                    print("\n========== ATM MENU ==========")
                    print("1. Check Balance")
                    print("2. Deposit Money")
                    print("3. Withdraw Money")
                    print("4. Money Transfer")
                    print("5. Mini Statement")
                    print("6. Change ATM PIN")
                    print("7. Account Details")
                    print("8. Logout")

                    option = input("\nEnter your choice: ")

                    if option == "1":

                        print("Your Balance:", customer["balance"])
                    
                    elif option == "2":
                        amount = float(input("Enter deposit amount: "))

                        if amount > 0:
                            customer["balance"] += amount
                            customer["history"].append(
                                f"Deposit: +{amount}")
                            print("Money Deposited Successfully!")

                        else:
                            print("Invalid Amount!")

                    
                    elif option == "3":

                        amount = float(input("Enter withdrawal amount: "))

                        if amount <= 0:
                            print("Invalid Amount!")

                        elif amount <= customer["balance"]:

                            customer["balance"] -= amount

                            customer["history"].append(
                                f"Withdraw: -{amount}")
                            print("Please Collect Your Cash!")

                        else:
                            print("Insufficient Balance!")

                    elif option == "4":
                        receiver = input("Enter Receiver Account Number: ")
                        amount = float(input("Enter transfer amount: "))

                        if receiver in customers and receiver != account_number:

                            if amount > 0 and amount <= customer["balance"]:
                                customer["balance"] -= amount
                                customers[receiver]["balance"] += amount
                                customer["history"].append(
                                    f"Transfer: -{amount} to {receiver}")

                                customers[receiver]["history"].append(
                                    f"Received: +{amount} from {account_number}"
                                )

                                print("Money Transferred Successfully!")

                            else:
                                print("Invalid Amount or Insufficient Balance!")

                        else:
                            print("Invalid Receiver Account!")

                    
                    elif option == "5":

                        print("\n--- MINI STATEMENT ---")

                        if len(customer["history"]) == 0:
                            print("No Transactions Yet!")

                        else:
                            for transaction in customer["history"]:
                                print(transaction)

                    
                    elif option == "6":

                        old_pin = input("Enter Old PIN: ")

                        if old_pin == customer["pin"]:

                            new_pin = input("Enter New 4-digit PIN: ")

                            if len(new_pin) == 4 and new_pin.isdigit():

                                customer["pin"] = new_pin

                                print("PIN Changed Successfully!")

                            else:
                                print("Invalid New PIN!")

                        else:
                            print("Incorrect Old PIN!")

                    
                    elif option == "7":

                        print("\n--- ACCOUNT DETAILS ---")

                        print("Name:", customer["name"])
                        print("Account Number:", customer["account"])
                        print("Balance:", customer["balance"])

                    
                    elif option == "8":

                        print("Logged Out Successfully!")
                        break

                    else:
                        print("Invalid Choice!")

            else:
                print("Incorrect ATM PIN!")

        else:
            print("Account Not Found!")


    elif choice == "3":

        print("Thank You For Using ATM!")
        break

    else:
        print("Invalid Choice!")
