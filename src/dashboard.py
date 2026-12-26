from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "transactions.csv")
df["risk_score"] = (
    35 * (df["amount"] > 500)
    + 25 * (df["device_changes_30d"] >= 2)
    + 25 * (df["ip_changes_30d"] >= 2)
    + 15 * (df["chargeback"] == 1)
).clip(0, 100)
st.set_page_config(page_title="Fraud Analytics", layout="wide")
st.title("Fraud Analytics — Fila de Investigação")
c1, c2, c3 = st.columns(3)
c1.metric("Transações", f"{len(df):,}")
c2.metric("Score médio", f"{df['risk_score'].mean():.1f}")
c3.metric("Casos alto risco", f"{(df['risk_score'] >= 70).sum():,}")
st.plotly_chart(px.histogram(df, x="risk_score", nbins=20, title="Distribuição do score"), use_container_width=True)
st.dataframe(df.nlargest(50, "risk_score")[["transaction_id", "amount", "channel", "risk_score"]])
