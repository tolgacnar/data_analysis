import pandas as pd 
import numpy as np

# 10-100 arası rastgele 75 tam sayı üret, 15 satır 5 sütunluk diziye dönüştür
data = np.random.randint(10,100,75).reshape(15,5) 
# DataFrame oluştur ve sütunlara isim ver
df = pd.DataFrame(data, columns =["Column1","Column2","Column3","Column4","Column5"]) 

 
# DataFrame'in tamamını result'a ata
result=df 
# Sütun isimlerini listele
result= df.columns

# İlk 5 satırı getir (varsayılan)
result=df.head()

# İlk 10 satırı getir
result=df.head(10)
# Son 5 satırı getir (varsayılan)
result=df.tail()

# Tek sütunu seç ve ilk 5 satırını getir (köşeli parantez ile)
result=df["Column1"].head()
# Tek sütunu seç ve ilk 5 satırını getir (nokta notasyonu ile)
result=df.Column1.head()

# Birden fazla sütunu seç ve ilk 5 satırını getir
result=df[["Column1","Column2"]].head()

# Tüm DataFrame'de 50'den büyük değerleri True/False olarak maskele
result= df>50
# Boolean maske uygula: 50'den büyük olmayan değerleri NaN yap
result = df[df>50]

# Tüm değerlerin 2'ye tam bölündüğü satırları filtrele (tüm sütunlar çift olmalı)
result=df[df%2==0]
# Column1 > 50 koşulunu sağlayan satırları getir, sadece Column1 ve Column2'yi göster
result=df[df["Column1"]>50][[ "Column1","Column2"]]
# Column1 > 50 VE Column1 <= 70 olan satırları getir (&: her iki koşul da sağlanmalı)
result=df[(df["Column1"]>50) & (df["Column1"]<=70)]
# Column1 < 25 VEYA Column2 > 70 olan satırları getir (|: koşullardan biri yeterli)
result=df[(df["Column1"]<25) | (df["Column2"]>70)]
# query() ile SQL benzeri string ifade kullanarak filtrele
result=df.query("Column1>=50 & Column1%2 == 0")
# query() sonucunu belirli sütunlarla sınırla
result=df.query("Column1>=50 & Column1%2 == 0")[["Column1","Column2"]]

print(result) 