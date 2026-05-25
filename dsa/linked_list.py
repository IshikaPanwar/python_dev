"""
A simple singly linked list built from scratch.
Shows how nodes connect and how to traverse a linked list.
Run with: python -m dsa.linked_list
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Node:
    data: int
    next: Node | None = None


class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None

    def add_last(self, value: int) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def print_list(self) -> None:
        parts: list[str] = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next
        print(" -> ".join(parts))


def main() -> None:
    linked_list = SinglyLinkedList()
    linked_list.add_last(10)
    linked_list.add_last(20)
    linked_list.add_last(30)

    print("Linked list (head to tail):")
    linked_list.print_list()


if __name__ == "__main__":
    main()
