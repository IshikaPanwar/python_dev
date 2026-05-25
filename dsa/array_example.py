"""
Demonstrates basic array (list) operations in Python:
creation, traversal by index, and finding the maximum value.
Run with: python -m dsa.array_example
"""


def main() -> None:
    numbers = [10, 25, 7, 42, 18]

    print("Array elements:")
    for index, value in enumerate(numbers):
        print(f"  index {index} = {value}")

    # Start with the first element, then compare each remaining value
    maximum = numbers[0]
    for value in numbers:
        if value > maximum:
            maximum = value

    print(f"Maximum value in array: {maximum}")


if __name__ == "__main__":
    main()
