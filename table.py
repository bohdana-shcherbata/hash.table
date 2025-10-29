"""
=============================
Тема: Хеш-функції у Python
=============================
"""

# -------------------------------------
# Завдання 1 — Хеш рядка
# -------------------------------------
# Напиши функцію, яка приймає рядок і повертає його хеш за допомогою hash().
# Додатково: перевір, чи однаковий хеш у двох однакових рядків і різний для різних рядків.

def hash_string(s):
    return hash(s)

# Приклади виклику:

print(hash_string("apple"))
print(hash_string("banana"))
print("Однакові рядки:", hash_string("apple") == hash_string("apple"))
print("Різні рядки:", hash_string("apple") == hash_string("banana"))
print("-" * 50)


# -------------------------------------
# Завдання 2 — Хеш числа
# -------------------------------------
# Створи словник, де ключами будуть числа від 1 до 10,
# а значеннями — їхні хеші.
number_hashes = {}

for i in range(1, 11):
    number_hashes[i] = hash(i)

print(number_hashes)
print("-" * 50)


# -------------------------------------
# Завдання 3 — Перевірка унікальності
# -------------------------------------
# Є список рядків: words = ["apple", "banana", "apple", "orange", "banana"]
# Використай хеші, щоб визначити кількість унікальних елементів без використання set().

words = ["apple", "banana", "apple", "orange", "banana"]
unique_hashes = {}

for word in words:
    h = hash(word)
    unique_hashes[h] = word  # якщо хеш повториться — значення оновиться, ключ залишиться унікальним

print("Кількість унікальних елементів:", len(unique_hashes))
print(unique_hashes)
print("-" * 50)


# -------------------------------------
# Завдання 4 — Хеш словника
# -------------------------------------
# Створи словник, де ключем буде кортеж (ім’я, вік),
# а значенням — оцінка. Використай hash() для перевірки унікальності ключів.

students_scores = {}
students_scores[("Ivan", 20)] = 90
students_scores[("Olga", 19)] = 100
students_scores[("Ivan", 20)] = 95  # той самий ключ, оновить значення

for key, value in students_scores.items():
    print(f"{key} -> hash: {hash(key)} -> score: {value}")
print("-" * 50)


# -------------------------------------
# Завдання 5 — Власна проста хеш-функція
# -------------------------------------
# 1) переведи всі символи в коди ASCII (ord())
# 2) підсумуй коди
# 3) візьми залишок від ділення на 10

def simple_hash(s):
    total = 0
    for ch in s:
        total += ord(ch)
    return total % 10

print(f"apple -> {simple_hash('apple')}")
print(f"banana -> {simple_hash('banana')}")
print(f"orange -> {simple_hash('orange')}")
print(f"pear -> {simple_hash('pear')}")
print(f"grape -> {simple_hash('grape')}")
print("-" * 50)
