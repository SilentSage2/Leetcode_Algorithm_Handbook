"""可运行的算法参考实现。

每个函数保持接近 LeetCode 的接口，同时补充输入校验与清晰命名。
"""

from .dp import (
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
from .graphs import UnionFind, dijkstra, shortest_unweighted, topological_sort
from .patterns import (
    daily_temperatures,
    kth_largest,
    longest_unique_substring,
    lower_bound,
    max_sliding_window,
    merge_intervals,
    subarray_sum,
    two_sum,
)
from .search import permutations, subsets
from .structures import (
    TreeNode,
    Trie,
    diameter_of_binary_tree,
    is_valid_bst,
    level_order,
    max_depth,
)

__all__ = [
    "TreeNode",
    "Trie",
    "UnionFind",
    "can_partition",
    "climb_bottom_up",
    "climb_top_down",
    "coin_change",
    "daily_temperatures",
    "diameter_of_binary_tree",
    "dijkstra",
    "is_valid_bst",
    "kth_largest",
    "length_of_lis",
    "level_order",
    "longest_common_subsequence",
    "longest_unique_substring",
    "lower_bound",
    "max_depth",
    "max_sliding_window",
    "max_subarray",
    "merge_intervals",
    "permutations",
    "rob",
    "shortest_unweighted",
    "subarray_sum",
    "subsets",
    "topological_sort",
    "two_sum",
    "unique_paths",
]
