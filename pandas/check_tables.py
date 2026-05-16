import json
import sqlite3
import pandas as pd

# JSON'u oku
with open("pokemonDB_dataset.json", encoding="utf-8") as f:
    data = json.load(f)

connection = sqlite3.connect("pokemonDB_dataset.db")

# Her Pokemon'u ayrı tablo olarak kaydet
for pokemon_name, pokemon_data in data.items():
    # Tablo adı olarak kullanmak için özel karakterleri temizle
    table_name = pokemon_name.replace(" ", "_").replace("-", "_")
    df = pd.DataFrame([pokemon_data])
    df.to_sql(table_name, connection, if_exists="replace", index=False)

connection.close()
print(f"Toplam {len(data)} Pokemon tablosu oluşturuldu!")
