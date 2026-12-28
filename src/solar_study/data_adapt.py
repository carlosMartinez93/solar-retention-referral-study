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
    # Fill missing TotalCharges with 0, since tenure == 0 means no charges yet
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.fillna({"TotalCharges": 0}) # fill with 0, since tenure == 0 means no charges yet

    # Drop columns that don't have a defensible analogy to solar subscription context
    df = df.rename(columns=COLUMN_MAP)
    df = df[list(COLUMN_MAP.values())]

    # Rescale fees to BRL, and convert Yes/No columns to 1/0
    df["monthly_fee_brl"] = df["monthly_fee_brl"] * USD_TO_BRL_FEE_FACTOR
    df["total_billed_brl"] = df["total_billed_brl"] * USD_TO_BRL_FEE_FACTOR
    df["digital_billing"] = df["digital_billing"].map({"Yes": 1, "No": 0})
    df["has_partner"] = df["has_partner"].map({"Yes": 1, "No": 0})
    df["has_dependents"] = df["has_dependents"].map({"Yes": 1, "No": 0})
    df["has_support_plan"] = df["has_support_plan"].map({"Yes": 1, "No internet service": 0,"No": 0})
    df["senior_citizen"] = df["senior_citizen"].map({0: 0, 1: 1})  # keep as is, but make explicit
    df["churned"] = df["churned"].map({"Yes": 1, "No": 0})

    # Save to parquet for faster loading in notebooks
    assert df.shape[0] == 7043, f"Expected 7043 rows, got {df.shape[0]}"
    assert df.isna().sum().sum() == 0, f"Expected no missing values, got {df.isna().sum().sum()}"
    assert df["customer_id"].nunique() == 7043, f"Expected 7043 unique customer IDs, got {df['customer_id'].nunique()}"
    assert abs(df["churned"].mean() - 0.265) < 0.01, f"Expected churn rate ~0.265, got {df['churned'].mean()}"

    # Save the adapted dataset to parquet for faster loading in notebooks
    df.to_parquet(PROCESSED / "customers.parquet", index=False)

if __name__ == "__main__":
    main()
