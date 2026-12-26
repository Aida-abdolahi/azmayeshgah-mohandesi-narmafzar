import random

ELEMENT_COUNT = 100
WINDOW_SIZE = 3

numbers = [random.randint(1, 100) for _ in range(ELEMENT_COUNT)]
averages = [
    sum(numbers[index:index + WINDOW_SIZE]) / WINDOW_SIZE
    for index in range(ELEMENT_COUNT - WINDOW_SIZE + 1)
]

print("Original array (100 integers):")
for index, number in enumerate(numbers):
    print(f"{number:4d}", end="\n" if (index + 1) % 10 == 0 else " ")

print("\nSliding averages (98 groups of three):")
for index, average in enumerate(averages):
    print(f"numbers[{index}..{index + 2}] = {average:.2f}")
