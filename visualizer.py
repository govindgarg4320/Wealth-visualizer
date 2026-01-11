import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --- PAGE CONFIG ---
st.set_page_config(page_title="Ditto Wealth Visualizer", layout="wide")

st.title("📊 Ditto Wealth Visualizer")
st.markdown("""
**Goal:** Prove that **Term Insurance + SIP** beats **Endowment Plans** using logic and math.
""")

# --- SIDEBAR PARAMETERS ---
st.sidebar.header("Adjust Parameters")

age = st.sidebar.slider("Current Age", 21, 50, 25)
tenure = st.sidebar.slider("Policy Tenure (Years)", 5, 40, 30)
annual_budget = st.sidebar.number_input("Total Annual Budget (₹)", value=50000, step=5000)

st.sidebar.subheader("Term + SIP Assumptions")
term_premium = st.sidebar.slider("Annual Term Premium (₹)", 5000, 20000, 10000)
sip_return = st.sidebar.slider("Expected SIP Return (%)", 5, 18, 12)

st.sidebar.subheader("Endowment Assumptions")
endowment_return = st.sidebar.slider("Endowment Return (%)", 2, 8, 5)

# --- CALCULATIONS ---
# 1. Term + SIP Calculation
sip_amount = annual_budget - term_premium
# Future Value of SIP: P * [((1 + r)^n - 1) / r] * (1 + r)
r_sip = (sip_return / 100)
wealth_sip = sip_amount * (((1 + r_sip)**tenure - 1) / r_sip) * (1 + r_sip)

# 2. Endowment Calculation
r_end = (endowment_return / 100)
wealth_endowment = annual_budget * (((1 + r_end)**tenure - 1) / r_end) * (1 + r_end)

# --- DISPLAY RESULTS ---
col1, col2 = st.columns(2)

with col1:
    st.info(f"### Strategy: Term + SIP")
    st.metric("Total Wealth Created", f"₹{wealth_sip:,.0f}")
    st.write(f"✅ **₹1 Crore+** Life Cover Included")
    st.write(f"✅ High Liquidity via Mutual Funds")

with col2:
    st.error(f"### Strategy: Endowment")
    st.metric("Total Wealth Created", f"₹{wealth_endowment:,.0f}")
    st.write(f"❌ Low Life Cover (usually 10x premium)")
    st.write(f"❌ Low Liquidity / Lock-in periods")

# --- VISUALIZATION ---
st.divider()
data = pd.DataFrame({
    "Year": list(range(1, tenure + 1)),
    "Term + SIP Wealth": [sip_amount * (((1 + r_sip)**n - 1) / r_sip) for n in range(1, tenure + 1)],
    "Endowment Wealth": [annual_budget * (((1 + r_end)**n - 1) / r_end) for n in range(1, tenure + 1)]
})

st.subheader("Wealth Projection Over Time")
st.line_chart(data.set_index("Year"))

st.success(f"**Insight:** The Term + SIP strategy creates ₹{wealth_sip - wealth_endowment:,.0f} more wealth than the Endowment plan!")
