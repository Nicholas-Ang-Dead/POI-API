import pandas as pd

LEASE_LENGTH = 99  # HDB flats are sold on 99-year leases


def parse_remaining_lease(series):
    """Turn '61 years 04 months', '61 years' or '61' into years, such as 61.33."""
    parts = series.astype("string").str.extract(r"(?P<years>\d+)(?:\s*years?)?(?:\s*(?P<months>\d+)\s*months?)?")
    years = pd.to_numeric(parts["years"], errors="coerce")
    months = pd.to_numeric(parts["months"], errors="coerce").fillna(0)
    return (years + months / 12).astype("float64")


def clean_hdb_data(df):
    """Clean the data. Returns the clean table and a short report of what was done."""
    df = df.copy()
    rows_loaded = len(df)

    df["month"] = pd.to_datetime(df["month"], format="%Y-%m", errors="coerce")
    for column in ("resale_price", "floor_area_sqm", "lease_commence_date"):
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # The older files write MULTI GENERATION, the newer ones MULTI-GENERATION.
    df["flat_type"] = df["flat_type"].str.strip().str.replace("MULTI GENERATION", "MULTI-GENERATION")
    df["town"] = df["town"].str.strip()

    # Files before 2015 do not give the remaining lease, so estimate it.
    # Dropping these rows instead would lose most of the data.
    recorded = parse_remaining_lease(df["remaining_lease"])
    estimate = df["lease_commence_date"] + LEASE_LENGTH - df["month"].dt.year
    df["lease_is_estimated"] = recorded.isna()
    df["remaining_lease_years"] = recorded.fillna(estimate)

    df = df.dropna(subset=["month", "resale_price", "floor_area_sqm", "remaining_lease_years"])
    df["price_per_sqm"] = df["resale_price"] / df["floor_area_sqm"]

    report = {
        "rows_loaded": rows_loaded,
        "rows_kept": len(df),
        "rows_removed": rows_loaded - len(df),
        "leases_estimated": int(df["lease_is_estimated"].sum()),
    }
    return df.drop(columns=["remaining_lease"]), report


def latest_12_months(df):
    """Keep the last 12 months, so that towns are compared over the same period."""
    return df[df["month"] > df["month"].max() - pd.DateOffset(months=12)]
