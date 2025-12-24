"""Singly linked list with reverse, sort, and merge operations."""

from __future__ import annotations
from typing import Iterable, Optional, Callable, Any


class Node:
    def __init__(self, value: Any, next: Optional["Node"] = None) -> None:
        self.value = value
        self.next = next

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"Node({self.value!r})"


class SinglyLinkedList:
    def __init__(self, head: Optional[Node] = None) -> None:
        self.head = head

    @classmethod
    def from_iterable(cls, values: Iterable[Any]) -> "SinglyLinkedList":
        lst = cls()
        for value in values:
            lst.append(value)
        return lst

    def append(self, value: Any) -> None:
        """Append a value at the end of the list."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self) -> list[Any]:
        values = []
        current = self.head
        while current:
            values.append(current.value)
            current = current.next
        return values

    def reverse(self) -> None:
        """Reverse the list by rewiring links."""
        prev = None
        current = self.head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head = prev

    def sort(self, key: Optional[Callable[[Any], Any]] = None) -> None:
        """Sort the list using merge sort."""
        if key is None:
            key = lambda x: x
        self.head = self._merge_sort(self.head, key)

    @classmethod
    def merge_sorted_lists(
        cls,
        left: "SinglyLinkedList",
        right: "SinglyLinkedList",
        key: Optional[Callable[[Any], Any]] = None,
    ) -> "SinglyLinkedList":
        """Merge two sorted lists into a new sorted list reusing nodes."""
        if key is None:
            key = lambda x: x
        new_head = cls._merge_nodes(left.head, right.head, key)
        return cls(new_head)

    @staticmethod
    def _merge_sort(head: Optional[Node], key: Callable[[Any], Any]) -> Optional[Node]:
        if head is None or head.next is None:
            return head

        middle = SinglyLinkedList._split_middle(head)
        right_head = middle.next
        middle.next = None

        left_sorted = SinglyLinkedList._merge_sort(head, key)
        right_sorted = SinglyLinkedList._merge_sort(right_head, key)
        return SinglyLinkedList._merge_nodes(left_sorted, right_sorted, key)

    @staticmethod
    def _split_middle(head: Node) -> Node:
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next  # type: ignore[assignment]
            fast = fast.next.next
        return slow

    @staticmethod
    def _merge_nodes(
        left: Optional[Node],
        right: Optional[Node],
        key: Callable[[Any], Any],
    ) -> Optional[Node]:
        dummy = Node(None)
        tail = dummy

        while left and right:
            if key(left.value) <= key(right.value):
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next

        tail.next = left if left else right
        return dummy.next

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next


if __name__ == "__main__":
    # Small demonstration
    lst = SinglyLinkedList.from_iterable([4, 2, 5, 1, 3])
    print("Initial:", lst.to_list())
    lst.reverse()
    print("After reverse:", lst.to_list())
    lst.sort()
    print("After sort:", lst.to_list())

    other = SinglyLinkedList.from_iterable([0, 2, 6])
    merged = SinglyLinkedList.merge_sorted_lists(lst, other)
    print("Merged sorted lists:", merged.to_list())
