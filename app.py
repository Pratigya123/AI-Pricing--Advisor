import streamlit as st
import pandas as pd
from google import genai

st.title("AI Pricing Advisor")
df = pd.read_csv("https://docs.google.com/spreadsheets/d/e/2PACX-1vRBPT2ZKfqmOTvlkvoKbsBbcC8VbfeIDB7IvKKsqu8ubrSRAAuIOAMu34pDkIDXH5lz-rQEXmiYmCk4/pub?gid=0&single=true&output=csv")
df = df.dropna(subset=["Model_Name"])

st.dataframe(df.drop(columns=["AI_Rationale"], errors="ignore"))
st.bar_chart(df.set_index("SKU")[["Our_Price", "Amazon_Price", "Reliance_Price", "Croma_Price", "Recommended_Price"]])

try:
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"].strip())
    data_str = df.drop(columns=["AI_Rationale"], errors="ignore").to_dict(orient="records")
    res = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Write a crisp 2-sentence executive pricing rationale for each of these 5 SKUs:\n{data_str}"
    )
    st.subheader("Live Gemini AI Rationales")
    st.info(res.text)
except Exception as e:
    st.error(f"Gemini Details: {e}")
