import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Pricing Advisor", layout="wide")
st.title("🏷️ AI Pricing Advisor — Delhi NCR")

CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRBPT2ZKfqmOTvlkvoKbsBbcC8VbfeIDB7IvKKsqu8ubrSRAAuIOAMu34pDkIDXH5lz-rQEXmiYmCk4/pub?gid=0&single=true&output=csv"

df = pd.read_csv(CSV_URL)
st.subheader("Live Competitor Prices & AI Rationales")
st.dataframe(df[["SKU", "Model_Name", "Our_Price", "Lowest_In_Stock", "Recommended_Price", "Rule_Applied", "AI_Rationale"]], use_container_width=True)

st.subheader("Price Comparison (INR)")
st.bar_chart(df.set_index("SKU")[["Our_Price", "Amazon_Price", "Reliance_Price", "Croma_Price", "Recommended_Price"]])


