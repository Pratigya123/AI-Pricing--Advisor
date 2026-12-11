import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Pricing Advisor", layout="wide")
st.title("🏷️ AI Pricing Advisor — Delhi NCR")

CSV_URL = "https://docs.google.com/spreadsheets/d/1TfLzywKrMTh78C1iD7puLM-t1oGGU9oqJdq_7zMPiYg/edit?hl=en-GB&gid=0#gid=0"

df = pd.read_csv(CSV_URL)
st.subheader("Live Competitor Prices & AI Rationales")
st.dataframe(df[["SKU", "Model_Name", "Our_Price", "Lowest_In_Stock", "Recommended_Price", "Rule_Applied", "AI_Rationale"]], use_container_width=True)

st.subheader("Price Comparison (INR)")
st.bar_chart(df.set_index("SKU")[["Our_Price", "Amazon_Price", "Reliance_Price", "Croma_Price", "Recommended_Price"]])
Use code with caution.
3. Replace PASTE_YOUR_PUBLISHED_CSV_LINK_HERE with your Google Sheet CSV link (keep the " " quotation marks around it).
4. Click Commit changes... → Commit changes.
Switch back to your Streamlit tab—it will refresh in 15 seconds and show your finished dashboard!
Reply "It's live!" once you commit those changes and see your dashboard appear—or paste any message if anything else pops up on Streamlit!
Try without personalization

