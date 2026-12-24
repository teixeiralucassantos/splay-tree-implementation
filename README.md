# splay-tree-implementation

A splay tree - a self-adjusting binary search tree that moves
whichever node was just accessed up to the root via a sequence of
rotations ("splaying") - built entirely from scratch.

## Decisions worth knowing

- **Splaying handles three distinct rotation cases**: *zig* (the
  node's parent is already the root - one rotation), *zig-zig*
  (the node and its parent are both left children, or both right
  children - rotate the parent first, then the node), and
  *zig-zag* (the node is a left child and its parent a right
  child, or vice versa - rotate the node twice, once about each
  ancestor).
- **Zig-zig rotates the parent before the node**, rather than
  rotating the node itself twice in a row - this distinction
  matters: rotating the node twice would still move it to the
  root, but it would not give splay trees their amortized O(log n)
  per-operation guarantee. The parent-then-node order is what
  makes the whole structure self-balancing over a sequence of
  operations rather than just locally correct for one access.
- **Both `search` and `insert` always splay** - a successful
  search splays the found node, a failed search splays the last
  node visited (keeping recently probed regions of the tree near
  the root even on a miss), and an insert splays the newly
  inserted or updated node.
- **No deletion is implemented** - a correct splay-tree deletion
  typically splays the target to the root, removes it, and then
  joins its two subtrees (often by splaying the predecessor to the
  root of the left subtree and attaching the right subtree),
  which adds meaningfully more complexity than this project's
  chosen scope.

## Usage

```python
from splay_tree_implementation import SplayTree

cache = SplayTree()
for page_id in [101, 205, 310, 150]:
    cache.insert(page_id, f"page-{page_id}")

cache.search(205)           # "page-205" - and 205 is now the root
cache.to_sorted_list()       # every (key, value) pair in ascending key order
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a page-cache scenario
demonstrating that a repeatedly accessed key ends up at the root,
root-after-insert and root-after-search assertions, and 50 random
trials (150 mixed insert/search operations each) matched against
an independent Python `dict` (for search) and `sorted()` (for
in-order traversal).

- `test_many_random_operations_match_dict_and_sorted_behavior` is
  the strongest available correctness check - confirming search
  results and in-order traversal always agree with the simpler
  Python built-ins, across many random operation sequences that
  exercise all three rotation cases (zig, zig-zig, zig-zag) at
  varying tree depths.

## Known limitations

- No deletion support, as noted above.
- No worst-case single-access guarantee - a splay tree's O(log n)
  bound is amortized over a sequence of operations, so any single
  access can be O(n) in the worst case (for example, immediately
  after an adversarial sequence of insertions that leaves the tree
  as an unbalanced chain).
