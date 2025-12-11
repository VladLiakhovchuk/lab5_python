# task1.py

def custom_sort_key(word):
    """
    Функція-ключ для правильного сортування.
    Порядок: Українські слова -> Англійські слова.
    Всередині мови сортування згідно з абеткою, ігноруючи регістр.
    """
    # Еталонний порядок літер: спочатку українські (включаючи проблемні), потім англійські
    alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюяabcdefghijklmnopqrstuvwxyz"
    
    word_lower = word.lower()
    key_indices = []
    
    for char in word_lower:
        if char in alphabet:
            # Якщо літера є в нашому еталоні, беремо її індекс
            key_indices.append(alphabet.index(char))
        else:
            # Якщо це спецсимвол (пробіл, дефіс), даємо йому пріоритет (наприклад, перед усіма)
            key_indices.append(-1)
            
    return key_indices

# 2.1 Формуємо список згідно з вимогами (не менше 10 елементів)
# Вимоги: Eng small/Big, Ukr small/Big, Ukr специфічні (і, ї, є)
my_list = [
    "Apple",            # Eng Big
    "banana",           # Eng small
    "zebra",            # Eng small
    "Windows",          # Eng Big
    "іриска",           # Ukr small 'і'
    "Іван",             # Ukr Big 'І'
    "їжак",             # Ukr small 'ї'
    "Їдальня",          # Ukr Big 'Ї'
    "єнот",             # Ukr small 'є'
    "Європа",           # Ukr Big 'Є'
    "абрикос",          # Ukr small
    "Яблуко",           # Ukr Big
    "ґанок",            # Ukr 'ґ'
    "біоресурси"        # Ukr small
]

print("--- Заданий список ---")
print(my_list)

# 2.2 Сортуємо, використовуючи наш ключ
sorted_list = sorted(my_list, key=custom_sort_key)

print("\n--- Відсортований список (Ukr -> Eng, Case Insensitive) ---")
print(sorted_list)