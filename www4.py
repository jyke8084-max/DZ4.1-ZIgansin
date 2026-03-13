"""
Лабораторная работа 3: Генераторы списков
"""


def print_header(title):
    """Выводит заголовок раздела."""
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)


def task1_basic_generators():
    """Базовые генераторы списков."""
    print_header("ЗАДАЧА 1: БАЗОВЫЕ ГЕНЕРАТОРЫ")

    # 1. Список кубов чисел от 1 до 5
    cubes = [x ** 3 for x in range(1, 6)]
    print(f"1. Кубы чисел 1-5: {cubes}")

    # 2. Список четных чисел от 0 до 20
    evens = [x for x in range(21) if x % 2 == 0]
    print(f"\n2. Четные числа 0-20: {evens[:5]}...")

    # 3. Символы строки в верхнем регистре
    text = "python"
    uppercase_chars = [char.upper() for char in text]
    print(f"\n3. Символы '{text}' в верхнем регистре: {uppercase_chars}")

    # 4. Список длин слов
    words = ["яблоко", "банан", "апельсин", "киви"]
    lengths = [len(word) for word in words]
    print(f"\n4. Длины слов {words}: {lengths}")

    # 5. Преобразование типов
    numbers_str = ["1", "2", "3", "4", "5"]
    numbers_int = [int(x) for x in numbers_str]
    print(f"\n5. Преобразование {numbers_str} в int: {numbers_int}")


def task2_conditional_generators():
    """Генераторы списков с условиями."""
    print_header("ЗАДАЧА 2: ГЕНЕРАТОРЫ С УСЛОВИЯМИ")

    numbers = list(range(1, 21))
    print(f"Исходный список: {numbers}")

    # 1. Числа, делящиеся на 3
    divisible_by_3 = [x for x in numbers if x % 3 == 0]
    print(f"\n1. Числа, делящиеся на 3: {divisible_by_3}")

    # 2. Числа больше 10
    greater_than_10 = [x for x in numbers if x > 10]
    print(f"\n2. Числа больше 10: {greater_than_10}")

    # 3. Числа от 5 до 15
    between_5_15 = [x for x in numbers if 5 <= x <= 15]
    print(f"\n3. Числа от 5 до 15: {between_5_15}")

    # 4. Слова длиннее 4 букв
    fruits = ["яблоко", "груша", "банан", "апельсин", "киви", "арбуз"]
    long_fruits = [fruit for fruit in fruits if len(fruit) > 4]
    print(f"\n4. Фрукты длиннее 4 букв: {long_fruits}")

    # 5. Слова, начинающиеся с гласной
    vowels = "аеёиоуыэюя"
    names = ["анна", "борис", "елена", "иван", "ольга", "юрий"]
    vowel_words = [word for word in names if word[0].lower() in vowels]
    print(f"\n5. Слова на гласную: {vowel_words}")


def task3_if_else_generators():
    """Генераторы с if-else в выражении."""
    print_header("ЗАДАЧА 3: IF-ELSE В ГЕНЕРАТОРАХ")

    numbers = list(range(1, 11))
    print(f"Исходный список: {numbers}")

    # 1. Четные/нечетные
    parity = ["четное" if x % 2 == 0 else "нечетное" for x in numbers]
    print("\n1. Четность чисел:")
    for i in range(len(numbers)):
        print(f"   {numbers[i]} - {parity[i]}")

    # 2. Оценки: сдал/не сдал
    grades = [3, 5, 4, 2, 5, 3, 4, 5]
    results = ["сдал" if grade >= 4 else "не сдал" for grade in grades]
    print(f"\n2. Результаты по оценкам {grades}: {results}")

    # 3. Положительные/отрицательные/ноль
    mixed = [-5, 10, 0, -3, 7, 0, -1]
    signs = ["+" if x > 0 else "-" if x < 0 else "0" for x in mixed]
    print(f"\n3. Знаки чисел {mixed}: {signs}")

    # 4. Температурные зоны
    temps = [-10, 0, 10, 20, 30, 40]
    zones = ["мороз" if t < 0 else
             "прохладно" if t < 15 else
             "тепло" if t < 25 else
             "жарко" for t in temps]
    print(f"\n4. Температурные зоны для {temps}: {zones}")


