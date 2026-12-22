import zipfile

import pandas as pd

COLUMNS = ["month", "town", "flat_type", "block", "street_name", "storey_range",
           "floor_area_sqm", "lease_commence_date", "remaining_lease", "resale_price"]


def load_hdb_data(zip_path):
    """Read every CSV inside the zip file and join them into one table.

    The files before 2015 have no remaining_lease column. pandas leaves it blank
    for those rows, and clean_data.py estimates it.
    """
    tables = []
    with zipfile.ZipFile(zip_path) as archive:
        for name in sorted(archive.namelist()):
            if name.endswith(".csv"):
                with archive.open(name) as file:
                    tables.append(pd.read_csv(file, usecols=lambda c: c in COLUMNS, low_memory=False))
    return pd.concat(tables, ignore_index=True)
