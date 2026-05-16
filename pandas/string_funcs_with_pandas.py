# Pandas kütüphanesini içe aktar
import pandas as pd

# IMBD.csv dosyasını latin-1 karakter kodlamasıyla oku
data = pd.read_csv("IMBD.csv", encoding="latin-1")

# Eksik (NaN) değer içeren satırları kalıcı olarak sil
data.dropna(inplace = True)


# data["title"]=data["title"].str.upper()                              # Başlıkları büyük harfe çevir
# data["index"]=data["title"].str.find("A")                            # Başlıklarda "A" harfinin ilk geçtiği indeksi bul
# data=data[data.title.str.contains('Saul')]                           # Başlığında 'Saul' geçen satırları filtrele
# data = data.title.str.replace(" ", "_").str.replace("*", "")         # Başlıklardaki boşlukları "_" ile, "*" işaretlerini silerek değiştir


# Başlığı tam 2 kelimeden oluşan satırları bul ve bu başlıkları Firstname - Lastname olarak ikiye ayır
data[["Firstname","Lastname"]]=data["title"].loc[data["title"].str.split().str.len()==2].str.split(expand=True)
# İlk 10 satırı ekrana yazdır
print(data.head(10))  
# print(data.columns)                                                  # Sütun isimlerini yazdır
# print(data)                                                          # Tüm veriyi yazdır