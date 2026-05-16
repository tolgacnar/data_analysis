# SQLite3, Pandas ve sys kütüphanelerini içe aktar
import sqlite3
import pandas as pd
import sys

# Konsol çıktısını UTF-8 karakter kodlamasına ayarla (Türkçe karakter desteği)
sys.stdout.reconfigure(encoding='utf-8')

# df=pd.read_csv("Nobel Laureates For Literature - 1901 To 2022.csv")  # CSV dosyasından oku
# print(df) 

# df1=pd.read_json("pokemonDB_dataset.json")                           # JSON dosyasından oku
# print(df1)


# SQLite veritabanına bağlan
connection = sqlite3.connect("pokemonDB_dataset.db ")
# SQL sorgusu ile Abra tablosundaki tüm verileri oku
df=pd.read_sql_query("SELECT * FROM Abra",connection)     
# Sonucu ekrana yazdır
print(df)  