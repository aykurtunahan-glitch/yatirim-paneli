from datetime import date, timedelta, datetime, timezone
import json, os
import pandas as pd
from tefas import Crawler

# Fon kodları: TEFAS'taki fon kodu / fon türü.
# ZPX30 borsa yatırım fonu olarak BYF; AFA ve ZSF yatırım fonu olarak YAT sorgulanır.
FUNDS = [
    {"asset":"ZPX30","code":"ZPX30","kind":"BYF"},
    {"asset":"AFA","code":"AFA","kind":"YAT"},
    {"asset":"İSEDAK 50","code":"ZSF","kind":"YAT"},
]
OUT="data/prices.json"
today=date.today()
start=today-timedelta(days=10)
crawler=Crawler()
rows=[]
for fund in FUNDS:
    try:
        df=crawler.fetch(start=start.isoformat(), end=today.isoformat(), name=fund["code"], kind=fund["kind"], columns=["code","date","price"])
        if df is None or len(df)==0:
            print(f"No rows for {fund['code']} ({fund['kind']})")
            continue
        # Normalize column names from library output
        cols={str(c).lower():c for c in df.columns}
        date_col=cols.get("date") or cols.get("tarih")
        price_col=cols.get("price") or cols.get("fiyat")
        if not date_col or not price_col:
            print(f"Unexpected columns for {fund['code']}: {list(df.columns)}")
            continue
        for _,row in df.iterrows():
            dt=pd.to_datetime(row[date_col],dayfirst=True,errors="coerce")
            val=pd.to_numeric(str(row[price_col]).replace(",", "."),errors="coerce")
            if pd.isna(dt) or pd.isna(val) or float(val)<=0: continue
            rows.append({"date":dt.strftime("%Y-%m-%d"),"asset":fund["asset"],"value":float(val),"source":"TEFAS"})
    except Exception as exc:
        print(f"ERROR {fund['code']}: {exc}")
# Preserve existing archive and append only new (date, asset) pairs
old=[]
if os.path.exists(OUT):
    try:
        old=json.load(open(OUT,encoding="utf-8")).get("prices",[])
    except Exception: old=[]
merged={(x["date"],x["asset"]):x for x in old}
for x in rows: merged[(x["date"],x["asset"])]=x
result=sorted(merged.values(),key=lambda x:(x["date"],x["asset"]))
payload={"updated_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"prices":result}
os.makedirs("data",exist_ok=True)
with open(OUT,"w",encoding="utf-8") as f: json.dump(payload,f,ensure_ascii=False,indent=2)
print(f"Saved {len(rows)} fetched rows; archive has {len(result)} rows.")
