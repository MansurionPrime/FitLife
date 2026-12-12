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


def calculate_health_metrics():
    """Собирает данные пользователя и вычисляет ИМТ и норму воды."""
    print("Здравствуйте! Рады вас видеть")
    user_name = input("Назовите своё имя: ")

    while True:
        try:
            user_age = int(
                input("Сколько вам лет? (целое число): "),
            )
            break
        except ValueError:
            print("Введите возраст целым числом, например 25.")

    user_age_end = "г." if user_age in YEARS_WITH_G else "л."

    while True:
        try:
            raw_weight = input(
                "Какой у вас вес в кг? (через точку или запятую): ",
            )
            user_weight = float(raw_weight.replace(",", ".").strip())
            break
        except ValueError:
            print("Введите вес числом, например 70.5 или 70,5.")

    while True:
        try:
            raw_height = input(
                "Какой у вас рост в метрах? (например, 1.75 или 1,75): ",
            )
            user_height = float(raw_height.replace(",", ".").strip())
            break
        except ValueError:
            print("Введите рост числом, например 1.75 или 1,75.")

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
    metrics = calculate_health_metrics()
    user_name, user_age, user_age_end, bmi, water_l = metrics

    print(
        f"Отчёт для пользователя: {user_name} ({user_age} {user_age_end})\n"
        f"Твой Индекс Массы Тела: {bmi}\n"
        f"Рекомендуемая норма воды: {water_l} л. в день\n\n"
        f"Расчёт окончен. Будьте здоровы!",
    )
