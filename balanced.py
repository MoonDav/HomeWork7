from Stack import Stack

PAIRS: dict[str, str] = {")": "(", "]": "[", "}": "{"}
OPENING: frozenset[str] = frozenset(PAIRS.values())


def is_balanced(text: str) -> bool:
	"""Проверить сбалансированность скобок в строке."""
	stack: Stack[str] = Stack()

	for ch in text:
		if ch in OPENING:
			stack.push(ch)
		elif ch in PAIRS:
			# Закрывающая скобка без пары сверху — сразу провал.
			if stack.is_empty() or stack.peek() != PAIRS[ch]:
				return False
			stack.pop()
		# прочие символы игнорируем

	return stack.is_empty()


def main() -> None:
	text = input("Введите строку со скобками: ").strip()
	print("Сбалансированно" if is_balanced(text) else "Несбалансированно")


if __name__ == "__main__":
	main()
