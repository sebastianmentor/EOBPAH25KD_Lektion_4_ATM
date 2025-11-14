from pathlib import Path
import json
import datetime

BANK_FOLDER = Path("bank_data")
ACCOUNTS_FILE = BANK_FOLDER / Path("accounts.json")
TRANSACTIONS_FOLDER = BANK_FOLDER / Path("transactions")

ATM_OFF = 0
ATM_IDLE = 1
ATM_LOGGED_IN = 2

_accounts: dict[str,int] = {}
_atm_state = ATM_OFF
_current_account = None

def _load_accounts() -> bool:
    global _accounts
    try:
        with open(ACCOUNTS_FILE, "r") as f:
            data = json.load(f)

    except FileNotFoundError:
        print("ALL IS WRONG!")

    else:
        if data: _accounts = data

def _save_accounts() -> None:
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump(_accounts, f, indent=4)

def _add_new_account(account_number):
    _accounts[account_number] = 0

def create_new_account(account_number:str) -> bool:
    if account_number not in _accounts: 
        _add_new_account(account_number)
        new_transaction_file = Path(f"{account_number}.txt")
        new_t_path = TRANSACTIONS_FOLDER / new_transaction_file
        new_t_path.touch()
        return True

    return False
    

def log_in(account_number:str) -> bool:
    global _current_account, _atm_state
    if _atm_state != ATM_IDLE: False

    if account_number in _accounts:
        _current_account = account_number
        _atm_state = ATM_LOGGED_IN

        return True
    
    return False

def log_out() -> bool:
    global _current_account, _atm_state

    if _atm_state != ATM_LOGGED_IN: return False

    _current_account = None
    _atm_state = ATM_IDLE

    return True

def show_saldo() -> int|None:
    if _atm_state != ATM_LOGGED_IN: return None
    return _accounts[_current_account]

def deposit(amount:int) -> bool:
    if _atm_state != ATM_LOGGED_IN: return False
    if amount <= 0: return False

    _accounts[_current_account] += amount
    _make_transaction(amount, "deposit")
    return True


def withdraw(amount:int) -> bool:
    if _atm_state != ATM_LOGGED_IN: return False
    if amount <= 0 or _accounts[_current_account]< amount: return False

    _accounts[_current_account] -= amount
    _make_transaction(amount, "withdraw")
    return True


def _make_transaction(amount:int, type:str):
    trans_file = TRANSACTIONS_FOLDER / Path(f"{_current_account}.txt")
    transaction_time = datetime.datetime.now()
    t_time_formated = transaction_time.strftime("%Y/%m/%d - %H:%M:%S")
    with open(trans_file, "a") as f:
        f.write(f"Type: {type:<10}|Amount:{amount:<10}|Time:{t_time_formated}\n")

def get_transactions() -> str|None:
    if _atm_state != ATM_LOGGED_IN: return None
    transactions = ""
    trans_file = TRANSACTIONS_FOLDER / Path(f"{_current_account}.txt")
    with open(trans_file, "r") as f:
        transactions = f.read()

    return transactions

    
def _initilize_atm_config():
    if not BANK_FOLDER.exists():
        BANK_FOLDER.mkdir()
        ACCOUNTS_FILE.touch()
        with open(ACCOUNTS_FILE, "w") as f:
            f.write("{}")
        TRANSACTIONS_FOLDER.mkdir()
        

def start_atm():
    _initilize_atm_config()
    _load_accounts()
    # if fail, rais errror

def shut_down():
    _save_accounts()

def current_state() -> int:
    return _atm_state

if __name__ == "__main__":
    _initilize_atm_config()