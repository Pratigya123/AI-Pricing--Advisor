import streamlit as st
import pandas as pd
from google import genai

st.title("AI Pricing Advisor")
df = pd.read_csv("https://docs.google.com/spreadsheets/d/e/2PACX-1vRBPT2ZKfqmOTvlkvoKbsBbcC8VbfeIDB7IvKKsqu8ubrSRAAuIOAMu34pDkIDXH5lz-rQEXmiYmCk4/pub?gid=0&single=true&output=csv
")

st.dataframe(df)
st.bar_chart(df.set_index(df.columns[0]).select_dtypes("number"))

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"].strip())
for _, row in df.iterrows():
    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Write a 2-sentence pricing rationale for: {row.to_dict()}"
    )
    st.info(f"**{row.iloc[0]}:** {res.text}")
