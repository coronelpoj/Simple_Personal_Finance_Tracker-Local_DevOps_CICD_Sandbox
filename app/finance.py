"""Core personal finance tracking logic (no external database required)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VALID_TYPES = {"income", "expense"}

DEFAULT_SAMPLE_TRANSACTIONS = [
    {
        "description": "Monthly Salary",
        "amount": 3200.00,
        "tx_type": "income",
        "category": "Salary",
    },
    {
        "description": "Apartment Rent",
        "amount": 1150.00,
        "tx_type": "expense",
        "category": "Housing",
    },
    {
        "description": "Weekly Groceries",
        "amount": 145.50,
        "tx_type": "expense",
        "category": "Food",
    },
    {
        "description": "Fiber Internet",
        "amount": 55.00,
        "tx_type": "expense",
        "category": "Utilities",
    },
]


@dataclass
class Transaction:
    """Represents a single income or expense entry."""

    id: int
    description: str
    amount: float
    tx_type: str
    category: str
    created_at: str


class FinanceTracker:
    """In-memory personal finance tracker with optional JSON persistence."""

    def __init__(self, data_file: str | Path | None = None, seed: bool = True) -> None:
        self._data_file = Path(data_file) if data_file else None
        self._transactions: list[Transaction] = []
        self._next_id = 1

        if self._data_file and self._data_file.exists():
            self._load()
        elif seed:
            for item in DEFAULT_SAMPLE_TRANSACTIONS:
                self.add_transaction(**item)

    def add_transaction(
        self,
        description: str,
        amount: float | str,
        tx_type: str,
        category: str = "General",
    ) -> Transaction:
        """Validate and store a new income or expense transaction."""
        clean_desc = (description or "").strip()
        if not clean_desc:
            raise ValueError("Description is required.")

        clean_type = (tx_type or "").strip().lower()
        if clean_type not in VALID_TYPES:
            raise ValueError("Transaction type must be 'income' or 'expense'.")

        try:
            numeric_amount = round(float(amount), 2)
        except (TypeError, ValueError) as exc:
            raise ValueError("Amount must be a valid number.") from exc

        if numeric_amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        clean_category = (category or "").strip() or "General"

        tx = Transaction(
            id=self._next_id,
            description=clean_desc,
            amount=numeric_amount,
            tx_type=clean_type,
            category=clean_category,
            created_at=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        )
        self._next_id += 1
        self._transactions.append(tx)
        self._save()
        return tx

    def delete_transaction(self, tx_id: int) -> bool:
        """Delete a transaction by ID. Returns True if removed, False if not found."""
        for index, tx in enumerate(self._transactions):
            if tx.id == tx_id:
                del self._transactions[index]
                self._save()
                return True
        return False

    def list_transactions(self) -> list[dict[str, Any]]:
        """Return all transactions ordered newest-first."""
        return [asdict(tx) for tx in reversed(self._transactions)]

    def get_summary(self) -> dict[str, Any]:
        """Calculate total income, total expenses, net balance, and expense breakdown."""
        total_income = round(
            sum(tx.amount for tx in self._transactions if tx.tx_type == "income"), 2
        )
        total_expenses = round(
            sum(tx.amount for tx in self._transactions if tx.tx_type == "expense"), 2
        )
        balance = round(total_income - total_expenses, 2)

        expense_by_category: dict[str, float] = {}
        for tx in self._transactions:
            if tx.tx_type == "expense":
                expense_by_category[tx.category] = round(
                    expense_by_category.get(tx.category, 0.0) + tx.amount, 2
                )

        categories = []
        for name, spent in sorted(
            expense_by_category.items(), key=lambda item: item[1], reverse=True
        ):
            pct = round((spent / total_expenses) * 100, 1) if total_expenses > 0 else 0.0
            categories.append({"name": name, "amount": spent, "percent": pct})

        return {
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": balance,
            "transaction_count": len(self._transactions),
            "expense_categories": categories,
        }

    def _save(self) -> None:
        """Persist transactions to JSON if a data file path was configured."""
        if not self._data_file:
            return
        self._data_file.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "next_id": self._next_id,
            "transactions": [asdict(tx) for tx in self._transactions],
        }
        self._data_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def _load(self) -> None:
        """Load transactions from JSON if a data file exists."""
        if not self._data_file:
            return
        payload = json.loads(self._data_file.read_text(encoding="utf-8"))
        self._next_id = int(payload.get("next_id", 1))
        self._transactions = [Transaction(**item) for item in payload.get("transactions", [])]
