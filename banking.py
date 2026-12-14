
print("Welcome to Simple Banking")
print("1.Create Account")
print("2.Check Balance")
print("3.Deposit")
print("4.Withdraw")
print("5.Account Information")
print("6.Exit")

name = None
balance = 1000

def create_account():
    global name
    global  balance
    name = input("Enter your name: ")
    print(f"{name}, your account has been created successfully. Balance: {balance}")
    return name, balance

def deposit():
    global balance
    amount = float(input("Enter the amount to deposit: "))
    balance += amount
    print(f"Deposit successful. New balance: {balance}") 
    return balance   

def withdraw():
    global balance
    amount = float(input("Enter the amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print(f"Withdrawal successful. New balance: {balance}")
    else:
        print("Insufficient funds.")
    return balance

def account_information():
    print("---- Account Information ----")
    print(f"Name: {name}")
    print(f"Balance: {balance}")

def check_balance():
    global balance
    print(f"Your current balance is: {balance}")

def exit():
    print("Thank you for using Simple Banking. Goodbye!")
    
def option():
    while True:
        option = input("Select an option from 1 to 6: ")
        if option == '1':
            create_account()
        elif option == '2':
            check_balance()
        elif option == '3':
            deposit()
        elif option == '4':
            withdraw()
        elif option == '5':
            account_information()
        elif option == '6':
            exit()
            break
            
        else:
            print("Invalid choice. Please try again.")
print(option())

