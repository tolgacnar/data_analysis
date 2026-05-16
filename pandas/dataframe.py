# Pandas kütüphanesini içe aktar
import pandas as pd

# İki adet Series oluştur
s1= pd.Series([3,4,5,6])
s2= pd.Series([10,20,30,40])
# Series'leri birleştirerek DataFrame oluştur (sütun bazlı)
df= pd.DataFrame({"col1":s1, "col2":s2})
print("------------------------------------------------")
print(df)
print("------------------------------------------------")

# Liste içinde listelerden DataFrame oluştur ve sütun isimlerini belirle
s3= pd.DataFrame([['john',23],['smith',23],['alex',23]],columns=["name","age"])
print("------------------------------------------------")
print(s3)
print("------------------------------------------------")   

# İç içe listeden DataFrame oluştur, özel indeks ve sütun isimleri ver
list=[["Ahmet",50],["Ali",60],["Yagmur",70],["Cinar",80]]
s4= pd.DataFrame(list, index=["a","b","c","d"], columns=["name","age"])
print("------------------------------------------------")
print(s4)
print("------------------------------------------------")  

# Dictionary'den DataFrame oluştur (anahtar = sütun adı, değer = sütun verisi)
dict= {"name":["Ahmet","Ali","Yagmur","Cinar"],"age":[50,60,70,80]}
s5= pd.DataFrame(dict)
print("------------------------------------------------")
print(s5)
print("------------------------------------------------")  
# Dictionary listesinden DataFrame oluştur (her dict bir satır) ve özel indeks ata
dict_list=[{"name":"Ahmet","age":50},{"name":"Ali","age":60},{"name":"Yagmur","age":70},{"name":"Cinar","age":80}]
s6= pd.DataFrame(dict_list,index=["a","b","c","d"])
print("------------------------------------------------")
print(s6)
print("------------------------------------------------")    