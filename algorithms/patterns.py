"""数组、窗口、二分、堆与单调结构的参考实现。"""

from __future__ import annotations

import heapq
from collections import deque
from typing import List, Optional, Tuple


def two_sum(nums: List[int], target: int) -> List[int]:
    """返回和为 target 的两个不同下标；无解时返回空列表。"""
    seen = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return []


def longest_unique_substring(text: str) -> int:
    """返回无重复字符的最长连续子串长度。"""
    counts = {}
    left = 0
    answer = 0

    for right, char in enumerate(text):
        counts[char] = counts.get(char, 0) + 1
        while counts[char] > 1:
            old = text[left]
            counts[old] -= 1
            left += 1
        answer = max(answer, right - left + 1)
    return answer


def lower_bound(nums: List[int], target: int) -> int:
    """在升序 nums 中返回第一个大于等于 target 的位置。"""
    left, right = 0, len(nums)
    while left < right:
        middle = left + (right - left) // 2
        if nums[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def subarray_sum(nums: List[int], target: int) -> int:
    """返回和恰好为 target 的连续子数组数量。"""
    prefix_frequency = {0: 1}
    current = 0
    answer = 0

    for value in nums:
        current += value
        answer += prefix_frequency.get(current - target, 0)
        prefix_frequency[current] = prefix_frequency.get(current, 0) + 1
    return answer


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """合并闭区间；不修改调用方提供的内部列表。"""
    if not intervals:
        return []
    ordered = sorted((interval[:] for interval in intervals), key=lambda x: x[0])
    merged = [ordered[0]]

    for start, end in ordered[1:]:
        previous = merged[-1]
        if start <= previous[1]:
            previous[1] = max(previous[1], end)
        else:
            merged.append([start, end])
    return merged


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """返回每个长度 k 窗口的最大值。"""
    if not nums:
        return []
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")

    candidates = deque()
    answer = []

    for index, value in enumerate(nums):
        while candidates and candidates[0] <= index - k:
            candidates.popleft()
        while candidates and nums[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(index)
        if index >= k - 1:
            answer.append(nums[candidates[0]])
    return answer


def daily_temperatures(temperatures: List[int]) -> List[int]:
    """对每天返回等待更高温度的天数；不存在则为 0。"""
    answer = [0] * len(temperatures)
    stack = []

    for index, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous = stack.pop()
            answer[previous] = index - previous
        stack.append(index)
    return answer


def kth_largest(nums: List[int], k: int) -> int:
    """使用大小为 k 的最小堆返回第 k 大元素。"""
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")

    heap = []
    for value in nums:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
