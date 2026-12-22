"""Singapore HDB resale price dashboard. Run with: streamlit run app.py"""
from pathlib import Path

import streamlit as st

from src.charts import (
    show_price_by_remaining_lease_chart,
    show_price_trend_chart,
    show_town_price_chart,
)
from src.clean_data import clean_hdb_data, latest_12_months
from src.load_data import load_hdb_data
from src.metrics import show_key_metrics

DATA_FILE = Path(__file__).parent / "data" / "hdb_resale_prices.zip"

st.set_page_config(page_title="Singapore HDB resale prices", page_icon="🏠", layout="wide")


@st.cache_data(show_spinner="Loading resale records...")
def get_data():
    return clean_hdb_data(load_hdb_data(DATA_FILE))


df, report = get_data()

st.title("Singapore HDB resale prices")
st.write(f"{report['rows_kept']:,} sales from {df['month'].min():%B %Y} to {df['month'].max():%B %Y}.")

# An empty filter means "show everything".
towns = st.sidebar.multiselect("Town", sorted(df["town"].unique()), placeholder="All towns")
flat_types = st.sidebar.multiselect("Flat type", sorted(df["flat_type"].unique()), placeholder="All flat types")

filtered = df
if towns:
    filtered = filtered[filtered["town"].isin(towns)]
if flat_types:
    filtered = filtered[filtered["flat_type"].isin(flat_types)]

if filtered.empty:
    st.info("No sales match these filters. Try removing one.")
    st.stop()

recent = latest_12_months(filtered)
st.caption(f"Figures and bar charts cover the 12 months to {recent['month'].max():%B %Y}.")
show_key_metrics(recent)
show_price_trend_chart(filtered)

left, right = st.columns(2)
with left:
    show_town_price_chart(recent)
with right:
    show_price_by_remaining_lease_chart(recent)

st.subheader("Find a sale")
street = st.text_input("Street name", placeholder="For example: ANG MO KIO AVE 3")
matches = filtered
if street:
    matches = matches[matches["street_name"].str.contains(street.strip(), case=False, regex=False)]
st.caption(f"{len(matches):,} sales found. The latest 500 are shown.")
st.dataframe(matches.sort_values("month", ascending=False).head(500), width="stretch", hide_index=True,
             column_config={"month": st.column_config.DateColumn(format="MMM YYYY")})

with st.expander("About the data"):
    st.write(f"Rows loaded: {report['rows_loaded']:,}. Rows removed: {report['rows_removed']:,}. "
             f"Remaining lease was estimated for {report['leases_estimated']:,} sales before 2015, "
             "because the original files do not include it. Prices are not adjusted for inflation.")
