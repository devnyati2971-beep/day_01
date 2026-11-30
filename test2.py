from decimal import Decimal, InvalidOperation
from datetime import datetime


# ---------------- CUSTOM EXCEPTIONS ----------------

class InvalidAmountError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


class MinimumBalanceError(Exception):
    pass


# ---------------- TRANSACTION CLASS ----------------

class Transaction:
    def __init__(self, transaction_type: str, amount: Decimal):
        self.transaction_type = transaction_type
        self.amount = amount
        self.timestamp = datetime.now()

    def __str__(self):
        return (
            f"{self.transaction_type}Rs. {self.amount:.2f} | {self.timestamp}")


# ---------------- BANK ACCOUNT CLASS ----------------

class BankAccount:
    def __init__(
        self,
        account_number: str,
        account_holder: str,
        balance: Decimal
    ):
        if not isinstance(account_number, str) or not account_number.strip():
            raise ValueError("Account number is required.")
        if not isinstance(account_holder, str) or not account_holder.strip():
            raise ValueError("Account holder is required.")

        balance = self._validate_amount(balance, allow_zero=True)

        self.account_number = account_number.strip()
        self.account_holder = account_holder.strip()
        self.__balance = balance
        self.__transactions = []

    @staticmethod
    def _validate_amount(amount, allow_zero=False):
        try:
            if isinstance(amount, bool):
                raise InvalidAmountError("Amount must be numeric.")

            amount = Decimal(str(amount))

            if not amount.is_finite():
                raise InvalidAmountError("Amount must be finite.")

            if amount < 0 or (not allow_zero and amount == 0):
                raise InvalidAmountError("Invalid amount.")

            return amount

        except (InvalidOperation, TypeError, ValueError):
            raise InvalidAmountError("Please provide a valid amount.")

    # Encapsulation using property
    @property
    def balance(self):
        return self.__balance

    def _add_transaction(self, transaction_type, amount):
        transaction = Transaction(transaction_type, amount)
        self.__transactions.append(transaction)

    def deposit(self, amount):
        amount = self._validate_amount(amount)

        self.__balance += amount
        self._add_transaction("DEPOSIT", amount)
        return self.balance

    def withdraw(self, amount):
        amount = self._validate_amount(amount)

        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient funds.")

        self._complete_withdrawal(amount)
        return self.balance

    def get_transaction_history(self):
        return tuple(self.__transactions)

    def _complete_withdrawal(self, amount):
        self.__balance -= amount
        self._add_transaction("WITHDRAWAL", amount)
        return self.balance


# ---------------- SAVINGS ACCOUNT CLASS ----------------

class SavingsAccount(BankAccount):
    MINIMUM_BALANCE = Decimal("1000.00")

    def __init__(
        self,
        account_number,
        account_holder,
        balance,
        interest_rate
    ):
        super().__init__(account_number, account_holder, balance)

        interest_rate = self._validate_amount(
            interest_rate,
            allow_zero=True
        )

        if interest_rate > 1:
            raise ValueError("Interest rate must not exceed 100%.")

        self.interest_rate = interest_rate

        if self.balance < self.MINIMUM_BALANCE:
            raise MinimumBalanceError(
                "Savings account requires a minimum balance of Rs. 1000."
            )

    def calculate_interest(self):
        return self.balance * self.interest_rate

    # Method overriding
    def withdraw(self, amount):
        amount = self._validate_amount(amount)

        if self.balance - amount < self.MINIMUM_BALANCE:
            raise MinimumBalanceError(
                "Balance cannot go below Rs. 1000."
            )

        super().withdraw(amount)
        return self.balance


# ---------------- CURRENT ACCOUNT CLASS ----------------

class CurrentAccount(BankAccount):
    OVERDRAFT_LIMIT = Decimal("10000.00")

    def withdraw(self, amount):
        amount = self._validate_amount(amount)

        if self.balance - amount < -self.OVERDRAFT_LIMIT:
            raise InsufficientFundsError(
                "Overdraft limit exceeded."
            )

        self._complete_withdrawal(amount)
        return self.balance