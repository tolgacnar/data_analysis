# Pandas kütüphanesini içe aktar
import pandas as pd
# NBA veri setini CSV dosyasından oku
df=pd.read_csv("nba.csv")

# İlk 10 satırı yazdır
print(df.head(10))
# Toplam satır sayısını yazdır
print(len(df))
# Ortalama maaşı hesapla ve yazdır
print(df["Salary"].mean())
# En yüksek maaşı yazdır
print(df["Salary"].max())
# En düşük maaşı yazdır
print(df["Salary"].min())
# En yüksek maaşa sahip oyuncuyu getir
print(df[df["Salary"]==df["Salary"].max()])
# Sütun isimlerini yazdır
print(df.columns)
# Yaşı 20-25 arası olan oyuncuları filtrele
print(df[(df["Age"]<25)&(df["Age"]>20)])
# John Holland'ın takımını getir
print(df[(df["Name"]=="John Holland")]['Team'])
# Takım bazlı ortalama maaşı hesapla
print(df.groupby("Team")["Salary"].mean())
# Toplam takım sayısını yazdır
print(len(df.groupby("Team")))
# Takım bazlı oyuncu sayısını hesapla
print(df.groupby("Team")["Name"].count())
# İsminde "and" geçen oyuncuları filtrele
print(df[df["Name"].str.contains("and")])
