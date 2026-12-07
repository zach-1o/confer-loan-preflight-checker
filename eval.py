"""Checks: missing doc detected, paystub inconsistency flagged, deterministic math exact."""
import sys
sys.path.insert(0, ".")
from main import check_file, fnma_1084_monthly_income
import json

def check(name, cond):
    print(("PASS" if cond else "FAIL"), "-", name); return cond

with open("data/loan_file.json") as f:
    loan = json.load(f)
packet, issues = check_file(loan)
ok = True
ok &= check("missing tax_return is flagged", "tax_return" in packet["missing"])
ok &= check("paystub inconsistency (5200 vs 4800) is flagged", len(packet["inconsistencies"]) == 1)
ok &= check("deterministic 1084 math: 62400/12 = 5200.00", fnma_1084_monthly_income(62400) == 5200.00)
ok &= check("income check reports mismatch with the bad paystub", packet["income_check"]["match"] is False)
ok &= check("file is BLOCKED, not passed to underwriting", len(issues) == 2)
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
