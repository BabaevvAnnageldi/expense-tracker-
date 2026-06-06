"""
Expense Tracker
---------------
A command-line application to track income and expenses with SQLite database.
Features: Add transactions, view history, generate reports, and analyze spending.

Author: Annageldi Babayev
GitHub: https://github.com/BabaevvAnnageldi
"""

import sqlite3
from datetime import datetime, timedelta
from typing import Optional
from dataclasses import dataclass
from enum import Enum


class TransactionType(Enum):
    """Transaction type enumeration."""
    INCOME = "income"
    EXPENSE = "expense"


@dataclass
class Transaction:
    """Represents a financial transaction."""
    id: int
    type: TransactionType
    amount: float
    category: str
    description: str
    date: str


class ExpenseTracker:
    """
    A personal finance tracker with SQLite storage.

    Attributes:
        db_path (str): Path to SQLite database file
    """

    EXPENSE_CATEGORIES = [
        "Food", "Transport", "Shopping", "Bills",
        "Entertainment", "Health", "Education", "Other"
    ]

    INCOME_CATEGORIES = [
        "Salary", "Freelance", "Investment", "Gift", "Other"
    ]

    def __init__(self, db_path: str = "expenses.db"):
        """Initialize tracker with database connection."""
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self._create_tables()

    def _create_tables(self) -> None:
        """Create database tables if they don't exist."""
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add_transaction(
        self,
        trans_type: TransactionType,
        amount: float,
        category: str,
        description: str = "",
        date: Optional[str] = None
    ) -> int:
        """
        Add a new transaction to the database.

        Args:
            trans_type: INCOME or EXPENSE
            amount: Transaction amount
            category: Category name
            description: Optional description
            date: Optional date (default: today)

        Returns:
            ID of the created transaction
        """
        if amount <= 0:
            raise ValueError("Amount must be positive")

        date = date or datetime.now().strftime("%Y-%m-%d")

        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO transactions (type, amount, category, description, date)
            VALUES (?, ?, ?, ?, ?)
        """, (trans_type.value, amount, category, description, date))
        self.conn.commit()

        return cursor.lastrowid

    def add_expense(self, amount: float, category: str, description: str = "") -> int:
        """Add an expense transaction."""
        return self.add_transaction(
            TransactionType.EXPENSE, amount, category, description
        )

    def add_income(self, amount: float, category: str, description: str = "") -> int:
        """Add an income transaction."""
        return self.add_transaction(
            TransactionType.INCOME, amount, category, description
        )

    def get_transactions(
        self,
        trans_type: Optional[TransactionType] = None,
        category: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: int = 50
    ) -> list[Transaction]:
        """
        Retrieve transactions with optional filters.

        Args:
            trans_type: Filter by INCOME or EXPENSE
            category: Filter by category
            start_date: Filter from date (YYYY-MM-DD)
            end_date: Filter to date (YYYY-MM-DD)
            limit: Maximum records to return

        Returns:
            List of Transaction objects
        """
        query = "SELECT id, type, amount, category, description, date FROM transactions WHERE 1=1"
        params = []

        if trans_type:
            query += " AND type = ?"
            params.append(trans_type.value)

        if category:
            query += " AND category = ?"
            params.append(category)

        if start_date:
            query += " AND date >= ?"
            params.append(start_date)

        if end_date:
            query += " AND date <= ?"
            params.append(end_date)

        query += " ORDER BY date DESC, id DESC LIMIT ?"
        params.append(limit)

        cursor = self.conn.cursor()
        cursor.execute(query, params)

        transactions = []
        for row in cursor.fetchall():
            transactions.append(Transaction(
                id=row[0],
                type=TransactionType(row[1]),
                amount=row[2],
                category=row[3],
                description=row[4],
                date=row[5]
            ))

        return transactions

    def delete_transaction(self, trans_id: int) -> bool:
        """Delete a transaction by ID."""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM transactions WHERE id = ?", (trans_id,))
        self.conn.commit()
        return cursor.rowcount > 0

    def get_balance(self) -> dict:
        """
        Calculate total balance, income, and expenses.

        Returns:
            Dictionary with total_income, total_expenses, and balance
        """
        cursor = self.conn.cursor()

        cursor.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE type = ?",
            (TransactionType.INCOME.value,)
        )
        total_income = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE type = ?",
            (TransactionType.EXPENSE.value,)
        )
        total_expenses = cursor.fetchone()[0]

        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": total_income - total_expenses
        }

    def get_spending_by_category(self) -> dict[str, float]:
        """Get total spending grouped by category."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT category, SUM(amount) as total
            FROM transactions
            WHERE type = ?
            GROUP BY category
            ORDER BY total DESC
        """, (TransactionType.EXPENSE.value,))

        return {row[0]: row[1] for row in cursor.fetchall()}

    def get_monthly_summary(self, year: int, month: int) -> dict:
        """
        Get summary for a specific month.

        Args:
            year: Year (e.g., 2024)
            month: Month (1-12)

        Returns:
            Dictionary with income, expenses, balance, and category breakdown
        """
        start_date = f"{year}-{month:02d}-01"
        if month == 12:
            end_date = f"{year + 1}-01-01"
        else:
            end_date = f"{year}-{month + 1:02d}-01"

        cursor = self.conn.cursor()

        # Get income
        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0) FROM transactions
            WHERE type = ? AND date >= ? AND date < ?
        """, (TransactionType.INCOME.value, start_date, end_date))
        income = cursor.fetchone()[0]

        # Get expenses
        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0) FROM transactions
            WHERE type = ? AND date >= ? AND date < ?
        """, (TransactionType.EXPENSE.value, start_date, end_date))
        expenses = cursor.fetchone()[0]

        # Get expenses by category
        cursor.execute("""
            SELECT category, SUM(amount) FROM transactions
            WHERE type = ? AND date >= ? AND date < ?
            GROUP BY category ORDER BY SUM(amount) DESC
        """, (TransactionType.EXPENSE.value, start_date, end_date))
        categories = {row[0]: row[1] for row in cursor.fetchall()}

        return {
            "year": year,
            "month": month,
            "income": income,
            "expenses": expenses,
            "balance": income - expenses,
            "categories": categories
        }

    def display_transactions(self, transactions: list[Transaction]) -> None:
        """Display transactions in a formatted table."""
        if not transactions:
            print("\nNo transactions found.\n")
            return

        print("\n" + "=" * 85)
        print(f"{'ID':<6}{'DATE':<12}{'TYPE':<10}{'CATEGORY':<15}{'AMOUNT':>12}  {'DESCRIPTION':<20}")
        print("=" * 85)

        for t in transactions:
            sign = "+" if t.type == TransactionType.INCOME else "-"
            desc = t.description[:18] + ".." if len(t.description) > 20 else t.description
            print(f"{t.id:<6}{t.date:<12}{t.type.value:<10}{t.category:<15}{sign}${t.amount:>10.2f}  {desc:<20}")

        print("=" * 85 + "\n")

    def display_balance(self) -> None:
        """Display current balance summary."""
        balance = self.get_balance()

        print("\n" + "=" * 40)
        print("           BALANCE SUMMARY")
        print("=" * 40)
        print(f"  Total Income:   ${balance['total_income']:>12.2f}")
        print(f"  Total Expenses: ${balance['total_expenses']:>12.2f}")
        print("-" * 40)
        print(f"  Balance:        ${balance['balance']:>12.2f}")
        print("=" * 40 + "\n")

    def display_category_report(self) -> None:
        """Display spending by category."""
        categories = self.get_spending_by_category()

        if not categories:
            print("\nNo expenses recorded.\n")
            return

        total = sum(categories.values())

        print("\n" + "=" * 45)
        print("         SPENDING BY CATEGORY")
        print("=" * 45)

        for category, amount in categories.items():
            percentage = (amount / total) * 100
            bar = "#" * int(percentage / 5)
            print(f"  {category:<15} ${amount:>8.2f}  {percentage:>5.1f}%  {bar}")

        print("-" * 45)
        print(f"  {'TOTAL':<15} ${total:>8.2f}")
        print("=" * 45 + "\n")

    def close(self) -> None:
        """Close database connection."""
        self.conn.close()


def main():
    """Interactive command-line interface."""
    print("=" * 50)
    print("         EXPENSE TRACKER")
    print("         By Annageldi Babayev")
    print("=" * 50)

    tracker = ExpenseTracker()

    while True:
        print("\n--- MENU ---")
        print("1. Add Expense")
        print("2. Add Income")
        print("3. View Transactions")
        print("4. View Balance")
        print("5. Category Report")
        print("6. Monthly Summary")
        print("7. Delete Transaction")
        print("8. Exit")

        choice = input("\nEnter choice (1-8): ").strip()

        if choice == "1":
            print("\nCategories:", ", ".join(tracker.EXPENSE_CATEGORIES))
            category = input("Category: ").strip() or "Other"
            try:
                amount = float(input("Amount: $"))
                description = input("Description (optional): ").strip()
                trans_id = tracker.add_expense(amount, category, description)
                print(f"\nExpense added (ID: {trans_id})")
            except ValueError:
                print("Invalid amount.")

        elif choice == "2":
            print("\nCategories:", ", ".join(tracker.INCOME_CATEGORIES))
            category = input("Category: ").strip() or "Other"
            try:
                amount = float(input("Amount: $"))
                description = input("Description (optional): ").strip()
                trans_id = tracker.add_income(amount, category, description)
                print(f"\nIncome added (ID: {trans_id})")
            except ValueError:
                print("Invalid amount.")

        elif choice == "3":
            transactions = tracker.get_transactions()
            tracker.display_transactions(transactions)

        elif choice == "4":
            tracker.display_balance()

        elif choice == "5":
            tracker.display_category_report()

        elif choice == "6":
            try:
                year = int(input("Year (e.g., 2024): "))
                month = int(input("Month (1-12): "))
                summary = tracker.get_monthly_summary(year, month)
                print(f"\n--- {summary['year']}/{summary['month']:02d} Summary ---")
                print(f"Income:   ${summary['income']:.2f}")
                print(f"Expenses: ${summary['expenses']:.2f}")
                print(f"Balance:  ${summary['balance']:.2f}")
                if summary['categories']:
                    print("\nTop Categories:")
                    for cat, amt in list(summary['categories'].items())[:5]:
                        print(f"  {cat}: ${amt:.2f}")
            except ValueError:
                print("Invalid input.")

        elif choice == "7":
            try:
                trans_id = int(input("Transaction ID to delete: "))
                if tracker.delete_transaction(trans_id):
                    print("Transaction deleted.")
                else:
                    print("Transaction not found.")
            except ValueError:
                print("Invalid ID.")

        elif choice == "8":
            print("\nGoodbye!")
            tracker.close()
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
