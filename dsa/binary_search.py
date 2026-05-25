"""
Binary search works only on a sorted list.
Repeatedly divides the search interval in half to find a target value.
Run with: python -m dsa.binary_search
"""


def binary_search(sorted_numbers: list[int], target: int) -> int:
    """Return the index of target in sorted_numbers, or -1 if not found."""
    left = 0
    right = len(sorted_numbers) - 1

    while left <= right:
        # Avoid overflow-style issues; same idea as mid = (left + right) // 2
        mid = left + (right - left) // 2

        if sorted_numbers[mid] == target:
            return mid
        if sorted_numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def main() -> None:
    sorted_numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 23

    index = binary_search(sorted_numbers, target)
    if index >= 0:
        print(f"Found {target} at index {index}")
    else:
        print(f"{target} not found in the array.")


if __name__ == "__main__":
    main()
