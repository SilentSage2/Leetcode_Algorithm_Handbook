"""递归与回溯参考实现。"""

from __future__ import annotations

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    """返回 nums 的全部子集；输入位置被视为互异。"""
    answers = []
    path = []

    def dfs(start: int) -> None:
        answers.append(path.copy())
        for index in range(start, len(nums)):
            path.append(nums[index])
            dfs(index + 1)
            path.pop()

    dfs(0)
    return answers


def permutations(nums: List[int]) -> List[List[int]]:
    """返回互异输入元素的全部排列。"""
    answers = []
    path = []
    used = [False] * len(nums)

    def dfs() -> None:
        if len(path) == len(nums):
            answers.append(path.copy())
            return

        for index, value in enumerate(nums):
            if used[index]:
                continue
            used[index] = True
            path.append(value)
            dfs()
            path.pop()
            used[index] = False

    dfs()
    return answers
