# Pandas kütüphanesini içe aktar
import pandas as pd
# USvideos CSV dosyasını oku
df= pd.read_csv("USvideos.csv")
# print(df)                                                             # Tüm veriyi yazdır

# print(df.head(10))                                                    # İlk 10 satırı yazdır
# print(df.iloc[10:15])                                                 # 10-14 arası satırları yazdır
# result =df[5:20].head(5)                                              # 5-19 arası satırlardan ilk 5'ini al
# print(result)
# print(df.columns)                                                     # Sütun isimlerini yazdır

# Gereksiz sütunları sil
df=df.drop(["thumbnail_link","comments_disabled","ratings_disabled","video_error_or_removed","description"],axis = 1)
# Kalan sütun isimlerini yazdır
print(df.columns)
# Sütun sayısını yazdır
print(len(df.columns))
# print(df["likes"].mean())                                             # Ortalama beğeni sayısı
# print(df["dislikes"].mean())                                          # Ortalama beğenmeme sayısı

# İlk 50 videonun başlık, beğeni ve beğenmeme bilgilerini getir
result= df.head(50)[["title","likes","dislikes"]]
print(result)
# En çok izlenen videonun başlığını getir
result = df[df["views"]==df["views"].max()][["title",]].iloc[0]
print(result)

# İzlenmeye göre azalan sırada ilk 10 videoyu getir
result = df.sort_values("views",ascending= False)[["title","views"]].head(10)
print(result)

# Kategori bazlı ortalama beğeni sayısına göre sırala (en yüksekten en düşüğe)
result = df.groupby("category_id").mean(numeric_only=True).sort_values("likes",ascending= False)["likes"].head()
# Kategori bazlı toplam yorum sayısını hesapla ve sırala
result = df.groupby("category_id").sum(numeric_only=True).sort_values("comment_count",ascending= False)["comment_count"]
# Her kategoride kaç video var
result = df["category_id"].value_counts()
# Başlık uzunluğunu yeni sütun olarak ekle
df["title_len"]=df["title"].apply(len)
result = df

# Tag sayısını hesapla ("|" ile ayrılmış) ve yeni sütun olarak ekle
df["tag_count"]=df["tags"].apply(lambda x: len(x.split("|")))
result = df
# Popülerlik oranını hesapla: beğeni / (beğeni + beğenmeme)
df["popularity"]=(df["likes"]/(df["likes"]+df["dislikes"]))
print(df[["popularity","title"]].head(20))
# print(df[df["dislikes"]==0][["title","dislikes"]])                    # Hiç dislike almamış videolar

# Önce popülerliğe, eşitlik varsa beğeni sayısına göre sırala (ikisi de azalan)
result= df.sort_values(["popularity", "likes"],ascending=[False,False])[['popularity','likes','dislikes']]

# Sonucu ekrana yazdır
print(result) 
