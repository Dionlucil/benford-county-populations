import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NAVY="#111b2e"; BG="#f7f8fc"; INK="#1c2942"; GREY="#5b6b87"; OR="#e2552f"
SRC="Data: U.S. Census Bureau, Vintage 2023 county population estimates"
def T(f,x,y,s,size,c=INK,w="normal",ha="left"): f.text(x/1080,1-y/1080,s,fontsize=size*0.98,color=c,fontweight=w,ha=ha,va="center",linespacing=1.55)
def card(n,title,sub):
    f=plt.figure(figsize=(10.8,10.8),dpi=100,facecolor=BG)
    f.add_artist(Rectangle((0,1-38/1080),1,38/1080,color=NAVY,transform=f.transFigure))
    T(f,65,110,title,29,NAVY,"bold"); T(f,65,205,sub,17.5,GREY); T(f,65,1032,SRC,11.5,GREY); T(f,1015,1032,f"{n}/4",12.5,GREY,ha="right"); return f
def save(f,name):
    f.savefig("cards/"+name+".png",dpi=100,facecolor=BG); plt.close(f); Image.open("cards/"+name+".png").convert("RGB").save("cards/"+name+".jpg",quality=95)
def axes(f,r):
    a=f.add_axes(r,facecolor=BG); a.spines[["top","right"]].set_visible(False); a.tick_params(labelsize=13); return a
d=pd.read_csv("first_digits.csv"); W=pd.read_csv("power.csv")
f=card(1,"How often does a county's\npopulation start with a 1?","Far more than one time in nine.")
for xx,big,small in [(65,"3,144","US counties and\nequivalents, 2023"),(415,"30.1%","have a population\nstarting with 1"),(765,"4.9%","start\nwith 9")]:
    T(f,xx,330,big,34,OR,"bold"); T(f,xx,420,small,16,INK)
a=axes(f,[0.11,0.12,0.84,0.38]); a.bar(d.digit,d["observed %"],color=NAVY); a.set_xticks(d.digit); a.set_xlabel("first digit of the population",fontsize=14); a.set_ylabel("% of counties",fontsize=14)
save(f,"card1_question")
f=card(2,"Method and equations","Benford's law, and two ways to measure the gap.")
def H(y_,s): T(f,65,y_,s,19.5,OR,"bold")
H(280,"The law")
T(f,65,360,r"$P(D=d)=\log_{10}\left(1+\frac{1}{d}\right),\quad d=1,\ldots,9$",25)
H(455,"Chi-square and mean absolute deviation")
T(f,65,540,r"$\chi^2=n\sum_d (\hat p_d-p_d)^2\,/\,p_d$",23)
T(f,65,620,r"$\mathrm{MAD}=\frac{1}{9}\sum_d |\hat p_d-p_d|$",23)
H(710,"Why wide ranges fit")
T(f,65,780,r"$|E\,e^{2\pi i k\log_{10}X}|=e^{-2\pi^2k^2\sigma^2}$",23)
T(f,65,840,r"for $\log_{10}X$ normal with standard deviation $\sigma$",16,GREY)
T(f,65,935,"I also rescaled the data, checked second digits, and simulated\ninvented entries to see when the test notices them.",17)
save(f,"card2_equations")
f=card(3,"The counties follow the law","Observed first digits against Benford's prediction.")
B=np.log10(1+1/np.arange(1,10))*100
a=axes(f,[0.11,0.2,0.84,0.55]); a.bar(d.digit,d["observed %"],color=NAVY,label="3,144 counties"); a.plot(d.digit,B,"o-",color=OR,lw=3,ms=9,label="Benford's law"); a.set_xticks(d.digit); a.legend(fontsize=14,frameon=False); a.set_xlabel("first digit",fontsize=14); a.set_ylabel("% of counties",fontsize=14)
T(f,65,935,"Chi-square 6.65 on 8 degrees of freedom (p = 0.58), MAD 0.0039.",17)
T(f,65,978,"Birth and death rates from the same file fail badly: MAD about 0.11.",15,GREY)
save(f,"card3_chart")
f=card(4,"What can it catch?","Share of runs flagged when some entries have evenly spread first digits.")
a=axes(f,[0.11,0.43,0.84,0.34])
for m,c,l in [(100,GREY,"100 entries"),(500,NAVY,"500 entries"),(3144,OR,"3,144 entries")]:
    a.plot(100*W["share invented"],100*W["n=%d"%m],"o-",color=c,lw=2.5,label=l)
a.legend(fontsize=13,frameon=False); a.set_xlabel("% of entries invented",fontsize=14); a.set_ylabel("% flagged",fontsize=14)
T(f,65,715,"With 10% invented: 73% flagged at 3,144 entries, 8% at 100.",18.5,OR,"bold")
T(f,65,815,"Limits: official estimates, one kind of invention. A good fit does\nnot prove any figure is right, and a misfit does not prove fraud.",16.5,GREY)
T(f,65,935,"github.com/Dionlucil/benford-county-populations",21,NAVY,"bold")
save(f,"card4_results")

