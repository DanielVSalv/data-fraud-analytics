from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data"
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(21)
n = 8000
df = pd.DataFrame({
    "transaction_id": np.arange(1, n + 1),
    "customer_id": rng.integers(1, 2201, n),
    "amount": np.round(rng.gamma(2, 180, n), 2),
    "channel": rng.choice(["Pix", "Cartão", "Boleto", "Carteira"], n),
    "device_changes_30d": rng.poisson(0.35, n),
    "ip_changes_30d": rng.poisson(0.25, n),
    "chargeback": rng.binomial(1, 0.025, n),
})
df["label"] = (
    (df["amount"] > 500).astype(int)
    + (df["device_changes_30d"] >= 2).astype(int)
    + (df["ip_changes_30d"] >= 2).astype(int)
).clip(0, 1)
df.to_csv(OUT / "transactions.csv", index=False)
print(f"Geradas {len(df)} transações")
