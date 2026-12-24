"""Step 2: customer-scoped, read-only SQL lookups for Roshni Assist.

Safety rules (so you can explain them in the viva):
1. The database is opened READ-ONLY at the connection (not in a prompt).
2. customer_id is found ONCE from the selected account number and stored in the
   CustomerSession object. No lookup method takes a customer_id from the user
   or from a model, and every SQL statement filters on it with a ? parameter.
3. Every value that comes from outside goes in as a ? parameter. No f-strings in SQL.
4. The reference clock is fixed: 27 August 2026, 14:00, Karachi time (UTC+5).
"""
import re
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

DB_PATH = Path(__file__).parent / "roshni.db"
KARACHI = timezone(timedelta(hours=5))
ASSISTANT_NOW = datetime(2026, 8, 27, 14, 0, tzinfo=KARACHI)
SNAPSHOT_DATE = ASSISTANT_NOW.strftime("%Y-%m-%d")          # 2026-08-27
THIS_MONTH = ASSISTANT_NOW.strftime("%Y-%m")                  # 2026-08
LAST_MONTH = (ASSISTANT_NOW.replace(day=1) - timedelta(days=1)).strftime("%Y-%m")  # 2026-07

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], start=1)}


class AccountNotFound(Exception):
    pass


def resolve_month(text):
    """Turn 'this month', 'last month', 'June', 'June 2026' or '2026-06' into 'YYYY-MM'.
    Data covers Sep 2025 to Aug 2026, so a month name without a year maps Sep-Dec to 2025
    and Jan-Aug to 2026."""
    t = text.strip().lower()
    if t in ("this month", "current month", "current"):
        return THIS_MONTH
    if t in ("last month", "previous month"):
        return LAST_MONTH
    if t in ("the month before", "month before", "month before last", "two months ago"):
        d = datetime.strptime(LAST_MONTH + "-01", "%Y-%m-%d")
        return (d - timedelta(days=1)).strftime("%Y-%m")
    m = re.fullmatch(r"(\d{4})-(\d{2})", t)
    if m:
        return t
    m = re.search(r"([a-z]+)\s*(\d{4})?", t)
    word = m.group(1) if m else ""
    full = next((name for name in MONTHS if name == word or (len(word) >= 3 and name.startswith(word))), None)
    if m and full:
        month = MONTHS[full]
        year = int(m.group(2)) if m.group(2) else (2025 if month >= 9 else 2026)
        return f"{year}-{month:02d}"
    raise ValueError(f"Could not understand the month: {text!r}")


def _connect_read_only():
    # mode=ro means any INSERT / UPDATE / DELETE is rejected by the database itself
    con = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


