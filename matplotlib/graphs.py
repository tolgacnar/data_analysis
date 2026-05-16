# Matplotlib, NumPy ve Pandas kütüphanelerini içe aktar
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd 

# --- Yorum halindeki bölüm: Yığılmış alan grafiği (stackplot) ---
"""
yil = [2019,2020,2021,2022,2023]                         # Yıllar

Oyuncu1 = [8,10,12,10,9]                                 # 1. oyuncunun yıllık gol sayıları
Oyuncu2 = [10,8,10,7,8]                                  # 2. oyuncunun yıllık gol sayıları
Oyuncu3 = [6,7,8,6,9]                                    # 3. oyuncunun yıllık gol sayıları


plt.plot([],[],color="y",label="Oyuncu 1")               # Lejant için boş çizgi
plt.plot([],[],color="r",label="Oyuncu 2")
plt.plot([],[],color="b",label="Oyuncu 3")
plt.stackplot(yil,Oyuncu1,Oyuncu2,Oyuncu3,colors=["y","r","b"])  # Yığılmış alan grafiği
plt.title("Yıllara göre goller")
plt.xlabel("Yıl")
plt.ylabel("Gol Sayısı")
plt.legend(loc="upper left")
"""
# --- Yorum halindeki bölüm: Pasta grafiği (pie chart) ---
"""
gol_Types=["Penaltı","Frikik","Açık Oyun"]               # Gol türleri

gol_Sayilari= [13,32,3]                                  # Her türün sayısı
colors=["y","r","b"]                                     # Renk paleti

# Pasta grafiği: gölge, parça ayırma ve yüzde gösterimi ile
plt.pie(gol_Sayilari,labels=gol_Types, colors=colors,shadow=True,explode=(0.05,0.05,0.05),autopct="%1.1f%%")
"""
# --- Yorum halindeki bölüm: Çubuk grafik (bar chart) ---
"""
plt.bar([0.25,1.25,2.25,3.25,4.25],[50,40,70,30,60],label="BMW")    # BMW verileri
plt.bar([0.75,1.75,2.75,3.75,4.75],[20,40,30,30,50],label="Audi")   # Audi verileri
plt.legend()
plt.xlabel("Gün")
plt.ylabel("Mesafe")
plt.title("Araçbilgileri")
"""

# --- Aktif bölüm: Histogram ---
# Yaş verileri
yaslar= [15,20,20,25,25,25,30,30,40,40,40,40,40,50,50,50,60,60,60,60,70,70,80,80,90,100]

# Yaş gruplarının sınır değerleri (10'ar aralıklı)
yas_gruplari=[0,10,20,30,40,50,60,70,80,90,100]

# Histogram çiz: çubuk tipi, genişlik oranı %80
plt.hist(yaslar,yas_gruplari,histtype="bar",rwidth=0.8) 
plt.title("Yaş Dağılımı")
plt.xlabel("Yaş")
plt.ylabel("Frekans")

# Grafiği göster
plt.show()
