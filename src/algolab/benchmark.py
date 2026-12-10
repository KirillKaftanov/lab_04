"""Сравнение времени работы сортировок."""

from collections.abc import Callable
from time import perf_counter

from algolab.constants import BENCHMARK_REPEATS, BENCHMARK_SEED, BENCHMARK_SIZES
from algolab.datasets import (
    list_with_duplicates,
    nearly_sorted_list,
    random_list,
    reversed_list,
    sorted_list,
)
from algolab.sorting import bubble_sort, merge_sort


def _average_time(
    sort: Callable[[list[int]], list[int]], numbers: list[int]
) -> float:
    """Вернуть среднее время сортировки в секундах."""
    total_time = 0.0
    for _ in range(BENCHMARK_REPEATS):
        test_numbers = numbers.copy()
        start = perf_counter()
        sort(test_numbers)
        total_time += perf_counter() - start

    return total_time / BENCHMARK_REPEATS


def run_benchmark() -> None:
    """Вывести Markdown-таблицу со средним временем двух сортировок."""
    print("| Набор | Размер | Пузырьковая, с | Слиянием, с |")
    print("|---|---:|---:|---:|")

    for size in BENCHMARK_SIZES:
        datasets = {
            "Случайный": random_list(size, BENCHMARK_SEED),
            "Отсортированный": sorted_list(size),
            "Обратный": reversed_list(size),
            "Почти отсортированный": nearly_sorted_list(size, BENCHMARK_SEED),
            "С дубликатами": list_with_duplicates(size, BENCHMARK_SEED),
        }
        for name, numbers in datasets.items():
            bubble_time = _average_time(bubble_sort, numbers)
            merge_time = _average_time(merge_sort, numbers)
            print(f"| {name} | {size} | {bubble_time:.6f} | {merge_time:.6f} |")
