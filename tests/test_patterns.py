import unittest

from algorithms.patterns import (
    daily_temperatures,
    kth_largest,
    longest_unique_substring,
    lower_bound,
    max_sliding_window,
    merge_intervals,
    subarray_sum,
    two_sum,
)


class PatternTests(unittest.TestCase):
    def test_two_sum_uses_distinct_indices(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(two_sum([3, 3], 6), [0, 1])
        self.assertEqual(two_sum([1], 2), [])

    def test_longest_unique_substring(self):
        self.assertEqual(longest_unique_substring("abcabcbb"), 3)
        self.assertEqual(longest_unique_substring("bbbbb"), 1)
        self.assertEqual(longest_unique_substring(""), 0)

    def test_lower_bound_boundaries(self):
        nums = [1, 2, 2, 4]
        self.assertEqual(lower_bound(nums, 0), 0)
        self.assertEqual(lower_bound(nums, 2), 1)
        self.assertEqual(lower_bound(nums, 3), 3)
        self.assertEqual(lower_bound(nums, 5), 4)

    def test_subarray_sum_handles_negatives(self):
        self.assertEqual(subarray_sum([1, 1, 1], 2), 2)
        self.assertEqual(subarray_sum([1, -1, 0], 0), 3)

    def test_merge_intervals_does_not_mutate_input(self):
        intervals = [[1, 3], [2, 6], [8, 10], [10, 12]]
        self.assertEqual(merge_intervals(intervals), [[1, 6], [8, 12]])
        self.assertEqual(intervals[0], [1, 3])

    def test_max_sliding_window(self):
        self.assertEqual(
            max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3),
            [3, 3, 5, 5, 6, 7],
        )
        self.assertEqual(max_sliding_window([], 1), [])
        with self.assertRaises(ValueError):
            max_sliding_window([1, 2], 0)

    def test_daily_temperatures(self):
        self.assertEqual(
            daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]),
            [1, 1, 4, 2, 1, 1, 0, 0],
        )

    def test_kth_largest(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        with self.assertRaises(ValueError):
            kth_largest([], 1)


if __name__ == "__main__":
    unittest.main()
