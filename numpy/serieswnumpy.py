# NumPy kütüphanesini içe aktar
import numpy as np 
# --- arange ile array oluşturma ---
print("Creating Array with arange")
result = np.arange(0,10,2)          # 0'dan 10'a kadar 2'şer artarak
print(result)
print("\n")
# --- Sıfırlardan oluşan array ---
print("Creating Array with zeros")
result=np.zeros(10)                 # 10 elemanlı sıfır dizisi
print(result)
print("\n")
# --- Birlerden oluşan array ---
print("Creating Array with ones")
result=np.ones(10)                  # 10 elemanlı bir dizisi
print(result)
print("\n")
# --- Birim matris (identity matrix) ---
print("Creating Array with eye")
result=np.eye(5)                    # 5x5 birim matris
print(result)
print("\n")
# --- Eşit aralıklı sayılar ---
print("Creating Array with linspace")
result=np.linspace(1,2,5)           # 1 ile 2 arasında eşit aralıklı 5 sayı
print(result)
print("\n")
# --- 0-1 arası uniform rastgele sayılar ---
print("Creating Array with random.rand")
result=np.random.rand(5)            # 0-1 arası 5 rastgele sayı
print(result)
print("\n")
# --- Normal dağılımlı rastgele sayılar ---
print("Creating Array with random.randn")
result=np.random.randn(5)           # Standart normal dağılımdan 5 sayı
print(result)
print("\n")
# --- Tam sayı rastgele sayılar ---
print("Creating Array with random.randint")
result=np.random.randint(0,10,5)    # 0-10 arası 5 rastgele tam sayı
print(result)
print("\n")
# --- 2D rastgele tam sayı matrisi ---
print("Creating 2D Array")
result=np.random.randint(0,10,(5,5)) # 5x5 rastgele tam sayı matrisi
print(result)
print("\n")

# --- Çok boyutlu array oluşturma (reshape) ---
np_array=np.arange(100)              # 0-99 arası 100 elemanlı array
print("Creating multi dimension Array")
np_multi=np_array.reshape(10,10)     # 10x10 matrise dönüştür
print("\n")
print(np_multi)
print("\n")
# Tüm elemanların toplamı
print("Sum of all the elements in the array")
print(np_multi.sum())
print("\n")
# Sütun bazlı toplam (axis=0: dikey yönde)
print("Sum of elements along axis 0")
print(np_multi.sum(axis=0))
print("\n")
# Satır bazlı toplam (axis=1: yatay yönde)
print("Sum of elements along axis 1")
print(np_multi.sum(axis=1))
print("\n")

# --- İstatistiksel işlemler ---
rnd_numbers = np.random.randint(1,100,10) # 1-100 arası 10 rastgele sayı
print(rnd_numbers)
print("\n")
# Maksimum değer
result=rnd_numbers.max()
print("Maximum value in the array")
print(result)
print("\n")
# Minimum değer
result=rnd_numbers.min()
print("Minimum value in the array")
print(result)
print("\n")
# Minimum değerin indeksi
result=rnd_numbers.argmin()
print("Index of minimum value in the array")
print(result)
print("\n")
# Maksimum değerin indeksi
result=rnd_numbers.argmax()
print("Index of maximum value in the array")
print(result)
print("\n")
# Ortalama
print(rnd_numbers.mean())
print("\n")
# Standart sapma
print(rnd_numbers.std())
print("\n")
# Varyans
print(rnd_numbers.var())
print("\n")
# Küçükten büyüğe sırala (yerinde değiştirir, None döner)
print(rnd_numbers.sort())
print("\n")
# Sıralama indekslerini getir
print(rnd_numbers.argsort())
print("\n")