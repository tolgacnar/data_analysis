# Pandas ve NumPy kütüphanelerini içe aktar
import pandas as pd 
import numpy as np


# --- Yorum halindeki bölüm: NaN değer içeren personel verisi ---
# personeller = [
#     {'Çalışan': 'Ahmet Yımaz', 'Departman': 'İnsan Kaynakları', 'Yaş': 30, 'Semt': np.nan, 'Maaş': 5000},
#     {'Çalışan': 'Can Ertürk', 'Departman': 'Bilgi İşlem', 'Yaş': 25, 'Semt': 'Tuzla', 'Maaş': 3000},
#     {'Çalışan': 'Hasan Korkmaz', 'Departman': np.nan, 'Yaş': 45, 'Semt': 'Maltepe', 'Maaş': np.nan},
#     {'Çalışan': 'Cenk Saymaz', 'Departman': 'İnsan Kaynakları', 'Yaş': 50, 'Semt': 'Tuzla', 'Maaş': 3500},
#     {'Çalışan': 'Ali Turan', 'Departman': 'Bilgi İşlem', 'Yaş': 23, 'Semt': 'Kadıköy', 'Maaş': np.nan},
#     {'Çalışan': 'Rıza Ertürk', 'Departman': 'Muhasebe', 'Yaş': 34, 'Semt': 'Tuzla', 'Maaş': 6500},
#     {'Çalışan': 'Mustafa Can', 'Departman': 'Bilgi İşlem', 'Yaş': 42, 'Semt': 'Maltepe', 'Maaş': np.nan}
# ]

# 10-100 arası 15 rastgele tam sayı üret ve 5x3 matrise dönüştür
data = np.random.randint(10,100,15).reshape(5,3)

# DataFrame oluştur: özel indeks ve sütun isimleriyle
df=pd.DataFrame(data, index=["a","c","e","f","h"], columns=["column1","column2","column3"]) 
# İndeksi yeniden düzenle (eksik indeksler NaN ile dolar)
df= df.reindex(["a","b","c","d","e","f","g","h"]) 

# Yeni bir sütun ekle (NaN değerler içerir)
newColumn=[np.nan,30,np.nan,51,np.nan,30,np.nan,10]
df["column4"] =newColumn




# Tüm DataFrame'i result'a ata
result=df

# column1 sütununu sil (axis=1: sütun bazlı)
result=df.drop("column1",axis=1)
# Birden fazla sütunu sil
result=df.drop(["column1","column2"],axis=1)
# Satır sil (axis=0: satır bazlı)
result=df.drop("a", axis=0)
# Birden fazla satır sil
result=df.drop(["a","b","h"], axis=0)
# Hangi hücreler NaN? (True/False matrisi)
result = df.isnull()
# Hangi hücreler dolu? (True/False matrisi)
result = df.notnull()
# Her sütundaki NaN sayısını hesapla
result = df.isnull().sum()
# column1'i NaN olan satırları getir
result = df[df["column1"].isnull()]
# column1'i NaN olan satırlardan sadece column1 sütununu getir
result = df[df["column1"].isnull()]["column1"]

# Herhangi bir NaN içeren satırları sil
result = df.dropna()
# Herhangi bir NaN içeren sütunları sil
result= df.dropna(axis=1)
# how="any": herhangi bir NaN varsa satırı sil (varsayılan)
result = df.dropna(how = "any")

# column1 ve column2'nin ikisi de NaN ise satırı sil
result = df.dropna(subset = ["column1","column2"], how ="all")
# column1 veya column2'den biri NaN ise satırı sil
result = df.dropna(subset = ["column1","column2"], how ="any")

# En az 2 dolu değer içeren satırları tut
result = df.dropna(thresh=2)
# NaN değerleri "-1" ile doldur
result = df.fillna(value="-1")
# Tüm elemanların toplamını hesapla
result = df.sum().sum()
# Toplam hücre sayısını hesapla (satır x sütun)
result = df.size

# Toplam NaN sayısını hesapla
result = df.isnull().sum().sum()
# Dolu hücre sayısını hesapla (toplam - NaN sayısı)
result = df.size -df.isnull().sum().sum()


 

# Sonucu ekrana yazdır
print(result) 