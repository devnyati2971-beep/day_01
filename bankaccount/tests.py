from decimal import Decimal

from django.test import SimpleTestCase

from .views import (
    BankAccount,
    CurrentAccount,
    InsufficientFundsError,
    InvalidAmountError,
    MinimumBalanceError,
    SavingsAccount,
)


class BankAccountTests(SimpleTestCase):
    def test_deposit_and_withdraw_update_balance_and_history(self):
        account = BankAccount("1", "Alice", Decimal("100.00"))

        self.assertEqual(account.deposit("25.50"), Decimal("125.50"))
        self.assertEqual(account.withdraw("30.25"), Decimal("95.25"))

        history = account.get_transaction_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0].transaction_type, "DEPOSIT")
        self.assertEqual(history[1].transaction_type, "WITHDRAWAL")

    def test_invalid_amount_is_rejected(self):
        account = BankAccount("1", "Alice", Decimal("100.00"))

        for amount in (0, -1, True, "not-a-number", float("inf")):
            with self.subTest(amount=amount):
                with self.assertRaises(InvalidAmountError):
                    account.deposit(amount)

    def test_savings_account_preserves_minimum_balance(self):
        account = SavingsAccount("2", "Bob", Decimal("5000.00"), Decimal("0.05"))

        with self.assertRaises(MinimumBalanceError):
            account.withdraw("4001")

        self.assertEqual(account.balance, Decimal("5000.00"))

    def test_current_account_can_use_overdraft_limit(self):
        account = CurrentAccount("3", "Company", Decimal("5000.00"))

        self.assertEqual(account.withdraw("8000"), Decimal("-3000.00"))
        with self.assertRaises(InsufficientFundsError):
            account.withdraw("8001")
