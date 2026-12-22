import streamlit as st


def show_key_metrics(recent):
    col1, col2, col3 = st.columns(3)
    col1.metric("Median resale price", f"${recent['resale_price'].median():,.0f}")
    col2.metric("Median price per sqm", f"${recent['price_per_sqm'].median():,.0f}")
    col3.metric("Sales", f"{len(recent):,}")
