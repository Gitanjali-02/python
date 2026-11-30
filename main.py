import random
import threading
from datetime import date


# ===== Q9: custom exception ===================================================
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"Insufficient funds: balance {balance}, requested {amount}")
        self.balance = balance
        self.amount = amount


# ===== Q1, Q3, Q4, Q7: BankAccount ============================================
class BankAccount:
    count = 0                                                   # Q7: class data

    def __init__(self, acc_no, holder, balance=0, opened_on=None):   # Q1: constructor
        self.acc_no = acc_no
        self.holder = holder
        self.__balance = 0
        self.balance = balance                                  # goes through the setter
        self.opened_on = opened_on or date.today()              # Q7
        self.pin = random.randint(1000, 9999)                   # Q7
        BankAccount.count += 1

    @property                                                   # Q3: getter
    def balance(self):
        return self.__balance

    @balance.setter                                             # Q3: setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = value

    # Q4: business logic
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:
            raise InsufficientFundsError(self.__balance, amount)    # Q9
        self.__balance -= amount

    def add_interest(self, rate):
        interest = self.__balance * rate / 100
        self.__balance += interest
        return interest

    def account_age_days(self, today):                          # Q7
        return (today - self.opened_on).days

    @classmethod                                                # Q7: class method
    def total_accounts(cls):
        return cls.count

    def display(self):                                          # Q2
        print(f"Acc {self.acc_no} | {self.holder:<8} | balance = {self.balance}")


a1 = BankAccount(101, "Amit", 10000)
a2 = BankAccount(102, "Neeta", 2500)
print("--- Q2 ---")
a1.display()
a2.display()

print("--- Q3 ---")
a1.balance = 12000
print("Balance:", a1.balance)
try:
    a1.balance = -5
except ValueError as e:
    print("Error:", e)

print("--- Q4 ---")
a1.deposit(3000)
a1.withdraw(1000)
print("After deposit 3000 and withdraw 1000:", a1.balance)
print("Interest at 5%:", a1.add_interest(5), "| new balance:", a1.balance)


# ===== Q5: Bank (container + delegation) ======================================
class Bank:
    def __init__(self, name):
        self.name = name
        self.__accounts = {}

    def open_account(self, account):
        self.__accounts[account.acc_no] = account

    def find(self, acc_no):
        return self.__accounts.get(acc_no)

    def transfer(self, from_no, to_no, amount):
        src, dst = self.find(from_no), self.find(to_no)
        src.withdraw(amount)                                    # delegation
        dst.deposit(amount)

    def total_deposits(self):
        return sum(a.balance for a in self.__accounts.values())

    def show_all(self):
        print("Bank:", self.name)
        for a in self.__accounts.values():
            a.display()


print("--- Q5 ---")
bank = Bank("IMCC Bank")
bank.open_account(a1)
bank.open_account(a2)
bank.transfer(101, 102, 2000)
bank.show_all()
print("Total deposits:", bank.total_deposits())

# ===== Q6: exception handling =================================================
print("--- Q6 ---")
for raw in ("500", "abc", "-50", "999999"):
    try:
        amount = float(raw)
        a2.withdraw(amount)
    except InsufficientFundsError as e:                         # Q9 in action
        print("Declined:", e)
    except ValueError as e:
        print("Invalid input:", e)
    else:
        print("Withdrew", amount, "| balance:", a2.balance)
    finally:
        print("Transaction ended")

# ===== Q7: random and datetime ================================================
print("--- Q7 ---")
old = BankAccount(105, "Meera", 100, opened_on=date(2024, 1, 15))
print("PIN is 4 digits:", 1000 <= a1.pin <= 9999)
print("Meera opened on:", old.opened_on)
print("Account age on 2026-01-15:", old.account_age_days(date(2026, 1, 15)), "days")
print("Accounts created:", BankAccount.total_accounts())


# ===== Q8: inheritance ========================================================
class SavingsAccount(BankAccount):
    MIN_BALANCE = 1000

    def __init__(self, acc_no, holder, balance=0, rate=4):
        super().__init__(acc_no, holder, balance)
        self.rate = rate

    def withdraw(self, amount):                                 # override
        if self.balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(self.balance, amount)
        super().withdraw(amount)


class CurrentAccount(BankAccount):
    FEE = 10

    def withdraw(self, amount):                                 # override
        super().withdraw(amount + self.FEE)                     # every withdrawal costs Rs 10 extra


print("--- Q8 ---")
s = SavingsAccount(201, "Ravi", 5000)
try:
    s.withdraw(4500)
except InsufficientFundsError as e:
    print("Savings blocked:", e)
s.withdraw(3000)
print("Savings balance:", s.balance)
c = CurrentAccount(301, "Tina", 1000)
c.withdraw(500)
print("Current balance after withdrawing 500 (+10 fee):", c.balance)
print(isinstance(s, BankAccount), issubclass(CurrentAccount, BankAccount))

# ===== Q9 shown above: custom exception =======================================
print("--- Q9 ---")
try:
    a2.withdraw(10**6)
except InsufficientFundsError as e:
    print(e)
    print("Short by:", e.amount - e.balance)

# ===== Q10: threads with Lock =================================================
shared = BankAccount(900, "Shared", 0)
lock = threading.Lock()


def deposit_many(times, amount):
    for _ in range(times):
        with lock:
            shared.deposit(amount)


print("--- Q10 ---")
threads = [threading.Thread(target=deposit_many, args=(1000, 10), name=f"Teller-{i}") for i in range(1, 6)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Expected 50000, got", shared.balance)
