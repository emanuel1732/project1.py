def display_menu():
    print("Create an account with an initial balance of Ksh 1,000")
    print("Check their account balance ")
    print("Deposit money")
    print("Withdraw money")
    print("View their account details")
print(display_menu())

account ={

}
#creating an account
name = input("Enter your name: ")
initial_balance = input("Enter initial balance(1000 or above): ")
deposit = input("Enter amount to be deposited: ")
withdrawal = input("Enter amount to be withdrawn: ")

def check_balance():
    print(f"{name}, your account balance is kshs.{initial_balance}")
check_balance()

def deposits():
    deposit = input("Enter amount to be deposited: ")
    #current_balance = deposit + initial_balance
    print(f"{name}, you balance is now kshs.{deposit}")
deposits()

def withdraw():
    withdrawal = input("Enter amount to be withdrawn: ")
    balance = initial_balance - withdrawal
    print(f"{name}, you balance is now{balance}")
withdraw()

def account_info():
    balance = initial_balance + deposit - withdrawal
    print(f"{name} your account balance is ksh.{balance}")
account_info()