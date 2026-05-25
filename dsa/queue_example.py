"""
Queue follows First-In-First-Out (FIFO) order.
Elements are added at the rear and removed from the front.
Run with: python -m dsa.queue_example
"""

from collections import deque


def main() -> None:
    queue: deque[str] = deque()

    queue.append("First")
    queue.append("Second")
    queue.append("Third")

    # Peek at the front without removing
    print(f"Front of queue (peek): {queue[0]}")
    print(f"Dequeued: {queue.popleft()}")
    print(f"Dequeued: {queue.popleft()}")
    print(f"Next in line: {queue[0]}")


if __name__ == "__main__":
    main()
