"""A splay tree - a self-adjusting binary search tree that moves
whichever node was just accessed up to the root via a sequence of
rotations ("splaying") - built from scratch. Splaying makes
repeated access to the same or nearby keys cheap over time
(amortized O(log n) per operation), at the cost of any single
access potentially being O(n) in the worst case."""

from __future__ import annotations

__all__ = ["SplayTree"]


class _Node:
    __slots__ = ("key", "value", "left", "right", "parent")

    def __init__(self, key: int, value: int, parent: "_Node | None" = None) -> None:
        self.key = key
        self.value = value
        self.left: "_Node | None" = None
        self.right: "_Node | None" = None
        self.parent = parent


class SplayTree:
    """A self-adjusting binary search tree mapping integer keys
    to values.

    Every successful `search` and every `insert` splays the
    accessed (or newly inserted) node all the way to the root,
    using the standard three rotation cases:

    - **zig**: the node's parent is the root - a single rotation.
    - **zig-zig**: the node and its parent are both left children
      (or both right children) of their respective parents -
      rotate the parent first, then the node, in that order.
    - **zig-zag**: the node is a left child and its parent a right
      child (or vice versa) - rotate the node twice in a row, once
      about each ancestor.

    Doing zig-zig as "rotate parent, then rotate node" rather than
    two single rotations of the node itself is what keeps splaying
    amortized O(log n); rotating the node twice in a row for a
    zig-zig case would not give the same guarantee.
    """

    def __init__(self) -> None:
        self._root: _Node | None = None

    def is_empty(self) -> bool:
        return self._root is None

    def _rotate_left(self, node: _Node) -> None:
        pivot = node.right
        node.right = pivot.left
        if pivot.left is not None:
            pivot.left.parent = node
        pivot.parent = node.parent
        if node.parent is None:
            self._root = pivot
        elif node is node.parent.left:
            node.parent.left = pivot
        else:
            node.parent.right = pivot
        pivot.left = node
        node.parent = pivot

    def _rotate_right(self, node: _Node) -> None:
        pivot = node.left
        node.left = pivot.right
        if pivot.right is not None:
            pivot.right.parent = node
        pivot.parent = node.parent
        if node.parent is None:
            self._root = pivot
        elif node is node.parent.left:
            node.parent.left = pivot
        else:
            node.parent.right = pivot
        pivot.right = node
        node.parent = pivot

    def _splay(self, node: _Node) -> None:
        while node.parent is not None:
            parent = node.parent
            grandparent = parent.parent

            if grandparent is None:
                if node is parent.left:
                    self._rotate_right(parent)
                else:
                    self._rotate_left(parent)
                continue

            node_is_left = node is parent.left
            parent_is_left = parent is grandparent.left

            if node_is_left and parent_is_left:
                self._rotate_right(grandparent)
                self._rotate_right(parent)
            elif not node_is_left and not parent_is_left:
                self._rotate_left(grandparent)
                self._rotate_left(parent)
            elif node_is_left and not parent_is_left:
                self._rotate_right(parent)
                self._rotate_left(grandparent)
            else:
                self._rotate_left(parent)
                self._rotate_right(grandparent)

    def search(self, key: int) -> int | None:
        """Returns the value for `key`, splaying the found node
        (or the last node visited while searching, if `key` is
        absent) to the root. Returns `None` if `key` is not
        present."""
        node = self._root
        last_visited = None
        while node is not None:
            last_visited = node
            if key == node.key:
                self._splay(node)
                return node.value
            node = node.left if key < node.key else node.right

        if last_visited is not None:
            self._splay(last_visited)
        return None

    def insert(self, key: int, value: int) -> None:
        """Inserts `key` with `value` (updating it if already
        present), then splays the inserted or updated node to the
        root."""
        if self._root is None:
            self._root = _Node(key, value)
            return

        node = self._root
        while True:
            if key == node.key:
                node.value = value
                self._splay(node)
                return
            if key < node.key:
                if node.left is None:
                    node.left = _Node(key, value, parent=node)
                    self._splay(node.left)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = _Node(key, value, parent=node)
                    self._splay(node.right)
                    return
                node = node.right

    def to_sorted_list(self) -> list[tuple[int, int]]:
        """Returns every `(key, value)` pair in ascending key
        order via an in-order traversal."""
        results: list[tuple[int, int]] = []

        def _in_order(node: _Node | None) -> None:
            if node is None:
                return
            _in_order(node.left)
            results.append((node.key, node.value))
            _in_order(node.right)

        _in_order(self._root)
        return results
