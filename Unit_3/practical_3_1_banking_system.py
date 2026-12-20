# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 3
# Question Number: 3.1

"""Multi-Account Banking Application demonstrating encapsulation, class/static methods."""

from datetime import datetime


class BankAccount:
    """Represents a bank account with encapsulated balance and transaction logging."""

    total_accounts: int = 0
    interest_rate: float = 0.045

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0) -> None:
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be 6-12 uppercase alphanumeric characters.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number: str = account_number.strip().upper()
        self.holder_name: str = holder_name.strip()
        self.__balance: float = float(initial_balance)
        self.transactions: list[str] = []
        BankAccount.total_accounts += 1
        self._log_transaction(f"Account opened with balance INR {self.__balance:.2f}")

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        """Validate that an account number is 6-12 alphanumeric characters."""
        cleaned = acc_no.strip().upper()
        return 6 <= len(cleaned) <= 12 and cleaned.isalnum()

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        """Update the bank-wide annual interest rate (expressed as decimal, e.g. 0.05)."""
        if not (0.0 <= new_rate <= 0.25):
            raise ValueError("Interest rate must be between 0.00 (0%) and 0.25 (25%).")
        cls.interest_rate = new_rate

    def _log_transaction(self, description: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{timestamp}] {description}")

    def get_account_number(self) -> str:
        """Return the protected account number."""
        return self._account_number

    def get_balance(self) -> float:
        """Return the private account balance safely."""
        return self.__balance

    def deposit(self, amount: float) -> None:
        """Deposit a positive amount into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log_transaction(f"Deposited INR {amount:.2f} | Balance: INR {self.__balance:.2f}")

    def withdraw(self, amount: float) -> None:
        """Withdraw funds while enforcing overdraft protection."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError(
                f"Overdraft blocked: requested INR {amount:.2f}, available INR {self.__balance:.2f}."
            )
        self.__balance -= amount
        self._log_transaction(f"Withdrew INR {amount:.2f} | Balance: INR {self.__balance:.2f}")

    def transfer(self, target_account: "BankAccount", amount: float) -> None:
        """Transfer funds atomically from this account to another BankAccount object."""
        if target_account is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        target_account.deposit(amount)
        self._log_transaction(
            f"Transferred INR {amount:.2f} to {target_account.get_account_number()}"
        )
        target_account._log_transaction(
            f"Received INR {amount:.2f} from {self._account_number}"
        )

    def apply_annual_interest(self) -> float:
        """Credit annual interest using the class-level interest rate."""
        interest = round(self.__balance * BankAccount.interest_rate, 2)
        if interest > 0:
            self.__balance += interest
            self._log_transaction(
                f"Interest credited ({BankAccount.interest_rate * 100:.2f}%): "
                f"INR {interest:.2f} | Balance: INR {self.__balance:.2f}"
            )
        return interest

    def display_summary(self) -> str:
        """Format account summary details."""
        return (
            f"Acc#: {self._account_number} | Holder: {self.holder_name} | "
            f"Balance: INR {self.__balance:.2f}"
        )


def get_account(accounts: dict[str, BankAccount], prompt: str) -> BankAccount | None:
    """Look up an account by number from the in-memory registry."""
    acc_no = input(prompt).strip().upper()
    account = accounts.get(acc_no)
    if account is None:
        print(f"Account '{acc_no}' not found.")
    return account


def main() -> None:
    """Run the interactive multi-account banking CLI."""
    accounts: dict[str, BankAccount] = {}

    while True:
        print("\n=== Multi-Account Banking Application ===")
        print(
            f"Active Accounts: {BankAccount.total_accounts} | "
            f"Interest Rate: {BankAccount.interest_rate * 100:.2f}%"
        )
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw (with Overdraft Protection)")
        print("4. Transfer Between Accounts")
        print("5. View Account Details & Transaction History")
        print("6. Update Bank Interest Rate (@classmethod)")
        print("7. Apply Interest & List All Accounts")
        print("8. Exit")

        try:
            choice = input("Choose an option (1-8): ").strip()
        except EOFError:
            break

        try:
            if choice == "1":
                acc_no = input("Enter Account Number (6-12 alphanumeric, e.g. ACC1001): ").strip().upper()
                if acc_no in accounts:
                    print("Account number already exists.")
                    continue
                holder = input("Enter Account Holder Name: ").strip()
                opening = float(input("Enter Initial Deposit (INR): ").strip())
                accounts[acc_no] = BankAccount(acc_no, holder, opening)
                print(f"Created -> {accounts[acc_no].display_summary()}")
            elif choice == "2":
                acc = get_account(accounts, "Enter Account Number: ")
                if acc:
                    amt = float(input("Enter Deposit Amount (INR): ").strip())
                    acc.deposit(amt)
                    print(f"Success -> {acc.display_summary()}")
            elif choice == "3":
                acc = get_account(accounts, "Enter Account Number: ")
                if acc:
                    amt = float(input("Enter Withdrawal Amount (INR): ").strip())
                    acc.withdraw(amt)
                    print(f"Success -> {acc.display_summary()}")
            elif choice == "4":
                src = get_account(accounts, "Enter Source Account Number: ")
                if not src:
                    continue
                dst = get_account(accounts, "Enter Target Account Number: ")
                if not dst:
                    continue
                amt = float(input("Enter Transfer Amount (INR): ").strip())
                src.transfer(dst, amt)
                print("Transfer completed.")
                print("  Source ->", src.display_summary())
                print("  Target ->", dst.display_summary())
            elif choice == "5":
                acc = get_account(accounts, "Enter Account Number: ")
                if acc:
                    print("\n" + acc.display_summary())
                    print("Transaction History:")
                    for entry in acc.transactions:
                        print("  " + entry)
            elif choice == "6":
                pct = float(input("Enter new annual interest rate (% e.g. 5.5): ").strip())
                BankAccount.update_interest_rate(pct / 100.0)
                print(f"Updated bank interest rate to {BankAccount.interest_rate * 100:.2f}%.")
            elif choice == "7":
                if not accounts:
                    print("No accounts registered yet.")
                    continue
                print("\n--- All Accounts (Post Annual Interest Preview/Credit) ---")
                for acc in accounts.values():
                    credited = acc.apply_annual_interest()
                    print(f"{acc.display_summary()} (Credited: INR {credited:.2f})")
            elif choice == "8":
                print("Exiting Banking Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1-8.")
        except ValueError as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
