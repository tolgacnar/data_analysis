# Pandas ve NumPy kütüphanelerini içe aktar
import pandas as pd
import numpy as np

# pandas_series  =pd.Series()                            # Boş bir Series oluştur
# print(type(pandas_series))                              # Tipini yazdır

# Farklı veri tiplerinden listeler oluştur
numbers = [1,2,3,4,5]
letters = ['a','b','c','d','e']
mixed=['hello', 3.14, 56,True]
dict= {'a':1,'b':2,'c':3,'d':4,'e':5}
# 1-100 arası 10 rastgele tam sayı üret
random_numbers= np.random.randint(1,100,10)
# Farklı kaynaklardan Pandas Series oluştur
pandas_series = pd.Series(numbers)
pandas_series2=pd.Series(letters)
pandas_series3=pd.Series(mixed)
# Dictionary'den Series oluştur (anahtar = indeks)
pandas_series4=pd.Series(dict)
pandas_series5=pd.Series(random_numbers)
# Özel indeksli Series oluştur (değerler ve indeksler ayrı listeler)
pandas_series6= pd.Series([20,30,40,50], ["a","b","c","d"])
# Oluşturulan Series'leri ekrana yazdır
print(f"First pandas series:\n{pandas_series}\n")
print(f"Second pandas series:\n{pandas_series2}\n")
print(f"Third pandas series:\n{pandas_series3}\n")
print(f"Fourth pandas series:\n{pandas_series4}\n")
print(f"Fifth pandas series:\n{pandas_series5}\n")
print(f"Sixth pandas series:\n{pandas_series6}\n")
# İndeks ile değere erişim
print(f"Value of sixth pandas series with index a: {pandas_series6["a"]}")
# Series özellikleri
print(pandas_series.ndim)       # Boyut sayısı (1D)
print(pandas_series.size)       # Eleman sayısı
print(pandas_series.shape)      # Şekil (tuple)
print(pandas_series.index)      # İndeks bilgisi
print(pandas_series.values)     # Değerler (NumPy array)
print(pandas_series.dtype)      # Veri tipi
print(pandas_series.sum())      # Toplam
print(pandas_series.mean())     # Ortalama
print(pandas_series.min())      # Minimum değer
print(pandas_series.max())      # Maksimum değer
# 2'den büyük veya eşit değerleri filtrele
print(pandas_series[pandas_series>=2])

# İki yılın satış verisiyle Series oluştur
opel2018=pd.Series([20,30,40,10],["a","b","c","d"])
opel2019=pd.Series([40,30,40,10],["a","b","k","d"])
# İki Series'i topla (ortak olmayan indeksler NaN olur)
total =opel2018+opel2019
# "a" indeksinin toplam değerini yazdır
print(total["a"])