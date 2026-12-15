print("Welcome to Simple Banking")
print("1.Create Account")
print("2.Check Balance")
print("3.Deposit")
print("4.Withdraw")
print("5.Account Information")
print("6.Exit")

name = None
balance = None

def create_account():
    global name
    global  balance
    balance = 1000
    name = input("Enter your name: ")
    print(f"{name}, your account has been created successfully. Balance: {balance}")
    return name, balance

def deposit():
    global balance
    if balance is None:
        print("You need to create an account first.Select option 1 to create an account.")
        return
    amount = float(input("Enter the amount to deposit: "))
    balance += amount
    if amount > 0:
        print(f"Deposit successful. New balance: {balance}")
        return amount
    else:
        print("Invalid deposit amount. Please enter a value greater than 0.")
        return balance
    
def withdraw():
    global balance
    if balance is None:
        print("You need to create an account first.Select option 1 to create an account.")
        return
    amount = float(input("Enter the amount to withdraw: "))
    if amount <= 0:
        print("Invalid withdrawal amount. Please enter a value greater than 0.")
        return balance  

    if amount <= balance:
        balance -= amount
        print(f"Withdrawal successful. New balance: {balance}")
    else:
        print("Insufficient funds.")
    return balance

def account_information():
    if name is None or balance is None:
        print("You need to create an account first.Select option 1 to create an account.")
        return
    print("---- Account Information ----")
    print(f"Name: {name}")
    print(f"Balance: {balance}")

def check_balance():
    global balance
    if balance is None:
        print("You need to create an account first.Select option 1 to create an accoun.")
        return
    print(f"Your current balance is: {balance}")

def quit_program():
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
            quit_program()
            break
            
        else:
            print("Invalid choice. Please try again.")
print(option())

