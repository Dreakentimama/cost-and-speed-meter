import json
from pathlib import Path
import streamlit as st
from meter import summarise

FIXTURES = Path(__file__).parent / "fixtures"
st.set_page_config(page_title="Cost and Speed Meter", layout="wide")
st.title("Cost and Speed Meter")
upload = st.sidebar.file_uploader("Your runs (JSON)", type="json")
runs = json.load(upload) if upload else json.loads((FIXTURES / "runs.json").read_text())
prices = json.loads((FIXTURES / "prices.json").read_text())
for model in sorted({r["model"] for r in runs}):
    old = prices.get(model, {"input": 0.0, "output": 0.0})
    st.sidebar.markdown(f"**{model}** price per million tokens")
    prices[model] = {k: st.sidebar.number_input(k, 0.0, value=float(old[k]), key=model + k) for k in ("input", "output")}
rows = summarise(runs, prices)
st.dataframe(rows, hide_index=True)
for column, key, title in zip(st.columns(3), ["total_cost", "median_seconds", "pass_rate"],
                              ["Total cost", "Median seconds", "Pass rate"]):
    column.subheader(title)
    column.bar_chart({"model": [r["model"] for r in rows], key: [r[key] for r in rows]}, x="model", y=key)
