"""Генераторы наборов данных для сортировок."""

from random import Random

from algolab.constants import DUPLICATE_VALUES, ELEMENTS_PER_SWAP


def random_list(size: int, seed: int | None = None) -> list[int]:
    """Вернуть случайные целые числа от -size до size."""
    random = Random(seed)
    return [random.randint(-size, size) for _ in range(size)]


def sorted_list(size: int) -> list[int]:
    """Вернуть числа от нуля по возрастанию."""
    return list(range(size))


def reversed_list(size: int) -> list[int]:
    """Вернуть те же числа по убыванию."""
    return list(range(size - 1, -1, -1))


def nearly_sorted_list(size: int, seed: int | None = None) -> list[int]:
    """Поменять местами несколько соседних пар в отсортированном списке."""
    numbers = sorted_list(size)
    if size < 2:
        return numbers

    random = Random(seed)
    pair_starts = range(0, size - 1, 2)
    swap_count = max(1, size // ELEMENTS_PER_SWAP)
    for index in random.sample(pair_starts, swap_count):
        numbers[index], numbers[index + 1] = numbers[index + 1], numbers[index]

    return numbers


def list_with_duplicates(size: int, seed: int | None = None) -> list[int]:
    """Вернуть список, в котором значения выбираются из пяти чисел."""
    random = Random(seed)
    return [random.choice(DUPLICATE_VALUES) for _ in range(size)]
