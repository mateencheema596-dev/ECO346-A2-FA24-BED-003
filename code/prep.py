import pandas as pd, numpy as np
B="https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
wdi=pd.read_csv(B+"wdi_multi.csv"); mpd=pd.read_csv(B+"mpd2023.csv")
MY=["TUN","SLV","IND","COG","LUX","PAK"]; FOCUS="TUN"
IND8=["gdppc_ppp","life_exp","u5mr","ter_gross","internet","lfp_female","fertility","urban"]
def cross():
    w=wdi[(wdi.year>=2019)&(wdi.year<=2024)].sort_values("year")
    rows={}
    for c,g in w.groupby("iso3"):
        r={}
        for v in IND8:
            s=g[v].dropna()
            r[v]=s.iloc[-1] if len(s) else np.nan
        rows[c]=r
    d=pd.DataFrame(rows).T.dropna()
    return d
def panel():
    m=mpd[(mpd.year>=1950)&(mpd.year<=2022)&(~mpd.countrycode.isin(["RUS","SUN","CSK","YUG"]))]
    p=m.pivot(index="year",columns="countrycode",values="gdppc")
    p=p.loc[:,p.notna().sum()==73]
    return p
