import pandas as pd
import plotly.express as px
import streamlit as st

BLUE = "#257de0"


def show(fig):
    fig.update_layout(margin=dict(l=0, r=10, t=10, b=0), showlegend=False)
    st.plotly_chart(fig, width="stretch")


def show_price_trend_chart(df):
    st.subheader("Price per square metre over time")
    monthly = df.groupby("month")["price_per_sqm"].median().reset_index()
    fig = px.line(monthly, x="month", y="price_per_sqm",
                  labels={"month": "", "price_per_sqm": "Median price per sqm ($)"})
    fig.update_traces(line_color=BLUE)
    fig.update_yaxes(rangemode="tozero")
    show(fig)


def show_town_price_chart(recent):
    st.subheader("Price per square metre by town")
    towns = recent.groupby("town")["price_per_sqm"].median().sort_values().reset_index()
    fig = px.bar(towns, x="price_per_sqm", y="town", orientation="h", height=620,
                 labels={"town": "", "price_per_sqm": "Median price per sqm ($)"})
    fig.update_traces(marker_color=BLUE)
    show(fig)


def show_price_by_remaining_lease_chart(recent):
    st.subheader("Price per square metre by remaining lease")
    groups = pd.cut(recent["remaining_lease_years"], bins=[0, 50, 60, 70, 80, 90, 100],
                    labels=["Under 50", "50-60", "60-70", "70-80", "80-90", "90+"], right=False)
    lease = recent.groupby(groups, observed=True)["price_per_sqm"].median().reset_index()
    fig = px.bar(lease, x="remaining_lease_years", y="price_per_sqm", height=620,
                 labels={"remaining_lease_years": "Years left on the lease",
                         "price_per_sqm": "Median price per sqm ($)"})
    fig.update_traces(marker_color=BLUE)
    show(fig)
