
import pandas as pd

# Veriyi yukle
df = pd.read_excel("Coffee Shop Sales.xlsx")

# Gelir (Ciro) sutunu olustur
df["revenue"] = df["transaction_qty"] * df["unit_price"]

# 1. Sube Bazli Performans
print("--- SUBE PERFORMANSI ---")
sube = df.groupby("store_location").agg(
    toplam_ciro=("revenue", "sum"),
    islem_sayisi=("transaction_id", "count"),
    toplam_adet=("transaction_qty", "sum")
)
sube["ortalama_sepet"] = sube["toplam_ciro"] / sube["islem_sayisi"]
print(sube.sort_values(by="toplam_ciro", ascending=False))

# 2. En Cok Ciro Getiren Ilk 10 Urun Kategorisi
print("\n--- KATEGORI BAZLI CIRO ---")
print(df.groupby("product_category")["revenue"].sum().sort_values(ascending=False))

# 3. En Cok ve En Az Satan Urunler (Ilk 5 / Son 5)
urunler = df.groupby("product_type")["revenue"].sum().sort_values(ascending=False)
print("\n--- EN COK CIRO GETIREN 5 URUN ---")
print(urunler.head(5))
print("\n--- EN AZ CIRO GETIREN 5 URUN ---")
print(urunler.tail(5))

# 4. Saatlik Yogunluk
df["hour"] = pd.to_datetime(df["transaction_time"], format="%H:%M:%S").dt.hour
print("\n--- SAATLIK CIRO DAGILIMI ---")
print(df.groupby("hour")["revenue"].sum().sort_values(ascending=False).head(5))