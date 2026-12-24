import random

from splay_tree_implementation import SplayTree


class TestSplayTree:
    def test_insert_and_search(self):
        tree = SplayTree()
        items = [(10, 100), (20, 200), (5, 50), (15, 150), (25, 250), (1, 10), (30, 300)]
        for key, value in items:
            tree.insert(key, value)
        for key, value in items:
            assert tree.search(key) == value

    def test_searching_a_missing_key_returns_none(self):
        tree = SplayTree()
        tree.insert(1, 10)
        assert tree.search(999) is None

    def test_updating_an_existing_key_overwrites_its_value(self):
        tree = SplayTree()
        tree.insert(10, 100)
        tree.insert(10, 999)
        assert tree.search(10) == 999

    def test_to_sorted_list_matches_pythons_own_sorted(self):
        tree = SplayTree()
        items = [(10, 100), (20, 200), (5, 50), (15, 150), (25, 250)]
        for key, value in items:
            tree.insert(key, value)
        assert tree.to_sorted_list() == sorted(items)

    def test_a_searched_key_becomes_the_root(self):
        tree = SplayTree()
        for key in [50, 30, 70, 20, 40, 60, 80]:
            tree.insert(key, key * 10)
        tree.search(20)
        assert tree._root.key == 20

    def test_an_inserted_key_becomes_the_root(self):
        tree = SplayTree()
        tree.insert(1, 10)
        tree.insert(2, 20)
        tree.insert(3, 30)
        assert tree._root.key == 3

    def test_empty_tree_search_returns_none(self):
        assert SplayTree().search(1) is None


class TestRandomStressAgainstDictAndSorted:
    def test_many_random_operations_match_dict_and_sorted_behavior(self):
        """The core correctness property: search and in-order
        traversal must match an independent Python dict and
        sorted(), across many random sequences of inserts and
        searches - including the zig, zig-zig, and zig-zag
        rotation cases triggered by splaying nodes at varying
        depths up to the root."""
        rng = random.Random(1)
        for _ in range(50):
            tree = SplayTree()
            reference = {}
            for _ in range(150):
                key = rng.randint(0, 50)
                value = rng.randint(0, 1000)
                if rng.random() < 0.7:
                    tree.insert(key, value)
                    reference[key] = value
                else:
                    assert tree.search(key) == reference.get(key)

            assert tree.to_sorted_list() == sorted(reference.items())
