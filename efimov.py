temperature = 25  # пример значения температуры
is_rainy = False  # есть ли осадки
is_raining_heavily = False  # сильные ли осадки

print("Рекомендации по одежде:")

if temperature > 20 and temperature < 30:
    if is_rainy:
        print("Футболку, шорты и дождевик")
    else:
        print("Футболку и шорты")
elif temperature > 0:
    if is_rainy:
        if is_raining_heavily:
            print("Пальто, резиновые сапоги и зонт")
        else:
            print("Пальто и дождевик")
    else:
        print("Пальто")
else:
    print("Пуховик")