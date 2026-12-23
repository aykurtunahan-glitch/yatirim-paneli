from datetime import date, timedelta, datetime, timezone
import json
import os
import pandas as pd
from tefas import Crawler

FUNDS = [
    {"asset": "ZPX30", "code": "ZPX30", "kind": "BYF"},
    {"asset": "AFA", "code": "AFA", "kind": "YAT"},
    {"asset": "İSEDAK 50", "code": "ZSF", "kind": "YAT"},
]

OUT = "data/prices.json"
today = date.today()
start = today - timedelta(days=10)

crawler = Crawler()
rows = []

for fund in FUNDS:
    try:
        df = crawler.fetch(
            start=start.isoformat(),
            end=today.isoformat(),
            name=fund["code"],
            kind=fund["kind"],
            columns=["code", "date", "price"]
        )

        if df is None or len(df) == 0:
            print(f"Veri bulunamadı: {fund['code']}")
            continue

        cols = {str(c).lower(): c for c in df.columns}
        date_col = cols.get("date") or cols.get("tarih")
        price_col = cols.get("price") or cols.get("fiyat")

        if not date_col or not price_col:
            print(f"Sütunlar beklenen biçimde değil: {fund['code']}")
            continue

        for _, row in df.iterrows():
            dt = pd.to_datetime(row[date_col], dayfirst=True, errors="coerce")
            val = pd.to_numeric(
                str(row[price_col]).replace(",", "."),
                errors="coerce"
            )

            if pd.isna(dt) or pd.isna(val) or float(val) <= 0:
                continue

            rows.append({
                "date": dt.strftime("%Y-%m-%d"),
                "asset": fund["asset"],
                "value": float(val),
                "source": "TEFAS"
            })

    except Exception as exc:
        print(f"HATA {fund['code']}: {exc}")

old = []
if os.path.exists(OUT):
    try:
        with open(OUT, encoding="utf-8") as f:
            old = json.load(f).get("prices", [])
    except Exception:
        old = []

merged = {(x["date"], x["asset"]): x for x in old}

for item in rows:
    merged[(item["date"], item["asset"])] = item

result = sorted(
    merged.values(),
    key=lambda x: (x["date"], x["asset"])
)

os.makedirs("data", exist_ok=True)

payload = {
    "updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "prices": result
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

print(f"Alınan yeni kayıt: {len(rows)}")
print(f"Toplam arşiv kaydı: {len(result)}")
