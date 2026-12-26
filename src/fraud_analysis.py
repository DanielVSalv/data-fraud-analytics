from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "transactions.csv")
df["risk_score"] = (
    35 * (df["amount"] > 500)
    + 25 * (df["device_changes_30d"] >= 2)
    + 25 * (df["ip_changes_30d"] >= 2)
    + 15 * (df["chargeback"] == 1)
).clip(0, 100)
df["priority"] = pd.cut(df["risk_score"], [-1, 39, 69, 100], labels=["Baixa", "Média", "Alta"])
df.sort_values("risk_score", ascending=False).head(500).to_csv(ROOT / "data" / "investigation_queue.csv", index=False)
print(df.groupby("priority", observed=True)["transaction_id"].count().to_string())
