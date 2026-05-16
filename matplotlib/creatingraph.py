# Matplotlib ve NumPy kütüphanelerini içe aktar
import matplotlib.pyplot as plt
import numpy as np

# --- Yorum halindeki bölüm: Basit çizgi grafik (format string ile) ---
"""
x= [1,2,3,4]
y= [1,4,9,16]

plt.plot(x,y,"o--r")            # o=daire işaretçi, --=kesikli çizgi, r=kırmızı
plt.axis([0,6,0,20])            # Eksen sınırlarını ayarla [xmin,xmax,ymin,ymax]

plt.title("Grafik Başlığı")
plt.xlabel("X axis")
plt.ylabel("Y axis")

plt.show()
"""
# --- Yorum halindeki bölüm: Aynı grafik üzerine 3 fonksiyon çizme ---
"""
x= np.linspace(0,2,100)                         # 0-2 arası 100 eşit aralıklı nokta
plt.plot(x,x,label="linear",color="red")         # Doğrusal: y=x
plt.plot(x,x**2,label="quadratic",color="blue")  # Karesel: y=x²
plt.plot(x,x**3,label="cubic",color="green")     # Kübik: y=x³
plt.title("Grafik Başlığı")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.legend()                                      # Lejant ekle
plt.show()
"""
# --- Yorum halindeki bölüm: Dikey alt grafiklere ayırma (3 satır) ---
"""
x= np.linspace(0,2,100) 
fig,axs=plt.subplots(3)                          # 3 satırlık alt grafik oluştur
axs[0].plot(x,x,color="red")                     # 1. grafik: doğrusal
axs[0].set_title("linear")
axs[1].plot(x,x**2,color="blue")                 # 2. grafik: karesel
axs[1].set_title("quadratic")
axs[2].plot(x,x**3,color="green")                # 3. grafik: kübik
axs[2].set_title("cubic")

plt.tight_layout()                                # Grafiklerin üst üste binmesini engelle
plt.show()
"""
# --- Yorum halindeki bölüm: 2x2 alt grafik ızgarası ---
"""
x = np.linspace(0,2,100)
fig,axs=plt.subplots(2,2)                        # 2 satır, 2 sütunluk alt grafik
fig.suptitle("grafik başlığı")                    # Ana başlık
axs[0,0].plot(x,x,color="red")                   # Sol üst: doğrusal
axs[0,0].set_title("linear")
axs[0,1].plot(x,x**2,color="blue")               # Sağ üst: karesel
axs[0,1].set_title("quadratic")
axs[1,0].plot(x,x**3,color="green")              # Sol alt: kübik
axs[1,0].set_title("cubic")
axs[1,1].plot(x,x**4,color="purple")             # Sağ alt: dördüncü derece
axs[1,1].set_title("quartic")
"""
# --- Aktif bölüm: NBA verisi ile Pandas plot ---
import pandas as pd
# NBA veri setini oku
df=pd.read_csv("C:/data_analysis/pandas/nba.csv")
# Number sütununu sil, takıma göre grupla ve sayısal sütunların ortalamasını al
df=df.drop(["Number"],axis=1).groupby("Team").mean(numeric_only=True)
# İlk 5 takımın verilerini ayrı alt grafiklerde çiz
df.head().plot(subplots=True)
# Lejant ekle
plt.legend()
# Grafiklerin üst üste binmesini engelle
plt.tight_layout

# Grafiği göster
plt.show()