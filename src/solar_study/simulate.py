"""Generate the synthetic tables the Telco snapshot cannot provide.

Outputs (data/processed):
  customer_months.parquet : one row per customer x month (cohort analysis)
  referrals.parquet       : referrer_id, referee_id, invite_date, converted,
                            discount_paid_brl, ab_arm, is_self_referral
Every number here is generated from config.py assumptions. Notebooks must say so.
"""
import pandas as pd
from solar_study.config import PROCESSED, rng

def simulate_customer_months(customers: pd.DataFrame) -> pd.DataFrame:
    """Assign a start month inside the window and draw a monthly churn hazard.

    TODO(carlos): hazard by contract_term (month-to-month >> 2-year), optionally
    scaled by the propensity model score. Write the hazards in config.py.
    """
    raise NotImplementedError

def simulate_referrals(customers: pd.DataFrame) -> pd.DataFrame:
    """Draw invites per active customer, randomise each REFERRER to arm A or B,
    convert with AB_TRUE_CONVERSION[arm], inject FRAUD_SELF_REFERRAL_RATE fakes.

    Randomisation unit = referrer (not invite): invites from the same person are
    correlated, randomising per invite would inflate the effective sample size.
    """
    raise NotImplementedError

def main() -> None:
    customers = pd.read_parquet(PROCESSED / "customers.parquet")
    simulate_customer_months(customers).to_parquet(PROCESSED / "customer_months.parquet")
    simulate_referrals(customers).to_parquet(PROCESSED / "referrals.parquet")

if __name__ == "__main__":
    main()
