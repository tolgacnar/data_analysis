# NumPy kütüphanesini içe aktar
import numpy as np  
# Python listesinden NumPy array'i oluştur
pylist= [1,2,3,4,5,6,7,8,9,10]
np_arr = np.array(pylist)
print(np_arr)
# NumPy array tipini yazdır
print(type(np_arr))
# Python liste tipini yazdır
print(type(pylist))

# 2D Python listesi oluştur
py_multi= [[1,2],[3,4],[5,6],[7,8]]
# 1D array'i 5x2 matrise dönüştür (reshape)
np_multi = np_arr.reshape(5,2)
print(py_multi)
print(np_multi)

# 2D array'in özelliklerini yazdır
print(np_multi.ndim)        # Boyut sayısı (2)
print(np_multi.shape)       # Şekil (5,2)
print(np_multi.size)        # Toplam eleman sayısı (10)
print(np_multi.itemsize)    # Her elemanın byte cinsinden boyutu

# 1D array'in özelliklerini yazdır
print(np_arr.shape)         # Şekil (10,)
print(np_arr.ndim)          # Boyut sayısı (1)
print(np_arr.size)          # Toplam eleman sayısı (10)
print(np_arr.itemsize)      # Her elemanın byte cinsinden boyutu
