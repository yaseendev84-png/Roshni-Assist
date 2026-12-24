"""Step 1: build roshni.db (SQLite) from the supplied CSVs and check it.

The CSV files are never changed. This script only reads them.
Account numbers are kept as TEXT so leading zeros stay.
"""
import sqlite3
from pathlib import Path

import pandas as pd

DATA = Path("data")
DB = Path("roshni.db")

EXPECTED = {"customers": 500, "bills": 5936, "payments": 5426,
            "complaints": 514, "outages": 336, "tariff_slabs": 12}
LOAD_ORDER = ["customers", "bills", "payments", "complaints", "outages", "tariff_slabs"]

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY, account_number TEXT NOT NULL UNIQUE,
    customer_name TEXT NOT NULL, cnic_last4 TEXT, mobile TEXT, address TEXT,
    area TEXT NOT NULL, connection_type TEXT NOT NULL, sanctioned_load_kw INTEGER NOT NULL,
    meter_number TEXT NOT NULL, connection_date TEXT NOT NULL, account_status TEXT NOT NULL);
CREATE TABLE bills (
    bill_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    billing_month TEXT NOT NULL, previous_reading INTEGER NOT NULL, current_reading INTEGER NOT NULL,
    units_consumed INTEGER NOT NULL, reading_date TEXT NOT NULL, issue_date TEXT NOT NULL,
    due_date TEXT NOT NULL, energy_charges REAL NOT NULL, fuel_price_adjustment REAL NOT NULL,
    fixed_charges REAL NOT NULL, electricity_duty REAL NOT NULL, tv_license_fee REAL NOT NULL,
    sales_tax REAL NOT NULL, current_charges REAL NOT NULL, arrears REAL NOT NULL,
    total_payable REAL NOT NULL, payable_after_due_date REAL NOT NULL,
    bill_status TEXT NOT NULL, remarks TEXT);
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY, bill_id INTEGER NOT NULL REFERENCES bills(bill_id),
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id), payment_date TEXT NOT NULL,
    amount_paid REAL NOT NULL, payment_channel TEXT NOT NULL, transaction_ref TEXT NOT NULL);
CREATE TABLE complaints (
    complaint_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    complaint_type TEXT NOT NULL, description TEXT, filed_date TEXT NOT NULL, priority TEXT NOT NULL,
    complaint_status TEXT NOT NULL, resolved_date TEXT, assigned_department TEXT NOT NULL);
CREATE TABLE outages (
    outage_id INTEGER PRIMARY KEY, area TEXT NOT NULL, feeder_name TEXT NOT NULL,
    outage_type TEXT NOT NULL, start_time TEXT NOT NULL, expected_restoration TEXT NOT NULL,
    actual_restoration TEXT, outage_status TEXT NOT NULL, affected_customers INTEGER NOT NULL, reason TEXT);
CREATE TABLE tariff_slabs (
    tariff_id INTEGER PRIMARY KEY, connection_type TEXT NOT NULL, units_from INTEGER NOT NULL,
    units_to INTEGER, rate_per_unit REAL NOT NULL);
CREATE INDEX ix_bills_customer_month ON bills (customer_id, billing_month);
CREATE INDEX ix_payments_customer ON payments (customer_id);
CREATE INDEX ix_complaints_customer ON complaints (customer_id, complaint_status);
CREATE INDEX ix_outages_area_status ON outages (area, outage_status);
"""


def main():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)
    for table in LOAD_ORDER:
        frame = pd.read_csv(DATA / f"{table}.csv", dtype=str, keep_default_na=False)
        frame = frame.replace({"": None})
        frame.to_sql(table, con, if_exists="append", index=False)
    con.commit()

    print("ROW COUNTS (loaded vs expected)")
    problems = []
    for table in LOAD_ORDER:
        n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        status = "OK" if n == EXPECTED[table] else "MISMATCH"
        print(f"  {table:14s} {n:6d}  expected {EXPECTED[table]:6d}  {status}")
        if n != EXPECTED[table]:
            problems.append(f"{table}: {n} rows, expected {EXPECTED[table]}")

    areas = con.execute("SELECT COUNT(DISTINCT area) FROM customers").fetchone()[0]
    print(f"\nCustomer areas: {areas} (expected 24)")
    if areas != 24:
        problems.append(f"customer areas: {areas}, expected 24")

    leading = con.execute("SELECT COUNT(*) FROM customers WHERE account_number LIKE '0%'").fetchone()[0]
    print(f"Account numbers with a leading zero kept: {leading}")

    print("\nKEY CHECKS")
    fk = con.execute("PRAGMA foreign_key_check").fetchall()
    print(f"  broken foreign keys: {len(fk)}")
    checks = {
        "bills where units != current - previous reading":
            "SELECT COUNT(*) FROM bills WHERE units_consumed != current_reading - previous_reading",
        "bills where current_charges + arrears != total_payable (rounded)":
            "SELECT COUNT(*) FROM bills WHERE ABS(current_charges + arrears - total_payable) > 0.05",
        "payments where customer differs from the bill's customer":
            "SELECT COUNT(*) FROM payments p JOIN bills b ON b.bill_id = p.bill_id WHERE b.customer_id != p.customer_id",
        "complaints marked Resolved with a resolved_date after 2026-08-27 14:00":
            "SELECT COUNT(*) FROM complaints WHERE complaint_status='Resolved' AND resolved_date > '2026-08-27'",
        "bills with remarks (estimated / meter fault / etc.)":
            "SELECT COUNT(*) FROM bills WHERE remarks IS NOT NULL",
        "bill months": "SELECT MIN(billing_month) || ' to ' || MAX(billing_month) FROM bills",
    }
    for label, sql in checks.items():
        print(f"  {label}: {con.execute(sql).fetchone()[0]}")

    print("\nBill status values:", con.execute("SELECT bill_status, COUNT(*) FROM bills GROUP BY 1").fetchall())
    print("Complaint status values:", con.execute("SELECT complaint_status, COUNT(*) FROM complaints GROUP BY 1").fetchall())
    print("Outage status values:", con.execute("SELECT outage_status, COUNT(*) FROM outages GROUP BY 1").fetchall())
    print("Remark samples:", [r[0] for r in con.execute("SELECT DISTINCT remarks FROM bills WHERE remarks IS NOT NULL LIMIT 8")])
    print("\nPROBLEMS:", problems or "none")
    con.close()


if __name__ == "__main__":
    main()
