"""Loan-file pre-flight checker (Confer LOS pitch demo).
Classifies documents, extracts fields back to source, flags missing /
inconsistent documents, and produces a missing-conditions packet.
DETERMINISTIC MATH ONLY: income is computed in plain code — no LLM in the
math path. The LLM_SEAM function below only classifies/extracts text.
"""
import json

def classify(doc_type):
    """LLM_SEAM: in production an LLM classifies the document; here the type is given."""
    return doc_type

def fnma_1084_monthly_income(w2_annual):
    """Deterministic Fannie Mae 1084-style calc: annual / 12. No LLM involved."""
    return round(w2_annual / 12, 2)

def check_file(loan):
    docs = loan["documents"]
    by_type = {}
    for d in docs:
        by_type.setdefault(classify(d["type"]), []).append(d)
    issues, packet = [], {"loan_id": loan["loan_id"], "missing": [], "inconsistencies": [], "income_check": {}}
    for req in loan["required"]:
        if req not in by_type:
            packet["missing"].append(req)
            issues.append(f"missing document: {req}")
    incomes = [d["monthly_income"] for d in by_type.get("paystub", [])]
    if len(set(incomes)) > 1:
        packet["inconsistencies"].append({"field": "monthly_income", "values": incomes, "pages": [d["source_page"] for d in by_type["paystub"]]})
        issues.append(f"paystub income inconsistent across pages: {incomes}")
    w2 = by_type.get("W-2", [{}])[0]
    if w2:
        calc = fnma_1084_monthly_income(w2["annual_income"])
        packet["income_check"] = {"w2_annual": w2["annual_income"], "deterministic_monthly": calc,
                                  "paystub_monthly": incomes[0] if incomes else None,
                                  "match": bool(incomes) and all(i == calc for i in incomes)}
    return packet, issues

def main():
    with open("data/loan_file.json") as f:
        loan = json.load(f)
    packet, issues = check_file(loan)
    print(f"Loan {packet['loan_id']} — pre-flight check")
    print("  Missing documents:", packet["missing"] or "none")
    print("  Inconsistencies:", packet["inconsistencies"] or "none")
    print("  Income check (deterministic):", packet["income_check"])
    print("  READY for Underwriting Agent" if not issues else f"  BLOCKED — {len(issues)} issue(s): " + "; ".join(issues))

if __name__ == "__main__":
    main()
