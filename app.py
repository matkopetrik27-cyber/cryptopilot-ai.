
import streamlit as st
import json
import os

st.set_page_config(
    page_title="CryptoPilot AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CryptoPilot AI")
st.caption("YOUR PERSONAL CRYPTO TRADING ASSISTANT")

# Account settings
CAPITAL = 500.00
RISK = 1.0

st.sidebar.title("⚙️ Settings")
st.sidebar.metric("Virtual balance", "500.00 €")
st.sidebar.metric("Risk per trade", "1%")
st.sidebar.success("PAPER TRADING ACTIVE")

# Dashboard
st.subheader("📊 Trading Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Portfolio", "500.00 €")
col2.metric("Open trades", "0")
col3.metric("Daily P/L", "0.00 €")

st.divider()

# Cryptocurrency watchlist
st.subheader("🌍 TOP 10 CRYPTO WATCHLIST")

coins = [
    "Bitcoin", "Ethereum", "BNB",
    "Solana", "XRP", "Dogecoin",
    "TRON", "Cardano", "Bitcoin Cash",
    "Chainlink"
]

for coin in coins:
    st.write(f"🪙 {coin}  |  Waiting for market data")

st.divider()

# AI analysis
st.subheader("🧠 AI Market Scanner")

st.info(
    "Market analysis is not connected yet. "
    "Live prices and trading signals will be added next."
)

st.divider()

# Trading approval
st.subheader("📋 Trade Approval Center")

st.write("No trade proposals available yet.")

st.caption(
    "CryptoPilot AI | Version 0.1 | "
    "Paper trading only. No real orders."
)
