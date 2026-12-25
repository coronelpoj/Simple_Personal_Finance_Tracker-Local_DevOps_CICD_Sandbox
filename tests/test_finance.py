"""Unit and API tests for the Personal Finance Tracker."""

from __future__ import annotations

import pytest

from app.app import create_app
from app.finance import FinanceTracker


def test_tracker_summary_calculations() -> None:
    """Verify income, expenses, balance, and category percentages calculate accurately."""
    tracker = FinanceTracker(seed=False)
    tracker.add_transaction("Paycheck", 2000, "income", "Salary")
    tracker.add_transaction("Rent", 800, "expense", "Housing")
    tracker.add_transaction("Dinner", 200, "expense", "Food")

    summary = tracker.get_summary()
    assert summary["total_income"] == 2000.00
    assert summary["total_expenses"] == 1000.00
    assert summary["balance"] == 1000.00
    assert summary["transaction_count"] == 3
    assert summary["expense_categories"] == [
        {"name": "Housing", "amount": 800.00, "percent": 80.0},
        {"name": "Food", "amount": 200.00, "percent": 20.0},
    ]


def test_tracker_delete_transaction() -> None:
    """Verify deleting a transaction updates counts and returns expected booleans."""
    tracker = FinanceTracker(seed=False)
    tx = tracker.add_transaction("Coffee", 5.50, "expense", "Food")

    assert tracker.delete_transaction(tx.id) is True
    assert tracker.delete_transaction(tx.id) is False
    assert tracker.get_summary()["transaction_count"] == 0


@pytest.mark.parametrize(
    ("description", "amount", "tx_type"),
    [
        ("", 10, "expense"),
        ("Coffee", 0, "expense"),
        ("Coffee", -5, "expense"),
        ("Coffee", "not-a-number", "expense"),
        ("Coffee", 10, "transfer"),
    ],
)
def test_tracker_rejects_invalid_inputs(
    description: str, amount: object, tx_type: str
) -> None:
    """Verify invalid descriptions, amounts, or types raise ValueError."""
    tracker = FinanceTracker(seed=False)
    with pytest.raises(ValueError):
        tracker.add_transaction(description, amount, tx_type)  # type: ignore[arg-type]


def test_health_endpoint() -> None:
    """Verify /health returns HTTP 200 and expected status payload."""
    app = create_app(seed=True)
    client = app.test_client()

    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["transaction_count"] == 4


def test_api_create_and_summary_flow() -> None:
    """Verify JSON API creates a transaction and updates /api/summary."""
    app = create_app(seed=False)
    client = app.test_client()

    create_resp = client.post(
        "/api/transactions",
        json={
            "description": "Freelance Project",
            "amount": 500,
            "tx_type": "income",
            "category": "Salary",
        },
    )
    assert create_resp.status_code == 201

    summary_resp = client.get("/api/summary")
    assert summary_resp.status_code == 200
    assert summary_resp.get_json()["balance"] == 500.00


def test_api_rejects_bad_payload() -> None:
    """Verify JSON API returns 400 when validation fails."""
    app = create_app(seed=False)
    client = app.test_client()

    resp = client.post(
        "/api/transactions",
        json={"description": "Invalid", "amount": -10, "tx_type": "expense"},
    )
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_homepage_renders() -> None:
    """Verify the HTML dashboard loads cleanly."""
    app = create_app(seed=True)
    client = app.test_client()

    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Personal Finance Tracker" in resp.data
