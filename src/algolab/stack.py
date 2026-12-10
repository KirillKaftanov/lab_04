"""Стек на основе списка."""


class Stack:
    """Стек, в котором последним добавленный элемент извлекается первым."""

    def __init__(self) -> None:
        """Создать пустой стек."""
        self._items: list[object] = []

    def push(self, item: object) -> None:
        """Добавить элемент на вершину стека."""
        self._items.append(item)

    def pop(self) -> object:
        """Извлечь верхний элемент. Для пустого стека возникает IndexError."""
        return self._items.pop()

    def peek(self) -> object:
        """Посмотреть верхний элемент. Для пустого стека возникает IndexError."""
        return self._items[-1]

    def __len__(self) -> int:
        """Вернуть количество элементов стека."""
        return len(self._items)
