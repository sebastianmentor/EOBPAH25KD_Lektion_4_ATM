from my_utlis import check_positiv_integer
import atm

def logged_in_menu():
    while True:
        print("1. Saldo")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transactions")
        print("0. Log out")

        choice = input("Enter choice")        

        if choice == "0": break

        if choice == "1": print(atm.show_saldo())

        if choice == "2":
            try:
                amount = int(input("Enter amount: "))
                check_positiv_integer(amount)

            except ValueError():
                print("Invalid input! Must be a positiv number!")

            else:
                atm.deposit(amount)

        if choice == "3":
            try:
                amount = int(input("Enter amount: "))
                check_positiv_integer(amount)

            except ValueError():
                print("Invalid input! Must be a positiv number!")
                continue

            if (atm.withdraw(amount)):
                print("Succes, now you are a bit poorer!")
            else:
                print("Insufficient founds!! Get more money!")
            
        if choice == "4":
            print(atm.get_transactions())


def main_menue():
    while True:
        print("1. Crate new account")
        print("2. Log in")
        print("0. Exit atm")

        choice = input("Enter choice")
        
        if choice == "0": break

        if choice == "1":
            try:
                new_account_number = int(input("Enter new account nummber:"))
                check_positiv_integer(new_account_number)

            except ValueError:
                print("Invalid input! Must be a positiv number!")
                continue

            if atm.create_new_account(str(new_account_number)):
                print("Account created!")
            else:
                print("Account number already exist!")
            

        if choice == "2":
            account_number = input("Enter account number:")
            if atm.log_in(account_number):
                logged_in_menu()
            else:
                print("Account does not exist!!! Create it maybe?")


def main():
    atm.start_atm()
    main_menue()
    atm.shut_down()



if __name__ == "__main__":
    main()