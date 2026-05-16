# Pandas kütüphanesini içe aktar
import pandas as pd 
# NumPy'dan randn fonksiyonunu içe aktar (rastgele normal dağılımlı sayılar üretmek için)
from numpy.random import randn


# 3x3 rastgele sayılardan oluşan DataFrame oluştur (özel satır ve sütun isimleriyle)
df = pd.DataFrame(randn(3,3), index =["A","B","C"], columns=["col1","col2","col3"])
print(df)
print("--------------------------------------------------------")
# loc[satır,sütun] => satır adıyla seçim
# loc["row"] => loc[:,column] => loc[:,[column1,column2]]
print(df.loc["A"])
print("--------------------------------------------------------")
# iloc ile indeks numarasıyla seçim (0 = ilk satır)
print(df.iloc[0])
# Tek sütunu DataFrame olarak seç (çift köşeli parantez)
print(df[["col1"]])
# Belirli bir hücrenin değerini getir (A satırı, col1 sütunu)
print(df.loc["A","col1"])
# Satır ve sütun aralığıyla dilimleme (A'dan B'ye, col1'e kadar)
print(df.loc["A":"B",:"col1"]) 
# Birden fazla sütunu seç
print(df.loc[:, ["col1","col2"]])
 
# col1 sütununu sil (inplace=False: orijinal df değişmez)
df.drop("col1", axis=1 , inplace=False)
print(df)