class CustomerSession:
    def __init__(self, account_number):
        self.con = _connect_read_only()
        row = self.con.execute(
            "SELECT * FROM customers WHERE account_number = ?", (str(account_number).strip(),)
        ).fetchone()
        if row is None:
            raise AccountNotFound(f"No account found for {account_number!r}")
        self._customer_id = row["customer_id"]       # private: never exposed to the model
        self.account_number = row["account_number"]
        self.area = row["area"]
        self.connection_type = row["connection_type"]
        self.name = row["customer_name"]

    def _rows(self, sql, params=()):
        return [dict(r) for r in self.con.execute(sql, params).fetchall()]

    def _one(self, sql, params=()):
        r = self.con.execute(sql, params).fetchone()
        return dict(r) if r else None

    # 1 -------------------------------------------------------------------
    def profile(self):
        return self._one(
            "SELECT account_number, customer_name, area, connection_type, sanctioned_load_kw, "
            "meter_number, account_status FROM customers WHERE customer_id = ?", (self._customer_id,))

    # 2 -------------------------------------------------------------------
    def get_bill(self, month):
        return self._one("SELECT * FROM bills WHERE customer_id = ? AND billing_month = ?",
                         (self._customer_id, month))

    # 3 -------------------------------------------------------------------
    def get_units(self, month):
        return self._one("SELECT billing_month, previous_reading, current_reading, units_consumed, reading_date "
                         "FROM bills WHERE customer_id = ? AND billing_month = ?", (self._customer_id, month))

    # 4 -------------------------------------------------------------------
    def get_due_amounts(self, month):
        """Payable before and after the due date, and the difference."""
        b = self._one("SELECT billing_month, due_date, total_payable, payable_after_due_date "
                      "FROM bills WHERE customer_id = ? AND billing_month = ?", (self._customer_id, month))
        if b:
            b["difference"] = round(b["payable_after_due_date"] - b["total_payable"], 2)
        return b

    # 5 -------------------------------------------------------------------
    def get_latest_bill(self):
        return self._one("SELECT * FROM bills WHERE customer_id = ? ORDER BY billing_month DESC LIMIT 1",
                         (self._customer_id,))

    def get_latest_arrears(self):
        """Arrears carry forward, so we report ONLY the latest bill's arrears. Never sum them."""
        b = self._one("SELECT billing_month, arrears, total_payable, bill_status FROM bills "
                      "WHERE customer_id = ? ORDER BY billing_month DESC LIMIT 1", (self._customer_id,))
        return b

    # 6 -------------------------------------------------------------------
    def get_latest_payment(self):
        return self._one(
            "SELECT p.payment_date, p.amount_paid, p.payment_channel, p.transaction_ref, b.billing_month "
            "FROM payments p JOIN bills b ON b.bill_id = p.bill_id "
            "WHERE p.customer_id = ? AND p.payment_date <= ? ORDER BY p.payment_date DESC, p.payment_id DESC LIMIT 1",
            (self._customer_id, SNAPSHOT_DATE))

    # 7 -------------------------------------------------------------------
    def get_payments_last_six_months(self):
        """Payments dated from 1 March 2026 to the snapshot date (six calendar months ending August 2026)."""
        rows = self._rows(
            "SELECT p.payment_date, p.amount_paid, p.payment_channel, b.billing_month "
            "FROM payments p JOIN bills b ON b.bill_id = p.bill_id "
            "WHERE p.customer_id = ? AND p.payment_date >= ? AND p.payment_date <= ? ORDER BY p.payment_date",
            (self._customer_id, "2026-03-01", SNAPSHOT_DATE))
        return {"from": "2026-03-01", "to": SNAPSHOT_DATE, "count": len(rows),
                "total_paid": round(sum(r["amount_paid"] for r in rows), 2), "payments": rows}

    # 8 -------------------------------------------------------------------
    def get_history(self, n=6):
        """Latest n billing months that exist, oldest first."""
        rows = self._rows(
            "SELECT billing_month, units_consumed, total_payable, arrears, bill_status, remarks FROM bills "
            "WHERE customer_id = ? ORDER BY billing_month DESC LIMIT ?", (self._customer_id, int(n)))
        return list(reversed(rows))

    # 9 -------------------------------------------------------------------
    def get_complaint(self, complaint_id):
        """Only returns a complaint that belongs to THIS customer. Another customer's id returns None."""
        c = self._one("SELECT * FROM complaints WHERE complaint_id = ? AND customer_id = ?",
                      (int(complaint_id), self._customer_id))
        return self._apply_snapshot(c) if c else None

    # 10 ------------------------------------------------------------------
    def get_last_resolved_complaint(self):
        """Last complaint that was really resolved on or before the snapshot date."""
        c = self._one(
            "SELECT * FROM complaints WHERE customer_id = ? AND complaint_status = 'Resolved' "
            "AND resolved_date IS NOT NULL AND resolved_date <= ? ORDER BY resolved_date DESC LIMIT 1",
            (self._customer_id, SNAPSHOT_DATE))
        return c

    def list_complaints(self, limit=10):
        rows = self._rows("SELECT * FROM complaints WHERE customer_id = ? ORDER BY filed_date DESC LIMIT ?",
                          (self._customer_id, int(limit)))
        return [self._apply_snapshot(r) for r in rows]

    @staticmethod
    def _apply_snapshot(c):
        """Data rule: 'Resolved' with a resolution date AFTER the snapshot is treated as unresolved,
        and we do NOT guess whether it was Pending or In Progress."""
        if c["complaint_status"] == "Resolved" and c["resolved_date"] and c["resolved_date"] > SNAPSHOT_DATE:
            c["status_as_of_snapshot"] = "Unresolved (earlier workflow state unknown)"
            c["data_flag"] = "Recorded as Resolved with a date after the snapshot; not shown as completed."
        else:
            c["status_as_of_snapshot"] = c["complaint_status"]
            c["data_flag"] = None
        return c

    # 11 ------------------------------------------------------------------
    def compare_months(self, month_a, month_b):
        """Show real values for two months side by side (a = earlier, b = later)."""
        a, b = self.get_bill(month_a), self.get_bill(month_b)
        if not a or not b:
            return {"error": "One of the months has no bill for this account.", "a": a, "b": b}
        fields = ["units_consumed", "energy_charges", "fuel_price_adjustment", "fixed_charges",
                  "electricity_duty", "sales_tax", "current_charges", "arrears", "total_payable"]
        change = {}
        for f in fields:
            diff = round(b[f] - a[f], 2)
            base = a[f] if a[f] else None          # safe denominator: no division by zero
            change[f] = {"from": a[f], "to": b[f], "difference": diff,
                         "percent": round(diff / base * 100, 1) if base else None}
        return {"months": (month_a, month_b), "change": change,
                "remarks": {month_a: a["remarks"], month_b: b["remarks"]},
                "reading_dates": {month_a: (a["previous_reading"], a["current_reading"], a["reading_date"]),
                                  month_b: (b["previous_reading"], b["current_reading"], b["reading_date"])}}

    # 12 ------------------------------------------------------------------
    def get_tariff_slabs(self):
        return self._rows("SELECT units_from, units_to, rate_per_unit FROM tariff_slabs "
                          "WHERE connection_type = ? ORDER BY units_from", (self.connection_type,))
