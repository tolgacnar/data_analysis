# Matplotlib ve NumPy kütüphanelerini içe aktar
import matplotlib.pyplot as plt
import numpy as np


# X ve Y eksenlerini numpy array olarak tanımla
x= np.array([1,2,3,4,5])
y= np.array([1,2,3,4,5])

# Çizgi grafik çiz: işaretçi=daire, çizgi=kesikli, renk=kırmızı, etiket=y=x
plt.plot(x,y,marker="o", linestyle="--", color="red", label="y=x")
# Grafik başlığı ekle
plt.title("Matplotlib Intro")
# X ekseni etiketi
plt.xlabel("X-axis")
# Y ekseni etiketi
plt.ylabel("Y-axis")
# Lejant (açıklama) ekle
plt.legend()
# Izgara çizgilerini göster
plt.grid(True)
# Grafiği göster
plt.show()

# Yeni x dizisi tanımla
x=np.array([0,1,2,3])

# Aynı grafik üzerine x² ve x³ fonksiyonlarını çiz
plt.plot(x,x**2)
plt.plot(x,x**3)
# Grafiği göster
plt.show()