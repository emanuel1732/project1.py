def display_menu():
    print("____________________Available options______________________")
    print("1. Create an account with an initial balance of Ksh 1,000")
    print("2. Check  account balance ")
    print("3. Deposit money")
    print("4. Withdraw money")
    print("5. View their account details")
    print("___________________________________________________________")
print(display_menu())

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
balance = input("Enter initial balance(1000 or exceeding):  ")

def  check_balance():
    return balance
check_balance()

def add_money_to_account():
    global balance
    deposit = input("Enter amount you intent to deposit: ")
    balance = deposit + balance
    return balance
add_money_to_account()
print(f"{first_name} {last_name} your balance now is {balance}")

def deduct_money_from_account():
    withdraw = input("Enter amount you intent to withdraw(no negative withdrawal or cannot withdrawals): ")
    global balance
    balance =  withdraw
    return balance

deduct_money_from_account()
print(f"{first_name} {last_name} your balance is now {balance}")

def account_info():
    global first_name, last_name,balance
    print(f"Hello {first_name} {last_name} you current account balance is {balance}")
account_info()