import streamlit as st
import pandas as pd
import requests

st.title("AI Pricing Advisor")
df = pd.read_csv("YOUR_GOOGLE_SHEET_CSV_URL")

st.dataframe(df)
st.bar_chart(df.set_index(df.columns[0]).select_dtypes("number"))

KEY = st.secrets["GEMINI_API_KEY"].strip()
ENDPOINT = "https://" + "https://googleapis.com"

for _, row in df.iterrows():
    r = requests.post(
        ENDPOINT,
        params={"key": KEY},
        json={"contents": [{"parts": [{"text": f"Write a 2-sentence pricing rationale for: {row.to_dict()}"}]}]}
    ).json()
    text = r["candidates"][0]["content"]["parts"][0]["text"] if "candidates" in r else str(r)
    st.info(f"**{row.iloc[0]}:** {text}")
