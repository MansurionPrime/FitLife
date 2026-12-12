WATER_ML_PER_KG = 30
ML_PER_LITER = 1000

# Для правильного окончания после возраста (год/лет)
YEARS_WITH_G = (
    1, 2, 3, 4,
    21, 22, 23, 24,
    31, 32, 33, 34,
    41, 42, 43, 44,
    51, 52, 53, 54,
    61, 62, 63, 64,
    71, 72, 73, 74,
    81, 82, 83, 84,
    91, 92, 93, 94,
)


def get_int_input(prompt, error_message):
    """Запрашивает целое число до корректного ввода."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print(error_message)


def get_float_input(prompt, error_message):
    """Запрашивает число с плавающей точкой, заменяя запятую на точку."""
    while True:
        try:
            raw_value = input(prompt)
            return float(raw_value.replace(",", ".").strip())
        except ValueError:
            print(error_message)


def calculate_health_metrics():
    """Собирает данные пользователя и вычисляет ИМТ и норму воды."""
    print("Здравствуйте! Рады вас видеть")
    user_name = input("Назовите своё имя: ")

    user_age = get_int_input(
        "Сколько вам лет? (введите целое число полных лет): ",
        "Ошибка: введите возраст целым числом, например 25.",
    )
    user_age_end = "г." if user_age in YEARS_WITH_G else "л."

    user_weight = get_float_input(
        "Какой у вас вес в кг? (можно через точку или запятую): ",
        "Ошибка: введите вес числом, например 70.5 или 70,5.",
    )
    user_height = get_float_input(
        "Какой у вас рост в метрах? (например, 1.75 или 1,75): ",
        "Ошибка: введите рост в метрах числом, например 1.75 или 1,75.",
    )

    bmi = round(user_weight / user_height ** 2, 1)
    water_ml = user_weight * WATER_ML_PER_KG
    water_l = water_ml / ML_PER_LITER

    return (
        user_name,
        user_age,
        user_age_end,
        bmi,
        water_l,
    )


if __name__ == "__main__":
    (
        user_name,
        user_age,
        user_age_end,
        bmi,
        water_l,
    ) = calculate_health_metrics()

    print(
        f"Отчёт для пользователя: {user_name} ({user_age} {user_age_end})\n"
        f"Твой Индекс Массы Тела: {bmi}\n"
        f"Рекомендуемая норма воды: {water_l} л. в день\n\n"
        f"Расчёт окончен. Будьте здоровы!"
    )