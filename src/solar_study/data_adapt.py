"""Adapt the Telco dataset to a solar-subscription (distributed generation) context.

Rule: rename ONLY columns with a defensible business analogy; drop the rest.
Renaming StreamingTV into something "solar" would be fabrication.
"""
import pandas as pd
from solar_study.config import RAW, PROCESSED, USD_TO_BRL_FEE_FACTOR

# Telco column -> energy-context column. Keep this mapping in the README.
COLUMN_MAP = {
    "customerID": "customer_id",
    "tenure": "tenure_months",
    "Contract": "contract_term",          # month-to-month / 1y / 2y loyalty period
    "PaymentMethod": "payment_method",
    "PaperlessBilling": "digital_billing",
    "MonthlyCharges": "monthly_fee_brl",  # rescaled below
    "TotalCharges": "total_billed_brl",
    "SeniorCitizen": "senior_citizen",
    "Partner": "has_partner",
    "Dependents": "has_dependents",
    "TechSupport": "has_support_plan",
    "Churn": "churned",
}

def main() -> None:
    df = pd.read_csv(RAW / "telco_customer_churn.csv")
    # TODO(carlos): TotalCharges is a string with 11 blanks (tenure == 0).
    #   Decide: drop, or fill with 0 and document why. Do NOT silently coerce.
    # TODO(carlos): keep only COLUMN_MAP keys, rename, map Yes/No -> 1/0,
    #   rescale fees by USD_TO_BRL_FEE_FACTOR.
    # TODO(carlos): add assertions: n_rows == 7043, churn rate ~ 0.265, unique ids.
    raise NotImplementedError
    # df.to_parquet(PROCESSED / "customers.parquet", index=False)

if __name__ == "__main__":
    main()
