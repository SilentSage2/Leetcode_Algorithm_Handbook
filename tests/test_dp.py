import unittest

from algorithms.dp import (
    can_partition,
    climb_bottom_up,
    climb_top_down,
    coin_change,
    length_of_lis,
    longest_common_subsequence,
    max_subarray,
    rob,
    unique_paths,
)


class DynamicProgrammingTests(unittest.TestCase):
    def test_top_down_and_bottom_up_match(self):
        for n in range(20):
            self.assertEqual(climb_top_down(n), climb_bottom_up(n))
        with self.assertRaises(ValueError):
            climb_top_down(-1)

    def test_house_robber(self):
        self.assertEqual(rob([1, 2, 3, 1]), 4)
        self.assertEqual(rob([2, 7, 9, 3, 1]), 12)
        self.assertEqual(rob([]), 0)

    def test_max_subarray(self):
        self.assertEqual(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
        self.assertEqual(max_subarray([-3, -1, -2]), -1)
        with self.assertRaises(ValueError):
            max_subarray([])

    def test_unique_paths(self):
        self.assertEqual(unique_paths(3, 7), 28)
        self.assertEqual(unique_paths(1, 1), 1)
        self.assertEqual(unique_paths(0, 3), 0)

    def test_coin_change(self):
        self.assertEqual(coin_change([1, 2, 5], 11), 3)
        self.assertEqual(coin_change([2], 3), -1)
        self.assertEqual(coin_change([], 0), 0)
        with self.assertRaises(ValueError):
            coin_change([0, 1], 3)

    def test_partition_equal_subset(self):
        self.assertTrue(can_partition([1, 5, 11, 5]))
        self.assertFalse(can_partition([1, 2, 3, 5]))
        self.assertTrue(can_partition([]))
        with self.assertRaises(ValueError):
            can_partition([1, -1])

    def test_lis(self):
        self.assertEqual(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(length_of_lis([7, 7, 7]), 1)
        self.assertEqual(length_of_lis([]), 0)

    def test_lcs(self):
        self.assertEqual(longest_common_subsequence("abcde", "ace"), 3)
        self.assertEqual(longest_common_subsequence("abc", "def"), 0)
        self.assertEqual(longest_common_subsequence("", "abc"), 0)


if __name__ == "__main__":
    unittest.main()
