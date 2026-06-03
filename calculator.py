
def add(a, b):
	return a + b


def subtract(a, b):
	return a - b


def multiply(a, b):
	return a * b


def divide(a, b):
	if b == 0:
		raise ValueError("Cannot divide by zero.")
	return a / b


if __name__ == "__main__":
	# simple CLI for quick manual testing
	import sys
	if len(sys.argv) != 4:
		print("Usage: calculator.py <add|sub|mul|div> num1 num2")
		sys.exit(1)
	op, x, y = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
	ops = {
		'add': add,
		'sub': subtract,
		'mul': multiply,
		'div': divide,
	}
	if op not in ops:
		print("Unknown operation")
		sys.exit(1)
	print(ops[op](x, y))
