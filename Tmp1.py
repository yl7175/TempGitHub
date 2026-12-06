def fibonacci(count: int) -> list[int]:
	sequence = []
	first, second = 0, 1

	for _ in range(count):
		sequence.append(first)
		first, second = second, first + second

	return sequence


print(fibonacci(10))
