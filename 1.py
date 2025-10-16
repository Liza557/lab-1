def calc_iin_checksum(iin_11: str) -> int:
    """
    Вычисление контрольного разряда ИИН (по алгоритму Модуль 11).
    iin_11 — строка из первых 11 цифр ИИН.
    Возвращает контрольный разряд (0–9).
    """
    if len(iin_11) != 11 or not iin_11.isdigit():
        raise ValueError("ИИН должен содержать 11 цифр")

    digits = list(map(int, iin_11))

    # --- Проход 1 ---
    weights1 = list(range(1, 12))  # 1..11
    s1 = sum(d * w for d, w in zip(digits, weights1))
    k1 = s1 % 11
    if k1 < 10:
        return k1

    # --- Проход 2 ---
    weights2 = list(range(3, 12)) + [1, 2]
    s2 = sum(d * w for d, w in zip(digits, weights2))
    k2 = s2 % 11
    if k2 < 10:
        return k2

    # Если и второй проход >= 10 — по стандарту возвращаем 0
    return 0


# Пример использования
iin = "85080831073"
checksum = calc_iin_checksum(iin)
print(f"Контрольный разряд для {iin} = {checksum}")

