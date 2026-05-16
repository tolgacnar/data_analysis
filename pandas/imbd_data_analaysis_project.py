# Pandas kütüphanesini içe aktar
import pandas as pd 


# IMDB Top 250 TV dizileri CSV dosyasını oku
df = pd.read_csv("IMDB_Top250_Tvshows.csv", encoding="utf-8", encoding_errors="ignore")

# Tüm DataFrame'i result'a ata
result = df 


# İlk 5 satırı getir (varsayılan)
result = df.head()

# İlk 10 satırı getir
result=df.head(10)

# Sütun isimlerini listele
result=df.columns

# Sadece Titile sütununu seç
result=df["Titile"]

# Titile ve Rating sütunlarını seç, ilk 5 satırı getir
result=df[["Titile","Rating"]].head()


# Rating > 8.0 olan dizilerin başlık, puan ve yıl bilgilerini getir (ilk 50)
result =df[df["Rating"]>8.0][["Titile","Rating","Year"]].head(50)
# "20082013" → 2013, "2016" → 2016 — Yıl sütununun son 4 karakterini alarak bitiş yılını çıkar
df["Year_end"] = df["Year"].str[-4:].astype(int)
# 2015'ten sonra yayınlanan ve Rating > 8.0 olan dizileri filtrele
result = df[(df["Year_end"] > 2015) & (df["Rating"] > 8.0)][["Titile", "Year"]]
# Vote_count: "(2.2M)" → 2200000, "(159K)" → 159000 formatını sayıya çevir
def convert_votes(val):
    val = str(val).replace("(", "").replace(")", "").strip()
    if "M" in val:
        return int(float(val.replace("M", "")) * 1_000_000)
    elif "K" in val:
        return int(float(val.replace("K", "")) * 1_000)
    else:
        return int(val.replace(",", ""))

# convert_votes fonksiyonunu Vote_count sütununa uygulayarak voters sütunu oluştur
df["voters"] = df["Vote_count"].apply(convert_votes)
# 100K+ oy alan VEYA 8-9 arası puanlı dizileri filtrele
result = df[(df["voters"] >= 100000) | ((df["Rating"] >= 8) & (df["Rating"] <= 9))]


 




# Sonucu ekrana yazdır



print(result) 