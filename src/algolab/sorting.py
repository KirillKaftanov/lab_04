"""Пузырьковая сортировка и сортировка слиянием."""


def bubble_sort(numbers: list[int]) -> list[int]:
    """Вернуть новый список целых чисел по возрастанию.

    Если вход имеет другой тип или содержит элементы другого типа,
    возникает TypeError.
    """
    _validate_numbers(numbers)
    result = numbers.copy()

    for end in range(len(result) - 1, 0, -1):
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]

    return result


def merge_sort(numbers: list[int]) -> list[int]:
    """Вернуть новый список целых чисел по возрастанию.

    Если вход имеет другой тип или содержит элементы другого типа,
    возникает TypeError.
    """
    _validate_numbers(numbers)
    return _merge_sort(numbers)


def _validate_numbers(numbers: list[int]) -> None:
    """Проверить, что вход представляет собой список целых чисел."""
    if not isinstance(numbers, list):
        raise TypeError("Для сортировки нужен список.")

    for number in numbers:
        if type(number) is not int:
            raise TypeError("В списке должны быть целые числа.")


def _merge_sort(numbers: list[int]) -> list[int]:
    """Разделить список и объединить отсортированные половины."""
    if len(numbers) <= 1:
        return numbers.copy()

    middle = len(numbers) // 2
    left = _merge_sort(numbers[:middle])
    right = _merge_sort(numbers[middle:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    """Объединить два отсортированных списка в один."""
    result: list[int] = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result
