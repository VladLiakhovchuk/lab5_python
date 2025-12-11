# task3.py
import json

file_name = "group_data.json"

print(f"--- Читання даних з файлу {file_name} ---")

try:
    # 4. Читання файлу
    with open(file_name, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
    
    # Вивід у консоль
    for surname, details in loaded_data.items():
        name = details[0]
        patronymic = details[1]
        year = details[2]
        print(f"{surname} {name} {patronymic}, {year} р.н.")

except FileNotFoundError:
    print("Файл не знайдено. Спочатку запустіть task2.py!")
except Exception as e:
    print(f"Помилка: {e}")