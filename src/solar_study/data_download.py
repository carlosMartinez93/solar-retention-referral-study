"""Download the raw Telco churn CSV into data/raw (idempotent)."""
import urllib.request
from solar_study.config import RAW, TELCO_URL

def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    target = RAW / "telco_customer_churn.csv"
    if target.exists():
        print(f"skip: {target} already exists")
        return
    urllib.request.urlretrieve(TELCO_URL, target)
    print(f"saved {target}")

if __name__ == "__main__":
    main()
