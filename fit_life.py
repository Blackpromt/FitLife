# Константы для расчёта нормы воды.
WATER_PER_KG = 30
ML_PER_LITER = 1000

# Приветствие и сбор данных пользователя.
print(
    'Добро пожаловать в FitLife! Я помогу рассчитать '
    'индекс массы тела и дневную норму воды',
)

user_name = input('Как вас зовут? ').title()
user_age = int(input('Введите ваш возраст в полных годах: '))

# Заменяем запятую на точку, чтобы избежать ошибки при вводе.
user_weight = float(input('Введите ваш вес в кг: ').replace(',', '.'))
user_height = float(
    input('Введите рост в метрах (например, 1.75): ').replace(',', '.')
)


def calculate_bmi(weight, height):
    """Рассчитать индекс массы тела по весу и росту."""
    return round(weight / (height ** 2), 1)


def calculate_water(weight):
    """Рассчитать суточную норму воды в литрах по весу."""
    return weight * WATER_PER_KG / ML_PER_LITER


# Получение результатов расчётов.
result_bmi = calculate_bmi(user_weight, user_height)
result_water = calculate_water(user_weight)

# Вывод результатов пользователю.
print(f"{user_name}, ваши результаты готовы!")
print(f"Ваш возраст: {user_age} лет")
print(f"Индекс массы тела (ИМТ): {result_bmi:.1f}")
print(f"Рекомендуемая суточная норма воды: {result_water:.1f} л. в день")
print("Расчёт окончен. Будьте здоровы!")
