import matplotlib; matplotlib.use("svg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform
from statsmodels.tsa.filters.hp_filter import hpfilter
from prep import *
plt.rcParams["svg.fonttype"]="none"
names={"TUN":"Tunisia","SLV":"El Salvador","IND":"India","COG":"Congo, Rep.","LUX":"Luxembourg","PAK":"Pakistan"}
col={"TUN":"#d62728","SLV":"#1f77b4","IND":"#ff7f0e","COG":"#2ca02c","LUX":"#9467bd","PAK":"#8c564b"}
d=cross()
# ---- Q1
def sc(x,lo,hi): return ((x-lo)/(hi-lo)).clip(0,1)
S=pd.DataFrame({"gdp":sc(np.log(d.gdppc_ppp),np.log(100),np.log(75000)),
 "life":sc(d.life_exp,20,85),"u5":sc(d.u5mr,200,0),"ter":sc(d.ter_gross,0,100),
 "net":sc(d.internet,0,100),"lfp":sc(d.lfp_female,0,100)})
five=S[["gdp","life","u5","ter","net"]]
I1=five.mean(1); 
I2=np.exp(np.log(five.clip(lower=1e-300)).mean(1)); I2[(five==0).any(axis=1)]=0
I3=S.mean(1)
R=pd.DataFrame({"I1":I1.rank(ascending=False,method="min"),"I2":I2.rank(ascending=False,method="min"),"I3":I3.rank(ascending=False,method="min")})
print("zero-score countries:",(five==0).any(axis=1).sum())
print(R.loc[MY].astype(int)); print(pd.concat([I1,I2,I3],axis=1).loc[MY].round(4))
print("mean abs rank change I1->I2 (mine):",(R.I2-R.I1).loc[MY].abs().mean()," I1->I3:",(R.I3-R.I1).loc[MY].abs().mean())
print("all: ",(R.I2-R.I1).abs().mean(),(R.I3-R.I1).abs().mean())
fig,ax=plt.subplots(figsize=(7,7))
for c in MY:
    ax.plot([0,1,2],R.loc[c,["I1","I2","I3"]],"-o",color=col[c],lw=2)
    ax.text(-0.05,R.loc[c,"I1"],f"{names[c]} ({int(R.loc[c,'I1'])})",ha="right",va="center",color=col[c],fontsize=9)
    ax.text(2.05,R.loc[c,"I3"],f"{names[c]} ({int(R.loc[c,'I3'])})",ha="left",va="center",color=col[c],fontsize=9)
ax.set_xticks([0,1,2]);ax.set_xticklabels(["I1 arithmetic\n(5 indicators)","I2 geometric\n(5 indicators)","I3 arithmetic\n(6 indicators)"])
ax.invert_yaxis();ax.set_ylabel("World rank (1 = best, of 137)");ax.set_xlim(-0.8,2.8)
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax.set_title("Figure 1. World ranks under three indices");fig.tight_layout();fig.savefig("../figures/fig1_slopegraph.svg");plt.close()
# ---- Q2
X=d.copy();X["gdppc_ppp"]=np.log(X.gdppc_ppp)
C=X.corr(method="spearman")
print(C.round(2)); print("mean |rho| with others:\n",(C.abs().sum()-1).div(7).round(3).sort_values())
dist=1-C.abs(); order=leaves_list(linkage(squareform(dist.values,checks=False),"average"))
Co=C.iloc[order,order]
fig,ax=plt.subplots(figsize=(7,6))
im=ax.imshow(Co,cmap="RdBu_r",vmin=-1,vmax=1)
ax.set_xticks(range(8));ax.set_yticks(range(8));ax.set_xticklabels(Co.columns,rotation=45,ha="right");ax.set_yticklabels(Co.index)
for i in range(8):
    for j in range(8): ax.text(j,i,f"{Co.values[i,j]:.2f}",ha="center",va="center",fontsize=8,color="white" if abs(Co.values[i,j])>0.6 else "black")
fig.colorbar(im,label="Spearman rho");ax.set_title("Figure 2a. Rank correlations (GDP in logs)");fig.tight_layout();fig.savefig("../figures/fig2a_heatmap.svg");plt.close()
print("order:",list(Co.columns))
lab=["GDP (log)","Life exp.","U5MR (rev.)","Tertiary","Internet","Women LFP"]
fig,axs=plt.subplots(2,3,figsize=(10,6),sharey=True)
for a,c in zip(axs.flat,MY):
    a.barh(lab,S.loc[c].values,color=col[c]);a.set_xlim(0,1);a.set_title(names[c]);a.invert_yaxis()
fig.suptitle("Figure 2b. Goalpost scores (0-1)");fig.tight_layout();fig.savefig("../figures/fig2b_profiles.svg");plt.close()
print(S.loc[MY].round(2))
# ---- Q3
p=panel(); y=p[FOCUS]; ly=np.log(y); BASE=1950
fig,axs=plt.subplots(2,2,figsize=(11,8))
axs[0,0].plot(y);axs[0,0].set_title("(a) Level, linear axis")
axs[0,1].plot(y);axs[0,1].set_yscale("log");axs[0,1].set_title("(b) Level, log axis")
axs[1,0].plot(y/y[BASE]*100);axs[1,0].set_title(f"(c) Index, {BASE} = 100")
ma=ly.rolling(5,center=True).mean(); cyc,tr=hpfilter(ly,lamb=100)
axs[1,1].plot(ly,color="grey",label="log GDPpc");axs[1,1].plot(ma,label="5-yr centered MA");axs[1,1].plot(tr,label="HP trend (λ=100)");axs[1,1].legend();axs[1,1].set_title("(d) Log GDP pc, MA and HP trend")
fig.suptitle("Figure 3. Tunisia GDP per capita, 1950-2022");fig.tight_layout();fig.savefig("../figures/fig3_four_views.svg");plt.close()
g=100*(np.log(y[2022])-np.log(y[1950]))/72
print("Tunisia 1950,2022:",y[1950],y[2022],"avg growth %.2f"%g)
print("2018-2022 MA:",ma.loc[2018:2022].round(3).tolist(),"HP:",tr.loc[2018:2022].round(3).tolist(),"actual:",ly.loc[2018:2022].round(3).tolist())
# ---- Q4
fig,ax=plt.subplots(figsize=(9,6))
for c in p.columns:
    if c not in MY: ax.plot(p[c],color="lightgrey",lw=.6)
for c in MY:
    ax.plot(p[c],color=col[c],lw=2);ax.text(2022.5,p[c][2022],names[c],color=col[c],fontsize=9,va="center")
ax.set_yscale("log");ax.set_xlim(1950,2036);ax.set_title("Figure 4a. GDP per capita, 141 countries (log axis)");fig.tight_layout();fig.savefig("../figures/fig4a_spaghetti.svg");plt.close()
fig,ax=plt.subplots(figsize=(9,6)); dbl={}
for c in MY:
    s=p[c]; yr=s.index[s>=2*s[1950]]; dbl[c]=int(yr[0]) if len(yr) else None
    if dbl[c] is None: continue
    t=np.arange(-10,26); yrs=dbl[c]+t; m=(yrs>=1950)&(yrs<=2022)
    ax.plot(t[m],(s.loc[yrs[m]]/s[dbl[c]]*100).values,color=col[c],lw=2,label=f"{names[c]} ({dbl[c]})")
ax.axvline(0,color="k",ls=":");ax.set_xlabel("Years from doubling year");ax.set_ylabel("Index (t=0 → 100)");ax.legend();ax.set_title("Figure 4b. Event time around the doubling year");fig.tight_layout();fig.savefig("../figures/fig4b_event_time.svg");plt.close()
print("doubling years:",dbl)
lp=np.log(p); sd6=lp[MY].std(axis=1,ddof=1); sdall=lp.std(axis=1,ddof=1)
sd6p=lp[MY].std(axis=1,ddof=0); sdallp=lp.std(axis=1,ddof=0)
print("SD6 1950/2022 (sample):",sd6[1950].round(4),sd6[2022].round(4)," (pop):",sd6p[1950].round(4),sd6p[2022].round(4))
print("SDall 1950/2022 (sample):",sdall[1950].round(4),sdall[2022].round(4)," (pop):",sdallp[1950].round(4),sdallp[2022].round(4))
fig,ax=plt.subplots(figsize=(8,5));ax.plot(sd6,label="Six countries",color="#d62728");ax.plot(sdall,label="All 141",color="k")
ax.set_ylabel("SD of log GDP pc");ax.legend();ax.set_title("Figure 4c. Sigma convergence");fig.tight_layout();fig.savefig("../figures/fig4c_sigma.svg");plt.close()
print("six-country min SD year:",sd6.idxmin(),sd6.min().round(3))
print(p[MY].loc[[1950,2022]].round(0))
