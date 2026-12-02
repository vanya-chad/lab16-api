import os
import json
import requests
import pandas as pd
from datetime import datetime

# ============================================================
# ЗАДАНИЕ 1. Первый GET-запрос
# ============================================================
print("--- Задание 1: GET-запрос ---")
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print("Статус-код:", response.status_code)

# ============================================================
# ЗАДАНИЕ 2. Разбор ответа: имена пользователей
# ============================================================
print("\n--- Задание 2: Разбор JSON ---")
data = response.json()
print("Всего пользователей:", len(data))

for user in data:
    print(user["name"], "-", user["email"])

print("\nГород первого пользователя:", data[0]["address"]["city"])

# ============================================================
# ЗАДАНИЕ 3. Данные API в DataFrame
# ============================================================
print("\n--- Задание 3: DataFrame ---")
df = pd.DataFrame(data)
print(df[["id", "name", "username", "email", "phone", "website"]].head())

# ============================================================
# ЗАДАНИЕ 4. Сохранение датасета в CSV и JSON
# ============================================================
print("\n--- Задание 4: Сохранение в CSV и JSON ---")
os.makedirs("data", exist_ok=True)

df_flat = df[["id", "name", "username", "email", "phone", "website"]]
df_flat.to_csv("data/users.csv", index=False, encoding="utf-8")

with open("data/users.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Файлы сохранены:", os.listdir("data"))

# ============================================================
# ЗАДАНИЕ 5. Грязные данные: пропуски и дубликаты
# ============================================================
print("\n--- Задание 5: Пропуски и дубликаты ---")
dirty = [dict(u) for u in data]
dirty[0]["email"] = None
dirty.append(dirty[1])

df_dirty = pd.DataFrame(dirty)
df_dirty = df_dirty[["id", "name", "email"]]

print("Пропуски по колонкам:")
print(df_dirty.isnull().sum())
print("Найдено дубликатов:", df_dirty.duplicated().sum())

# ============================================================
# ЗАДАНИЕ 6. Функция бэкапа данных с датой в имени
# ============================================================
print("\n--- Задание 6: Бэкап с датой ---")

def fetch_and_backup(url, folder="data"):
    """Делает GET-запрос и сохраняет ответ с датой в имени файла."""
    response = requests.get(url)
    if response.status_code != 200:
        print("Запрос не удался, код:", response.status_code)
        return None

    data = response.json()
    stamp = datetime.now().strftime("%Y-%m-%d")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"users_{stamp}.json")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("Бэкап сохранён:", path)
    return pd.DataFrame(data)

df_backup = fetch_and_backup(url)
print("\nВсе файлы в data/:", os.listdir("data"))
