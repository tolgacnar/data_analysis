# Pandas kütüphanesini içe aktar
import pandas as pd

# --- Yorum halindeki bölüm: Merge (birleştirme) örnekleri ---
# customers ={                                                         # Müşteri verisi dictionary'si

#     "CustomerId": [1,2,3,4],
#     "FirstName": ["Ahmet","Ali","Yagmur","Cinar"],
#     "LastName":["Yilmaz","Kaya","Demir","Gok"],
     

#  }

# orders = {                                                           # Sipariş verisi dictionary'si
#     "OrderId":[10,11,12,13],
#     "CustomerId": [1,2,5,7],
#     "OrderDate": ["2022-01-01", "2022-01-02", "2022-01-03", "2022-01-04"],
#     "Amount": [100,200,300,400]
# }

# df_customers = pd.DataFrame(customers, columns=["CustomerId","FirstName","LastName"])  # Müşteri DataFrame'i
# df_orders= pd.DataFrame(orders, columns=["OrderId","CustomerId","OrderDate","Amount"]) # Sipariş DataFrame'i

# print("------------------------------------------------")
# print(df_customers)
# print("------------------------------------------------")
# print(df_orders)
# print("------------------------------------------------")

# result = pd.merge(df_customers,df_orders, how= "inner")             # Inner join: sadece eşleşen CustomerId'ler
# result= pd.merge(df_customers,df_orders, how= "left")               # Left join: tüm müşteriler + eşleşen siparişler
# result= pd.merge(df_customers,df_orders, how= "right")              # Right join: tüm siparişler + eşleşen müşteriler
# print(result)

# İlk müşteri grubu (A) verisini dictionary olarak tanımla
customersA ={

    "CustomerId": [1,2,3,4],
    "FirstName": ["Ahmet","Ali","Yagmur","Cinar"],
    "LastName":["Yilmaz","Kaya","Demir","Gok"],
     

 }

# İkinci müşteri grubu (B) verisini dictionary olarak tanımla
customersB ={

    "CustomerId": [1,2,3,4],
    "FirstName": ["Mehmet","Ayse","Fatma","Zeynep"],
    "LastName":["Kara","Yilmaz","Aslan","Demir"],
     

 }

# Her iki dictionary'den DataFrame oluştur
df_customersA= pd.DataFrame(customersA, columns= ["CustomerId","FirstName","LastName"])
df_customersB= pd.DataFrame(customersB, columns= ["CustomerId","FirstName","LastName"])
print("------------------------------------------------")
print(df_customersA)
print("------------------------------------------------")
print(df_customersB)
print("------------------------------------------------")
# result = pd.concat([df_customersA,df_customersB])                    # Dikey birleştirme (alt alta)
# Yatay birleştirme (yan yana, axis=1)
result= pd.concat([df_customersA,df_customersB], axis=1)

# Sonucu ekrana yazdır
print(result)