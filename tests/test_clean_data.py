import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.clean_data import clean_hdb_data, latest_12_months, parse_remaining_lease  # noqa: E402


def sample(**changes):
    row = {"month": "2016-05", "town": "BEDOK", "flat_type": "4 ROOM", "floor_area_sqm": 90,
           "lease_commence_date": 1980, "remaining_lease": "63 years", "resale_price": 450000}
    return pd.DataFrame([{**row, **changes}])


def test_lease_text_is_read_correctly():
    result = parse_remaining_lease(pd.Series(["61 years 04 months", "70", "65 years", None]))
    assert result.round(2).tolist()[:3] == [61.33, 70, 65]
    assert pd.isna(result[3])


def test_old_sale_without_a_lease_is_kept_and_estimated():
    clean, report = clean_hdb_data(sample(month="1995-01", remaining_lease=None))
    assert clean["remaining_lease_years"].iloc[0] == 1980 + 99 - 1995
    assert report["rows_removed"] == 0 and report["leases_estimated"] == 1


def test_sale_without_a_price_is_removed():
    assert clean_hdb_data(sample(resale_price=None))[1]["rows_removed"] == 1


def test_both_spellings_of_multi_generation_match():
    assert clean_hdb_data(sample(flat_type="MULTI GENERATION"))[0]["flat_type"].iloc[0] == "MULTI-GENERATION"


def test_latest_12_months_has_exactly_12():
    months = pd.DataFrame({"month": pd.date_range("2024-01-01", periods=30, freq="MS")})
    assert len(latest_12_months(months)) == 12
