"""
Bubble Sort repeatedly swaps adjacent elements if they are out of order.
Good for learning sorting basics; not efficient for large datasets.
Run with: python -m dsa.bubble_sort
"""


def bubble_sort(numbers: list[int]) -> None:
    """Sort numbers in place using the bubble sort algorithm."""
    length = len(numbers)
    for pass_index in range(length - 1):
        swapped = False
        for index in range(length - pass_index - 1):
            if numbers[index] > numbers[index + 1]:
                numbers[index], numbers[index + 1] = numbers[index + 1], numbers[index]
                swapped = True
        # If nothing swapped, the list is already sorted — stop early
        if not swapped:
            break


def print_array(numbers: list[int]) -> None:
    print("[ " + ", ".join(str(value) for value in numbers) + " ]")


def main() -> None:
    numbers = [64, 34, 25, 12, 22, 11, 90]

    print("Before sorting:")
    print_array(numbers)

    bubble_sort(numbers)

    print("After bubble sort:")
    print_array(numbers)


if __name__ == "__main__":
    main()
