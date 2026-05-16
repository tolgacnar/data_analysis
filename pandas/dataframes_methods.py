# Pandas ve NumPy kütüphanelerini içe aktar
import pandas as pd
import numpy as np

# --- Yorum halindeki bölüm: DataFrame metotları (apply, unique, sort vb.) ---
# data = {

#     "Column1": [0,1,2,3,4],
#     "Column2": [5,6,7,8,9],
#     "Column3": ["abc","bca","ade","cba","dea"],


# }


# df= pd.DataFrame(data)                                     # Dictionary'den DataFrame oluştur
# result= df                                                  # DataFrame'i result'a ata
# def kareal(x):                                              # Kare alma fonksiyonu tanımla
#     return x*x

# kareal2 = lambda x : x*x                                   # Lambda ile kare alma fonksiyonu
# result=df["Column2"].apply(kareal)                          # Column2'ye kare alma fonksiyonunu uygula
# result=df["Column2"].unique()                               # Column2'deki benzersiz değerleri getir
# result= df["Column2"].nunique()                             # Column2'deki benzersiz değer sayısını getir
# result= df["Column2"].value_counts()                        # Column2'deki değerlerin frekansını hesapla
# result=df["Column2"]*2                                      # Column2'deki tüm değerleri 2 ile çarp
# result=df["Column1"].apply(kareal)                          # Column1'e kare alma fonksiyonunu uygula
# result=df["Column1"].apply(kareal2)                         # Column1'e lambda kare fonksiyonunu uygula
# result=df["Column3"].apply(lambda x: x.upper())             # Column3'teki stringleri büyük harfe çevir
# result=df["Column3"].apply(len)                             # Column3'teki stringlerin uzunluklarını hesapla

# df["Column4"]=df["Column3"].apply(len)                      # Yeni Column4 sütunu: string uzunlukları
# result=df.columns                                           # Tüm sütun isimlerini listele
# result=len(df.index)                                        # Satır sayısını hesapla
# result=df.info()                                            # DataFrame hakkında özet bilgi al
# result= df.sort_values("Column3", ascending=False)          # Column3'e göre azalan sırala
# result= df.sort_values("Column3")                           # Column3'e göre artan sırala


# Aylık kategori bazlı gelir verisi oluştur
data= {
    "Ay": ["Mayıs","Haziran","Nisan","Mayıs","Haziran","Nisan","Temmuz"],
    "Kategori":["Elektronik","Elektronik","Elektronik","Kitap","Kitap","Kitap","Giyim "],
    "Gelir":[20,30,15,14,32,42,55]

}
# Dictionary'den DataFrame oluştur
df=pd.DataFrame(data)
# Pivot tablo oluştur: satırlar=Ay, sütunlar=Kategori, değerler=Gelir
df=df.pivot_table(index="Ay", columns="Kategori", values="Gelir")



# Sonucu result değişkenine ata
result=df



# Sonucu ekrana yazdır
print(result)
