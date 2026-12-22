# Singapore HDB resale price dashboard

How have HDB resale prices changed, and what makes one flat cost more than another? This dashboard answers that using 981,238 sales from January 1990 to July 2026.

![Dashboard](images/dashboard.png)

## What the data shows

1. **Prices rose by more than half in six years.** The median price per square metre went from $4,176 in 2019 to $6,500 in 2025, a rise of 56%.
2. **Location matters a great deal.** Over the latest 12 months, Queenstown had the highest median at $10,341 per square metre. Choa Chu Kang had the lowest, at $5,561.
3. **Flats with longer leases cost more.** Those with 80 or more years left had medians above $7,700 per square metre. Those with less were around $6,000. Location and building age also differ between these groups, so lease length may not be the only cause.

Prices are not adjusted for inflation.

## A data problem worth knowing about

The files for sales before 2015 have no "remaining lease" column. An earlier version of this project removed every row with a missing lease, which quietly lost 709,050 sales, or 72% of the data.

The dashboard now estimates the missing leases: year the lease began + 99 - year of sale. I tested this on sales where the real figure is known, and the average difference was about four months. Estimated values are marked in the `lease_is_estimated` column.

## Run it

You need Python 3.11 or later.

```
pip install -r requirements.txt
streamlit run app.py
```

To run the tests, use `pip install pytest` and then `python -m pytest`.

## How it is organised

| File | What it does |
|---|---|
| `app.py` | Page layout and filters |
| `src/load_data.py` | Reads the five CSV files from the zip file |
| `src/clean_data.py` | Fixes dates, spellings and missing leases |
| `src/metrics.py`, `src/charts.py` | Headline figures and charts |
| `tests/` | Checks the cleaning rules |

## Choices and limits

- **Price per square metre** is used so that large and small flats can be compared.
- **The median** is used because a few very expensive flats would pull up an average.
- **Towns are compared over the latest 12 months only.** Mixing 36 years of prices would make newer towns look expensive.
- Some repeated rows remain. Two similar flats can sell for the same price in the same month, so they may be real sales.

## Data and tools

Data: HDB resale flat prices from [data.gov.sg](https://data.gov.sg). Built with Python, pandas, Streamlit and Plotly.



