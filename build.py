import nbformat as nbf
nb=nbf.v4.new_notebook(); C=[]
M=lambda s:C.append(nbf.v4.new_markdown_cell(s)); P=lambda s:C.append(nbf.v4.new_code_cell(s))
M("""# Benford's law on US county populations, and how much fiddling it can catch
Data: U.S. Census Bureau, Vintage 2023 county population estimates (`co-est2023-alldata.csv`), downloaded on 27 December 2026 from
https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/totals/co-est2023-alldata.csv

Rows with `SUMLEV == 50` are counties and county equivalents.""")
P("""import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
d=pd.read_csv("data/co-est2023-alldata.csv",encoding="latin-1"); d=d[d.SUMLEV==50].reset_index(drop=True)
pop=d.POPESTIMATE2023.to_numpy(float)
print("counties",len(pop),"| smallest",int(pop.min()),d.CTYNAME[pop.argmin()],d.STNAME[pop.argmin()])
print("largest",int(pop.max()),d.CTYNAME[pop.argmax()],d.STNAME[pop.argmax()],"| median",int(np.median(pop)))""")
M(r"""## 1. The law
Benford's law says the leading digit $d$ of many naturally occurring quantities appears with probability
$$P(D=d)=\log_{10}\left(1+\frac1d\right),\qquad d=1,\dots,9 .$$
It is the same as saying the fractional part of $\log_{10}X$ is uniform on $[0,1)$.

Two summaries of the gap between observed shares $\hat p_d$ and the law $p_d$:
$$\chi^2=n\sum_{d=1}^{9}\frac{(\hat p_d-p_d)^2}{p_d}\quad(8\text{ degrees of freedom}),\qquad \mathrm{MAD}=\frac19\sum_{d=1}^9|\hat p_d-p_d| .$$
Nigrini's rule of thumb for first digits: MAD below 0.006 is close conformity, 0.006 to 0.012 acceptable, 0.012 to 0.015 marginal, above 0.015 nonconformity.""")
P("""digits=np.arange(1,10); B=np.log10(1+1/digits)
def lead(x):
    x=np.abs(np.asarray(x,float)); x=x[x>0]
    return np.floor(x/10**np.floor(np.log10(x))+1e-9).astype(int)
def shares(x):
    f=lead(x); return np.bincount(f,minlength=10)[1:10]/len(f), len(f)
def test(x):
    p,n=shares(x); chi=n*np.sum((p-B)**2/B); return n,chi,stats.chi2.sf(chi,8),np.abs(p-B).mean()
p,n=shares(pop)
T=pd.DataFrame({"digit":digits,"counties":(p*n).round().astype(int),"observed %":(100*p).round(1),"Benford %":(100*B).round(1)})
print(T.to_string(index=False)); T.to_csv("first_digits.csv",index=False)
n,chi,pv,mad=test(pop); print("\\nn=%d  chi-square=%.2f  p=%.3f  MAD=%.4f"%(n,chi,pv,mad))""")
M(r"""## 2. Why it works here
If $\log_{10}X$ is roughly normal with standard deviation $\sigma$, the departure of its fractional part from uniform is controlled by the Fourier coefficient
$$\left|E\,e^{2\pi i k\log_{10}X}\right| = e^{-2\pi^2k^2\sigma^2},$$
which is already small at $\sigma=0.5$ and shrinks very fast after that. A quantity spread over several orders of magnitude tends to fit; a quantity squeezed into a narrow range cannot. We check this on other columns of the same file.""")
P("""lg=np.log10(pop); s=lg.std(ddof=1)
print("sd of log10 population %.3f | bound exp(-2 pi^2 s^2) = %.4f"%(s,np.exp(-2*np.pi**2*s**2)))
r=abs(np.mean(np.exp(2j*np.pi*lg)))
print("observed first Fourier coefficient %.4f | chance of one this large from sampling alone about %.2f"%(r,np.exp(-len(lg)*r*r)))
cols=[("population 2023","POPESTIMATE2023"),("births 2023","BIRTHS2023"),("deaths 2023","DEATHS2023"),("net domestic migration 2023 (size)","DOMESTICMIG2023"),("birth rate per 1,000","RBIRTH2023"),("death rate per 1,000","RDEATH2023")]
rows=[]
for name,c in cols:
    x=np.abs(d[c].to_numpy(float)); x=x[x>0]; m,chi_,pv_,mad_=test(x)
    rows.append((name,m,np.log10(x).std(ddof=1),chi_,mad_))
R=pd.DataFrame(rows,columns=["column","n","sd_log10","chi2","MAD"]); print(R.round(4).to_string(index=False)); R.round(5).to_csv("columns.csv",index=False)""")
M(r"""## 3. Scale invariance
A change of units should not matter if the law holds. Multiply every population by $k$ and recompute the MAD.""")
P("""ks=10**np.linspace(0,1,201); mads=[test(pop*k)[3] for k in ks]
print("MAD over 201 rescalings between x1 and x10: min %.4f, median %.4f, max %.4f"%(min(mads),np.median(mads),max(mads)))""")
M(r"""## 4. Second digits
$$P(D_2=d)=\sum_{j=1}^{9}\log_{10}\left(1+\frac{1}{10j+d}\right),\qquad d=0,\dots,9 .$$""")
P("""B2=np.array([sum(np.log10(1+1/(10*j+k)) for j in range(1,10)) for k in range(10)])
two=np.floor(pop/10**(np.floor(lg)-1)+1e-9).astype(int)%10
obs=np.bincount(two,minlength=10); chi2=np.sum((obs-len(two)*B2)**2/(len(two)*B2))
print("second digit chi-square=%.2f (9 df)  p=%.3f"%(chi2,stats.chi2.sf(chi2,9)))""")
M(r"""## 5. How much invented data would the test notice?
Draw $n$ genuine first digits from the Benford distribution (which the county file matches). Replace a share $f$ of them with invented entries whose first digit is chosen uniformly from 1 to 9, roughly what a person spreading made-up figures evenly would do. Reject at the 5% level if $\\chi^2>\\chi^2_{8,0.95}$. Power is the share of 4,000 simulations that reject. At $f=0$ it should sit near 5%.""")
P("""rng=np.random.default_rng(27); crit=stats.chi2.ppf(.95,8)
def power(n,f,reps=4000):
    mix=(1-f)*B+f/9; mix=mix/mix.sum()
    q=rng.multinomial(n,mix,size=reps)/n
    return np.mean(n*np.sum((q-B)**2/B,axis=1)>crit)
fs=[0,.05,.10,.15,.20,.30,.40,.50]; ns=[100,500,len(pop)]
W=pd.DataFrame({"share invented":fs,**{"n=%d"%m:[power(m,f) for f in fs] for m in ns}})
print(W.round(3).to_string(index=False)); W.to_csv("power.csv",index=False)""")
P("""fig,ax=plt.subplots(1,2,figsize=(14,5))
ax[0].bar(digits,100*p,color="C0",label="counties, 2023"); ax[0].plot(digits,100*B,"C3o-",label="Benford")
ax[0].set_xticks(digits); ax[0].set_xlabel("first digit"); ax[0].set_ylabel("% of counties"); ax[0].legend()
for m in ns: ax[1].plot(100*np.array(fs),100*W["n=%d"%m],"o-",label="n = %d"%m)
ax[1].axhline(80,ls=":",c="grey"); ax[1].set_xlabel("% of entries invented"); ax[1].set_ylabel("% of runs flagged"); ax[1].legend()
plt.tight_layout(); fig.savefig("figures/benford.png",dpi=120); plt.show()""")
M("""## Limits
These are official estimates, not a census count. A good fit says nothing about whether any single county's figure is right, and a poor fit is not evidence of fraud: rates fail the test only because of their narrow range. The power simulation assumes one particular kind of invention (uniform first digits, same magnitude). Someone who knows the law could invent numbers that pass it. It draws genuine digits from the law itself, so it describes a file that fits as well as this one.""")
nb.cells=C; nbf.write(nb,"benford_counties.ipynb")
