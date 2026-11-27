from typing import TypeVar

T = TypeVar("T")


class Stack[T]:
	def __init__(self) -> None:
		self._items: list[T] = []

	def is_empty(self) -> bool:
		return not self._items

	def push(self, item: T) -> None:
		self._items.append(item)

	def pop(self) -> T:
		if not self._items:
			raise IndexError("pop from empty stack")
		return self._items.pop()

	def peek(self) -> T:
		if not self._items:
			raise IndexError("peek from empty stack")
		return self._items[-1]

	def size(self) -> int:
		return len(self._items)
