import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LINK="github.com/Dionlucil/benford-county-populations"
li=["""Part 1 of 4. How often does a county's population start with a 1?

I took the 2023 population estimates for all 3,144 US counties and county equivalents from the Census Bureau. They run from 43 people in Loving County, Texas to about 9.66 million in Los Angeles County.

If first digits were evenly spread, each would get about 11%. In fact 30.1% of counties start with a 1 and only 4.9% start with a 9.

#DataScience #Statistics #DataAnalysis""",
"""Part 2 of 4. Method and equations.

Benford's law says the first digit d appears with probability log10(1 + 1/d). I measured the gap between the counties and the law with a chi-square test and with the mean absolute deviation (MAD) across the nine digits.

The law tends to hold when values are spread over several orders of magnitude. To test that idea, I ran the same check on births, deaths, migration and on birth and death rates from the same file.

#Statistics #Python #DataAnalysis""",
"""Part 3 of 4. The counties follow the law closely.

Chi-square is 6.65 on 8 degrees of freedom (p = 0.58) and the MAD is 0.0039. Multiplying every population by any factor from 1 to 10 keeps the MAD between 0.0025 and 0.0061.

Birth and death rates per 1,000 people fail badly, with a MAD of about 0.11. They sit in a narrow range, so their first digits have little freedom.

#DataVisualization #DataScience #Statistics""",
"""Part 4 of 4. What can this test catch?

Benford checks are used to screen figures for tampering, so I simulated it. I replaced a share of entries with made-up ones whose first digits were evenly spread.

With 10% invented, the test flagged 73% of runs on 3,144 entries but only 8% on 100. With 20% invented and 500 entries it caught about half.

Limits: these are official estimates, and I assumed one particular kind of invention. Passing does not prove the figures are right, and failing does not prove fraud.

Notebook, README and cards: """+LINK+"""

#DataScience #Statistics #Python"""]
x=["Part 1 of 4. How often does a US county's population start with a 1? Of 3,144 counties in the 2023 Census estimates, 30.1% do. Only 4.9% start with a 9. An even split would give each digit about 11%. #DataScience #Statistics",
"Part 2 of 4. Benford's law: first digit d appears with probability log10(1 + 1/d). I compared the counties with it using a chi-square test and the mean absolute deviation, then ran the same check on other columns. #Statistics #Python",
"Part 3 of 4. County populations follow Benford closely: chi-square 6.65 (8 df, p = 0.58), MAD 0.0039. Birth and death rates from the same file fail badly (MAD about 0.11) because they sit in a narrow range. #DataVisualization #Statistics",
"Part 4 of 4. With 10% of entries invented, the test flagged 73% of runs at 3,144 entries but 8% at 100. A pass does not prove figures are right. "+LINK+" #DataScience"]
th=["Part 1 of 4. How often does a US county's population start with a 1? I checked all 3,144 counties in the 2023 Census estimates. The answer is 30.1%, while only 4.9% start with a 9.",
"Part 2 of 4. Benford's law says a first digit d shows up with probability log10(1 + 1/d). I measured how far the counties sit from it, then tried the same on births, deaths, migration and rates.",
"Part 3 of 4. The county populations match the law closely (p = 0.58). Birth and death rates from the same file do not, because nearly all of them fall in a narrow range.",
"Part 4 of 4. I planted invented entries to see when the test notices. At 10% invented it flagged 73% of runs with 3,144 entries, and only 8% with 100. Notebook: "+LINK]
json.dump({str(i+1):{"li":li[i],"x":x[i],"th":th[i],"ig":li[i]} for i in range(4)},open("posts.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
for i in range(4): print(i+1,"x",len(re.sub(r"github\.com\S+","x"*23,x[i])),"th",len(th[i]),"li",len(li[i]))
body=[re.sub(r"\n\n#.*$","",t,flags=re.S).split("\n\n",1)[1] for t in li]
body[3]=body[3].split("\n\nNotebook, README")[0]
parts=["## "+h+"\n\n"+b for h,b in zip(["Question and data","Method","The counties follow the law","What the test can catch"],body)]
open("README.md","w",encoding="utf-8").write("# Benford's law on US county populations, and how much fiddling it can catch\n\n"+"\n\n".join(parts)+"""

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
""")
