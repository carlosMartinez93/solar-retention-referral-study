"""Single source of truth for paths, seeds and simulation parameters.

Every random draw in the project must use `rng()` so results are reproducible.
"""
from pathlib import Path
import numpy as np

SEED = 42

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "reports" / "figures"

# IBM sample dataset (same content as the Kaggle "Telco Customer Churn" page).
TELCO_URL = (
    "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/"
    "master/data/Telco-Customer-Churn.csv"
)

# --- Simulation parameters (documented assumptions, NOT facts) ---------------
# Each value below is a modelling choice; list them in the README "Limitations".
SIM_START = "2023-01-01"
SIM_MONTHS = 24                 # observation window for the synthetic panel
USD_TO_BRL_FEE_FACTOR = 3.0     # rescales Telco MonthlyCharges into a plausible BRL fee

# A/B test on referral reward (both referrer and referee get the discount)
AB_REWARD_BRL = {"A": 30, "B": 50}
AB_TRUE_CONVERSION = {"A": 0.10, "B": 0.12}   # the effect we PLANT and try to recover
AB_ALPHA = 0.05
AB_POWER = 0.80

# Referral fraud: share of referrals that are self-referrals (same CPF/address/device)
FRAUD_SELF_REFERRAL_RATE = 0.03


def rng(offset: int = 0) -> np.random.Generator:
    """Return a seeded generator; use a different offset per independent process."""
    return np.random.default_rng(SEED + offset)

# --- Synthetic referrals and monthly panel ----------------------------------
MONTHLY_CHURN_HAZARD = {"Month-to-month": 0.045, "One year": 0.012, "Two year": 0.004}
REFERRED_HAZARD_MULTIPLIER = 0.7  # planted: referred customers churn less
# Signals used by the fraud rules: probability of being True (fraud vs. legitimate)
P_SAME_DEVICE = {"fraud": 0.80, "legit": 0.01}
P_SAME_ADDRESS = {"fraud": 0.90, "legit": 0.12}
