"""Рекурсивный и итеративный алгоритм Евклида."""


def gcd_iterative(a: int, b: int) -> int:
    """Вернуть НОД двух целых чисел с помощью цикла."""
    a, b = _prepare_numbers(a, b)

    while b != 0:
        a, b = b, a % b

    return a


def gcd_recursive(a: int, b: int) -> int:
    """Вернуть НОД двух целых чисел с помощью рекурсии."""
    a, b = _prepare_numbers(a, b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


def _prepare_numbers(a: int, b: int) -> tuple[int, int]:
    """Проверить входные числа и вернуть их модули."""
    if type(a) is not int or type(b) is not int:
        raise TypeError("НОД вычисляется для двух целых чисел.")

    if a == 0 and b == 0:
        raise ValueError("НОД для двух нулей не определён.")

    return abs(a), abs(b)
