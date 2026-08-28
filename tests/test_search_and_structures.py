import unittest

from algorithms.search import permutations, subsets
from algorithms.structures import (
    TreeNode,
    Trie,
    diameter_of_binary_tree,
    is_valid_bst,
    level_order,
    max_depth,
)


class SearchTests(unittest.TestCase):
    def test_subsets(self):
        result = subsets([1, 2, 3])
        self.assertEqual(len(result), 8)
        self.assertIn([], result)
        self.assertIn([1, 2, 3], result)

    def test_permutations(self):
        result = permutations([1, 2, 3])
        self.assertEqual(len(result), 6)
        self.assertIn([3, 2, 1], result)
        self.assertEqual(permutations([]), [[]])


class TreeAndTrieTests(unittest.TestCase):
    def setUp(self):
        self.root = TreeNode(
            4,
            TreeNode(2, TreeNode(1), TreeNode(3)),
            TreeNode(6, TreeNode(5), TreeNode(7)),
        )

    def test_tree_depth_diameter_and_levels(self):
        self.assertEqual(max_depth(self.root), 3)
        self.assertEqual(diameter_of_binary_tree(self.root), 4)
        self.assertEqual(level_order(self.root), [[4], [2, 6], [1, 3, 5, 7]])
        self.assertEqual(max_depth(None), 0)

    def test_validate_bst_uses_ancestor_bounds(self):
        self.assertTrue(is_valid_bst(self.root))
        invalid = TreeNode(5, TreeNode(1), TreeNode(6, TreeNode(3), TreeNode(7)))
        self.assertFalse(is_valid_bst(invalid))

    def test_trie_distinguishes_prefix_and_word(self):
        trie = Trie()
        trie.insert("apple")
        self.assertTrue(trie.search("apple"))
        self.assertFalse(trie.search("app"))
        self.assertTrue(trie.starts_with("app"))
        trie.insert("app")
        self.assertTrue(trie.search("app"))
        self.assertFalse(trie.starts_with("banana"))


if __name__ == "__main__":
    unittest.main()
