# NumPy kütüphanesini içe aktar
import numpy as np


# 10-100 arası 6 rastgele tam sayıdan oluşan iki array oluştur
numbers1=np.random.randint(10,100,6)
numbers2=np.random.randint(10,100,6)
print(numbers1)
print(numbers2)
# İki array'i eleman bazlı topla
result=numbers1+numbers2
print("\n")
# Sinüs fonksiyonunu uygula (eleman bazlı)
result=np.sin(numbers1)

# Karekök fonksiyonunu uygula (eleman bazlı)
result=np.sqrt(numbers1)

# 1D array'leri 2x3 matrise dönüştür
mnumbers1=numbers1.reshape(2,3)
mnumbers2=numbers2.reshape(2,3)

# Dikey birleştirme (alt alta yığma)
result=np.vstack((mnumbers1,mnumbers2))
# Yatay birleştirme (yan yana yığma)
result=np.hstack((mnumbers1,mnumbers2))

# 50'den büyük veya eşit değerleri boolean maske ile bul
result = numbers1>=50

# Boolean maske ile filtrelenmiş değerleri yazdır
print(numbers1[result])




# Sonucu yazdır
print(result)