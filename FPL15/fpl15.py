def multiples_of_three():
    value = 3
    while True:
        yield value
        value += 3


def process_numbers(numbers, k):
    squares = [x * x for x in numbers]
    even_numbers = [x for x in numbers if x % 2 == 0]
    sorted_by_absolute = sorted(numbers, key=lambda x: abs(x))
    generator = multiples_of_three()
    multiples = [next(generator) for _ in range(k)]
    print(f"Squares: {squares}")
    print(f"Even Numbers: {even_numbers}")
    print(f"Sorted by Absolute: {sorted_by_absolute}")
    print(f"Generated Multiples of 3: {multiples}")
