print("Здравствуйте! Рады вас видеть")
user_name = input("Назовите своё имя: ")
user_age = int(input("Сколько вам лет? "))

# Для правильного окончания после возраста (год/лет)
years_with_g = (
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
if user_age in years_with_g:
    user_age_end = "г."
else:
    user_age_end = "л."

user_height = float(input("Какой у вас рост в сантиметрах? "))
user_weight = float(input("Какой у вас вес в килограммах? "))

bmi = round(user_weight / (user_height / 100) ** 2, 1)
water_ml = user_weight * 30
water_l = water_ml / 1000

print(f"Отчёт для пользователя: {user_name} ({user_age} {user_age_end})")
print(f"Твой Индекс Массы Тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print("\nРасчёт окончен. Будьте здоровы!")
