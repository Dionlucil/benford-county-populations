# Benford's law on US county populations, and how much fiddling it can catch

## Question and data

I took the 2023 population estimates for all 3,144 US counties and county equivalents from the Census Bureau. They run from 43 people in Loving County, Texas to about 9.66 million in Los Angeles County.

If first digits were evenly spread, each would get about 11%. In fact 30.1% of counties start with a 1 and only 4.9% start with a 9.

## Method

Benford's law says the first digit d appears with probability log10(1 + 1/d). I measured the gap between the counties and the law with a chi-square test and with the mean absolute deviation (MAD) across the nine digits.

The law tends to hold when values are spread over several orders of magnitude. To test that idea, I ran the same check on births, deaths, migration and on birth and death rates from the same file.

## The counties follow the law

Chi-square is 6.65 on 8 degrees of freedom (p = 0.58) and the MAD is 0.0039. Multiplying every population by any factor from 1 to 10 keeps the MAD between 0.0025 and 0.0061.

Birth and death rates per 1,000 people fail badly, with a MAD of about 0.11. They sit in a narrow range, so their first digits have little freedom.

## What the test can catch

Benford checks are used to screen figures for tampering, so I simulated it. I replaced a share of entries with made-up ones whose first digits were evenly spread.

With 10% invented, the test flagged 73% of runs on 3,144 entries but only 8% on 100. With 20% invented and 500 entries it caught about half.

Limits: these are official estimates, and I assumed one particular kind of invention. Passing does not prove the figures are right, and failing does not prove fraud.

Two smaller points. Second digits also fit (chi-square 13.90 on 9 degrees of freedom, p = 0.13). Deaths are the weakest of the count columns, with chi-square 15.75, just past the 5% cut-off of 15.51, although its MAD of 0.0073 is still in Nigrini's acceptable band.

![first digits and detection power](figures/benford.png)

Tables: `first_digits.csv`, `columns.csv`, `power.csv`.

## Files

- `benford_counties.ipynb` notebook with equations and all outputs
- `build.py` builds the notebook, `cards.py` draws the cards, `posts.py` writes the post text
- `data/co-est2023-alldata.csv`
- `figures/`, `cards/`

Run: `python build.py`, then `python -m jupyter nbconvert --to notebook --execute --inplace benford_counties.ipynb`.

## Data

U.S. Census Bureau, Vintage 2023 county population estimates: https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/totals/co-est2023-alldata.csv
