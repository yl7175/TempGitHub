def fibonacci(count: int) -> list[int]:
	sequence = []
	first, second = 0, 1

	for _ in range(count):
		sequence.append(first)
		first, second = second, first + second

	return sequence

# Print the first 10 Fibonacci numbers
print(fibonacci(10))
