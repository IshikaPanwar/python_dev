"""
Stack follows Last-In-First-Out (LIFO) order.
This example uses push, pop, and peek with a Python list as the stack.
Run with: python -m dsa.stack_example
"""


def main() -> None:
    stack: list[int] = []

    stack.append(100)
    stack.append(200)
    stack.append(300)

    # Peek: read the top without removing it
    print(f"Top of stack (peek): {stack[-1]}")
    print(f"Popped: {stack.pop()}")
    print(f"Popped: {stack.pop()}")
    print(f"Remaining top: {stack[-1]}")


if __name__ == "__main__":
    main()
