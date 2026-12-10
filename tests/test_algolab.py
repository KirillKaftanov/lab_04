"""Тесты алгоритмов, стека и генераторов наборов данных."""

from algolab.datasets import list_with_duplicates, nearly_sorted_list, random_list
from algolab.sorting import bubble_sort, merge_sort
from algolab.stack import Stack


def _check_sorting(numbers: list[int], expected: list[int]) -> None:
    """Проверить результат обеих сортировок и сохранность входа."""
    original = numbers.copy()
    for sort in (bubble_sort, merge_sort):
        result = sort(numbers)
        assert result == expected, sort.__name__
        assert numbers == original
        assert result is not numbers


def test_sorting_empty() -> None:
    """Проверить пустой список."""
    _check_sorting([], [])


def test_sorting_single_element() -> None:
    """Проверить список с одним элементом."""
    _check_sorting([5], [5])


def test_sorting_already_sorted() -> None:
    """Проверить уже отсортированный список."""
    _check_sorting([1, 2, 3], [1, 2, 3])


def test_sorting_reverse_order() -> None:
    """Проверить список, отсортированный по убыванию."""
    _check_sorting([4, 3, 2, 1], [1, 2, 3, 4])


def test_sorting_duplicates() -> None:
    """Проверить список с повторяющимися значениями."""
    _check_sorting([3, 1, 3, 1, 2], [1, 1, 2, 3, 3])


def test_sorting_negative_numbers() -> None:
    """Проверить отрицательные числа."""
    _check_sorting([2, -1, 0, -5], [-5, -1, 0, 2])


def test_stack_order() -> None:
    """Проверить порядок извлечения, просмотр вершины, len и bool."""
    stack = Stack()
    assert len(stack) == 0
    assert not bool(stack)

    stack.push(10)
    stack.push(20)
    assert bool(stack)
    assert stack.peek() == 20
    assert len(stack) == 2
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0
    assert not bool(stack)


def test_empty_stack() -> None:
    """Проверить ошибку при извлечении и просмотре пустого стека."""
    stack = Stack()
    for operation in (stack.pop, stack.peek):
        try:
            operation()
        except IndexError:
            continue
        raise AssertionError(f"{operation.__name__} должна вызвать IndexError")


def test_generators_seed() -> None:
    """Проверить, что одинаковый seed даёт одинаковые списки."""
    for generate in (random_list, nearly_sorted_list, list_with_duplicates):
        assert generate(100, seed=42) == generate(100, seed=42)
