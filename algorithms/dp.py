"""动态规划参考实现：每个函数的 docstring 给出状态语义。"""

from __future__ import annotations

from bisect import bisect_left
from functools import lru_cache
from typing import List


def climb_top_down(n: int) -> int:
    """Top-down：ways(step) 表示到达 step 阶的方法数。"""
    if n < 0:
        raise ValueError("n must be non-negative")

    @lru_cache(maxsize=None)
    def ways(step: int) -> int:
        if step <= 1:
            return 1
        return ways(step - 1) + ways(step - 2)

    return ways(n)


def climb_bottom_up(n: int) -> int:
    """Bottom-up：从基本状态 0、1 依次算到 n。"""
    if n < 0:
        raise ValueError("n must be non-negative")

    two_back = one_back = 1
    for _ in range(2, n + 1):
        two_back, one_back = one_back, two_back + one_back
    return one_back


def rob(nums: List[int]) -> int:
    """返回不选择相邻元素时的最大非负和。"""
    two_back = one_back = 0
    for value in nums:
        two_back, one_back = one_back, max(one_back, two_back + value)
    return one_back


def max_subarray(nums: List[int]) -> int:
    """Kadane：ending_here 表示必须以当前位置结尾的最大和。"""
    if not nums:
        raise ValueError("nums must not be empty")

    ending_here = answer = nums[0]
    for value in nums[1:]:
        ending_here = max(value, ending_here + value)
        answer = max(answer, ending_here)
    return answer


def unique_paths(rows: int, cols: int) -> int:
    """只向右或向下时，从左上到右下的路径数。"""
    if rows <= 0 or cols <= 0:
        return 0

    dp = [0] * cols
    dp[0] = 1
    for _ in range(rows):
        for col in range(1, cols):
            dp[col] += dp[col - 1]
    return dp[-1]


def coin_change(coins: List[int], amount: int) -> int:
    """dp[current] 表示凑出 current 金额的最少硬币数。"""
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin values must be positive")

    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0

    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= current:
                dp[current] = min(dp[current], dp[current - coin] + 1)
    return -1 if dp[amount] == unreachable else dp[amount]


def can_partition(nums: List[int]) -> bool:
    """0/1 背包：判断能否选一个子集，使其和为总和的一半。"""
    if any(value < 0 for value in nums):
        raise ValueError("this formulation requires non-negative values")

    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True

    for value in nums:
        for current in range(target, value - 1, -1):
            dp[current] = dp[current] or dp[current - value]
    return dp[target]


def length_of_lis(nums: List[int]) -> int:
    """tails[i] 保存长度 i+1 的递增子序列可能的最小结尾。"""
    tails = []
    for value in nums:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def longest_common_subsequence(text1: str, text2: str) -> int:
    """返回两个字符串的最长公共子序列长度。"""
    previous = [0] * (len(text2) + 1)

    for char1 in text1:
        current = [0] * (len(text2) + 1)
        for col, char2 in enumerate(text2, start=1):
            if char1 == char2:
                current[col] = previous[col - 1] + 1
            else:
                current[col] = max(previous[col], current[col - 1])
        previous = current
    return previous[-1]