def task4_matrix_generators():
    """Создание и работа с матрицами через генераторы."""
    print_header("ЗАДАЧА 4: МАТРИЦЫ И ВЛОЖЕННЫЕ ГЕНЕРАТОРЫ")

    # 1. Создание матрицы 3x3
    matrix = [[i * 3 + j + 1 for j in range(3)] for i in range(3)]
    print("1. Матрица 3x3:")
    for row in matrix:
        print(f"   {row}")

    # 2. Таблица умножения 5x5
    mult_table = [[(i + 1) * (j + 1) for j in range(5)] for i in range(5)]
    print("\n2. Таблица умножения 5x5:")
    for i, row in enumerate(mult_table):
        print(f"   {i + 1}: {row}")

    # 3. "Расплющивание" матрицы
    flat = [num for row in matrix for num in row]
    print(f"\n3. Расплющенная матрица: {flat}")

    # 4. Транспонирование матрицы
    transposed = [[matrix[j][i] for j in range(3)] for i in range(3)]
    print("\n4. Транспонированная матрица:")
    for row in transposed:
        print(f"   {row}")

    # 5. Диагональ матрицы
    diagonal = [matrix[i][i] for i in range(3)]
    print(f"\n5. Главная диагональ: {diagonal}")


def task5_nested_loops():
    """Вложенные циклы в генераторах."""
    print_header("ЗАДАЧА 5: ВЛОЖЕННЫЕ ЦИКЛЫ")

    # 1. Все пары чисел
    pairs = [(x, y) for x in range(1, 4) for y in range(1, 4)]
    print(f"1. Все пары чисел от 1 до 3: {pairs}")

    # 2. Декартово произведение
    colors = ["красный", "зеленый", "синий"]
    sizes = ["S", "M", "L"]
    products = [f"{color} {size}" for color in colors for size in sizes]
    print(f"\n2. Декартово произведение:")
    for i in range(0, 9, 3):
        print(f"   {products[i:i + 3]}")


def task6_student_data():
    """Обработка данных студентов через генераторы."""
    print_header("ЗАДАЧА 6: ОБРАБОТКА ДАННЫХ СТУДЕНТОВ")

    students = [
        {"name": "Анна", "age": 20, "grades": [4, 5, 4, 3], "group": "ПИН-231"},
        {"name": "Борис", "age": 19, "grades": [3, 4, 3, 5], "group": "ПИН-232"},
        {"name": "Виктор", "age": 21, "grades": [5, 5, 5, 5], "group": "ПИН-231"},
        {"name": "Галина", "age": 20, "grades": [4, 4, 3, 4], "group": "ПИН-233"},
        {"name": "Дмитрий", "age": 22, "grades": [3, 3, 4, 3], "group": "ПИН-232"}
    ]

    # 1. Имена всех студентов
    names = [s["name"] for s in students]
    print(f"1. Имена студентов: {names}")

    # 2. Средний балл каждого студента
    averages = [sum(s["grades"]) / len(s["grades"]) for s in students]
    print(f"\n2. Средние баллы: {averages}")

    # 3. Имена студентов старше 20
    older = [s["name"] for s in students if s["age"] > 20]
    print(f"\n3. Студенты старше 20 лет: {older}")

    # 4. Студенты со средним баллом > 4.0
    good = [s["name"] for s in students if sum(s["grades"]) / len(s["grades"]) > 4.0]
    print(f"\n4. Студенты со средним баллом > 4.0: {good}")


def task7_real_world_examples():
    """Практические примеры из реальной жизни."""
    print_header("ЗАДАЧА 7: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")

    # 1. Очистка данных
    raw_data = [" Иван ", "ПЕТР ", " Мария ", "АННА"]
    cleaned = [name.strip().title() for name in raw_data]
    print(f"1. Очищенные имена: {raw_data} → {cleaned}")

    # 2. Фильтрация валидных email
    emails = ["user@example.com", "invalid-email", "test@gmail.com", "no-at-sign"]
    valid = [email for email in emails if "@" in email and "." in email]
    print(f"\n2. Валидные email: {valid}")

    # 3. Конвертация валют
    rate = 90  # руб за доллар
    prices_usd = [10, 20, 50, 100]
    prices_rub = [p * rate for p in prices_usd]
    print(f"\n3. Цены в рублях: {prices_usd} USD → {prices_rub} RUB")

    # 4. Анализ текста
    text = "Python — это мощный и простой язык программирования."
    words = text.lower().replace(".", "").replace("—", "").split()
    long_words = [word for word in words if len(word) > 3]
    print(f"\n4. Анализ текста: всего слов {len(words)}, длинных {len(long_words)}")


def main():
    """Основная функция программы."""
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА 3: ГЕНЕРАТОРЫ СПИСКОВ")
    print("=" * 60)

    task1_basic_generators()
    task2_conditional_generators()
    task3_if_else_generators()
    task4_matrix_generators()
    task5_nested_loops()
    task6_student_data()
    task7_real_world_examples()

    print("\n" + "=" * 60)
    print("РАБОТА ЗАВЕРШЕНА!")
    print("=" * 60)


if __name__ == "__main__":
    main()