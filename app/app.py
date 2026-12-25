"""Flask web application for the Personal Finance CI/CD demo."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, redirect, render_template, request, url_for

from app.finance import FinanceTracker


def create_app(data_file: str | Path | None = None, seed: bool = True) -> Flask:
    """Create and configure the Flask application instance."""
    app = Flask(__name__)

    resolved_data_file = data_file if data_file is not None else os.getenv("DATA_FILE")
    tracker = FinanceTracker(data_file=resolved_data_file, seed=seed)
    app.config["TRACKER"] = tracker

    @app.get("/")
    def index() -> str:
        error = request.args.get("error")
        return render_template(
            "index.html",
            summary=tracker.get_summary(),
            transactions=tracker.list_transactions(),
            error=error,
            app_version=os.getenv("APP_VERSION", "1.0.0"),
        )

    @app.post("/transactions")
    def add_transaction_form() -> Any:
        try:
            tracker.add_transaction(
                description=request.form.get("description", ""),
                amount=request.form.get("amount", ""),
                tx_type=request.form.get("tx_type", ""),
                category=request.form.get("category", "General"),
            )
            return redirect(url_for("index"))
        except ValueError as exc:
            return redirect(url_for("index", error=str(exc)))

    @app.post("/transactions/<int:tx_id>/delete")
    def delete_transaction_form(tx_id: int) -> Any:
        tracker.delete_transaction(tx_id)
        return redirect(url_for("index"))

    @app.get("/api/summary")
    def api_summary() -> Any:
        return jsonify(tracker.get_summary()), 200

    @app.get("/api/transactions")
    def api_list_transactions() -> Any:
        return jsonify({"transactions": tracker.list_transactions()}), 200

    @app.post("/api/transactions")
    def api_add_transaction() -> Any:
        payload = request.get_json(silent=True) or {}
        try:
            tx = tracker.add_transaction(
                description=payload.get("description", ""),
                amount=payload.get("amount", ""),
                tx_type=payload.get("tx_type", ""),
                category=payload.get("category", "General"),
            )
            return jsonify(
                {
                    "id": tx.id,
                    "description": tx.description,
                    "amount": tx.amount,
                    "tx_type": tx.tx_type,
                    "category": tx.category,
                    "created_at": tx.created_at,
                }
            ), 201
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400

    @app.get("/health")
    def health() -> Any:
        summary = tracker.get_summary()
        return jsonify(
            {
                "status": "ok",
                "version": os.getenv("APP_VERSION", "1.0.0"),
                "transaction_count": summary["transaction_count"],
            }
        ), 200

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
