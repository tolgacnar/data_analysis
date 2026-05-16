# NumPy ve Pandas kütüphanelerini içe aktar
import numpy as np
import pandas as pd 

# Personel bilgilerini dictionary olarak tanımla
personeller = {
    'Çalışan': ['Ahmet Yılmaz','Can Ertürk','Hasan Korkmaz','Cenk Saymaz','Ali Kılıç','Ayşe Demir','Zeynep Yılmaz'],
    'Departman': ['İnsan Kaynakları','Bilgi İşlem','Muhasebe','İnsan Kaynakları','Bilgi İşlem','Muhasebe','Satış'],
    'Yaş': [30,25,45,50,23,34,42],
    'Semt': ['Kadıköy','Tuzla','Maltepe','Tuzla','Maltepe','Tuzla','Kadıköy'],
    'Maaş': [5000,3000,4000,3500,2750,6500,4500]
}

# Dictionary'den DataFrame oluştur
df = pd.DataFrame(personeller)
# result=df                                                              # Tüm DataFrame'i göster
# result= df["Maaş"].sum()                                              # Toplam maaşı hesapla
# result =df.groupby(["Departman","Semt"]).groups                        # Departman ve Semt'e göre grupla, grup anahtarlarını göster
# result = df.groupby("Semt")                                           # Semt'e göre grupla (GroupBy nesnesi döner)
# for name, group in df.groupby("Departman"):                           # Departman bazlı grupları döngüyle yazdır
#     print(name)
#     print("----------------------")
#     print(group)
    
# result = df.groupby("Semt").get_group("Kadıköy")                      # Semt'i Kadıköy olanları getir
# result =df.groupby("Departman").get_group("Muhasebe")                 # Departmanı Muhasebe olanları getir

# result = df.groupby("Departman").mean(numeric_only=True)              # Departman bazlı sayısal ortalamaları hesapla
# result = df.groupby("Departman")["Maaş"].mean()                      # Departman bazlı ortalama maaşı hesapla

# result=df.groupby("Departman")["Çalışan"].count()                     # Departman bazlı çalışan sayısını hesapla
# Departman bazlı Yaş ve Maaş sütunlarının ortalamasını hesapla (agg ile)
result = df.groupby("Departman")[["Yaş","Maaş"]].agg(np.mean) 

# Muhasebe departmanının Yaş ve Maaş sütunları için ortalama, min ve max değerlerini hesapla
result = df.groupby("Departman")[["Yaş","Maaş"]].agg([np.mean,np.min,np.max]).loc["Muhasebe"]




# Sonucu ekrana yazdır


print(result)
 