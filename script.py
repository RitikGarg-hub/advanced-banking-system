"""
Advanced Banking System - v1.0
A secure, persistent, console-based banking simulation.
Built with: Python 3.x, OOP, JSON, datetime, os modules.
"""

import json
import os
from datetime import datetime


DB_FILE = "bank_data.json"


class Bank:
    """Main class encapsulating all banking operations."""

    def __init__(self):
        """Initialize bank and load or create the database."""
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r") as f:
                self.data = json.load(f)
        else:
            self.data = {}
            self._save()

    # ──────────────────────────── Persistence ────────────────────────────

    def _save(self):
        """Persist in-memory data to JSON file."""
        with open(DB_FILE, "w") as f:
            json.dump(self.data, f, indent=4)

    # ──────────────────────────── Account Creation ───────────────────────

    def create_account(self):
        """Register a new customer account."""
        print("\n── Create New Account ──")
        name = input("Enter your full name: ").strip()
        account_id = input("Choose an Account ID: ").strip()
        password = input("Set a password: ").strip()
        initial_deposit = input("Initial deposit amount (₹): ").strip()

        if not name or not account_id or not password:
            print("❌ Name, Account ID, and password cannot be empty.")
            return

        # Identity integrity check — prevent duplicate IDs
        if account_id in self.data:
            print("❌ Account ID already exists. Please choose a different one.")
            return

        try:
            amount = float(initial_deposit)
            if amount < 0:
                raise ValueError
        except ValueError:
            print("❌ Invalid deposit amount.")
            return

        self.data[account_id] = {
            "name": name,
            "password": password,
            "balance": amount,
            "transactions": [
                {
                    "type": "Account Created",
                    "amount": amount,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                }
            ],
        }
        self._save()
        print(f"✅ Account created successfully! Welcome, {name}.")

    # ──────────────────────────── Authentication ─────────────────────────

    def login(self):
        """Authenticate a customer and route to their menu."""
        print("\n── Customer Login ──")
        account_id = input("Account ID: ").strip()
        password = input("Password: ").strip()

        # Strict string matching with whitespace-stripped inputs
        if account_id not in self.data:
            print("❌ Account not found.")
            return

        if self.data[account_id]["password"] != password:
            print("❌ Incorrect password.")
            return

        print(f"\n✅ Welcome back, {self.data[account_id]['name']}!")
        self._customer_menu(account_id)

    # ──────────────────────────── Customer Menu ──────────────────────────

    def _customer_menu(self, account_id):
        """Interactive menu for a logged-in customer."""
        while True:
            print("\n── Your Account ──")
            print("  1. Deposit")
            print("  2. Withdraw")
            print("  3. Check Balance")
            print("  4. Transaction History")
            print("  5. Logout")
            choice = input("Select option: ").strip()

            if choice == "1":
                self.deposit(account_id)
            elif choice == "2":
                self.withdraw(account_id)
            elif choice == "3":
                self.check_balance(account_id)
            elif choice == "4":
                self.transaction_history(account_id)
            elif choice == "5":
                print("👋 Logged out successfully.")
                break
            else:
                print("❌ Invalid option. Try again.")

    # ──────────────────────────── Fund Operations ────────────────────────

    def deposit(self, account_id):
        """Add funds to the account balance."""
        print("\n── Deposit ──")
        try:
            amount = float(input("Enter deposit amount (₹): ").strip())
            if amount <= 0:
                raise ValueError
        except ValueError:
            print("❌ Please enter a valid positive amount.")
            return

        self.data[account_id]["balance"] += amount
        self._log_transaction(account_id, "Deposit", amount)
        self._save()
        print(f"✅ ₹{amount:,.2f} deposited. New balance: ₹{self.data[account_id]['balance']:,.2f}")

    def withdraw(self, account_id):
        """Deduct funds after balance validation (atomic verification)."""
        print("\n── Withdraw ──")
        try:
            amount = float(input("Enter withdrawal amount (₹): ").strip())
            if amount <= 0:
                raise ValueError
        except ValueError:
            print("❌ Please enter a valid positive amount.")
            return

        balance = self.data[account_id]["balance"]

        # Atomic balance check — prevents overdrafts
        if balance >= amount:
            self.data[account_id]["balance"] -= amount
            self._log_transaction(account_id, "Withdrawal", amount)
            self._save()
            print(f"✅ ₹{amount:,.2f} withdrawn. Remaining balance: ₹{self.data[account_id]['balance']:,.2f}")
        else:
            print(f"❌ Insufficient funds. Available balance: ₹{balance:,.2f}")

    def check_balance(self, account_id):
        """Display the current account balance."""
        balance = self.data[account_id]["balance"]
        name = self.data[account_id]["name"]
        print(f"\n── Balance for {name} ──")
        print(f"  Current Balance: ₹{balance:,.2f}")

    # ──────────────────────────── Transaction History ────────────────────

    def transaction_history(self, account_id):
        """Print a chronological log of all transactions."""
        transactions = self.data[account_id]["transactions"]
        name = self.data[account_id]["name"]
        print(f"\n── Transaction History for {name} ──")
        if not transactions:
            print("  No transactions found.")
            return
        for i, txn in enumerate(transactions, 1):
            print(f"  {i}. [{txn['timestamp']}] {txn['type']:20s}  ₹{txn['amount']:,.2f}")

    def _log_transaction(self, account_id, txn_type, amount):
        """Append a timestamped transaction record."""
        self.data[account_id]["transactions"].append(
            {
                "type": txn_type,
                "amount": amount,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        )

    # ──────────────────────────── Admin Panel ────────────────────────────

    def admin_panel(self):
        """Dedicated interface for system administrators."""
        print("\n── Admin Login ──")
        username = input("Admin username: ").strip()
        password = input("Admin password: ").strip()

        # Hardcoded admin credentials (for demo; use env vars in production)
        if username != "admin" or password != "admin123":
            print("❌ Invalid admin credentials.")
            return

        print("\n✅ Admin access granted.")
        while True:
            print("\n── Admin Control Panel ──")
            print("  1. View All Accounts")
            print("  2. View Account Details")
            print("  3. System Health")
            print("  4. Exit Admin Panel")
            choice = input("Select option: ").strip()

            if choice == "1":
                self._admin_view_all()
            elif choice == "2":
                self._admin_view_account()
            elif choice == "3":
                self._system_health()
            elif choice == "4":
                print("👋 Exiting admin panel.")
                break
            else:
                print("❌ Invalid option.")

    def _admin_view_all(self):
        """List all registered accounts."""
        print("\n── All Accounts ──")
        if not self.data:
            print("  No accounts in system.")
            return
        print(f"  {'Account ID':<20} {'Name':<25} {'Balance':>15}")
        print("  " + "-" * 62)
        for acc_id, info in self.data.items():
            print(f"  {acc_id:<20} {info['name']:<25} ₹{info['balance']:>14,.2f}")

    def _admin_view_account(self):
        """Show full details for a specific account."""
        acc_id = input("Enter Account ID: ").strip()
        if acc_id not in self.data:
            print("❌ Account not found.")
            return
        info = self.data[acc_id]
        print(f"\n  Name    : {info['name']}")
        print(f"  Balance : ₹{info['balance']:,.2f}")
        print(f"  Transactions ({len(info['transactions'])}):")
        for txn in info["transactions"]:
            print(f"    [{txn['timestamp']}] {txn['type']:20s}  ₹{txn['amount']:,.2f}")

    def _system_health(self):
        """Display aggregate system statistics."""
        total_accounts = len(self.data)
        total_balance = sum(v["balance"] for v in self.data.values())
        total_transactions = sum(len(v["transactions"]) for v in self.data.values())
        db_size = os.path.getsize(DB_FILE) if os.path.exists(DB_FILE) else 0
        print("\n── System Health ──")
        print(f"  Total Accounts     : {total_accounts}")
        print(f"  Total Balance      : ₹{total_balance:,.2f}")
        print(f"  Total Transactions : {total_transactions}")
        print(f"  Database Size      : {db_size} bytes")
        print(f"  DB File            : {os.path.abspath(DB_FILE)}")


# ──────────────────────────── Main Menu ──────────────────────────────────

def main():
    bank = Bank()
    print("=" * 50)
    print("   Advanced Banking System  v1.0")
    print("   Secure • Persistent • Console-Based")
    print("=" * 50)

    while True:
        print("\n── Main Menu ──")
        print("  1. Create Account")
        print("  2. Login")
        print("  3. Admin Panel")
        print("  4. Exit")
        choice = input("Select option: ").strip()

        if choice == "1":
            bank.create_account()
        elif choice == "2":
            bank.login()
        elif choice == "3":
            bank.admin_panel()
        elif choice == "4":
            print("\n👋 Thank you for using the Advanced Banking System. Goodbye!")
            break
        else:
            print("❌ Invalid option. Please try again.")


if __name__ == "__main__":
    main()