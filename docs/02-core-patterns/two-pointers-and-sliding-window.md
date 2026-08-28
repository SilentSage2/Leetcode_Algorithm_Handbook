# 双指针与滑动窗口

双指针不是某个固定模板，而是让两个位置变量协同移动，从而避免重复扫描。

## 1. 对撞指针

适用于有序数组或具有“移动一端可排除一批答案”的问题。

### 有序数组两数之和

```python
def two_sum_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None
```

为什么移动是安全的？

- 和太小：固定当前最小值 `nums[left]` 时，搭配比 `nums[right]` 更小的数只会更小，因此当前左值不可能形成答案，可丢弃。
- 和太大：同理可丢弃当前右值。

这段排除性证明比记住代码更重要。

## 2. 同向快慢指针

适用于原地覆盖、删除、去重和链表问题。

- `read` 探索新元素。
- `write` 指向下一个写入位置。
- 不变量：`[0, write)` 已经满足目标条件。

## 3. 固定长度滑动窗口

求长度为 `k` 的连续子数组最大和：

```python
def max_sum_fixed_window(nums: list[int], k: int) -> int:
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")

    window_sum = sum(nums[:k])
    answer = window_sum
    for right in range(k, len(nums)):
        window_sum += nums[right] - nums[right - k]
        answer = max(answer, window_sum)
    return answer
```

相邻窗口只差一个进入元素和一个离开元素，所以无需每次重新求和。

## 4. 可变长度滑动窗口

标准结构：

```python
left = 0
for right, value in enumerate(sequence):
    add(value)
    while window_is_invalid():
        remove(sequence[left])
        left += 1
    update_answer(left, right)
```

语义是“右端负责探索，左端负责恢复合法性”。

### 最长无重复子串

```python
def longest_unique_substring(text: str) -> int:
    counts: dict[str, int] = {}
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
```

不变量：更新答案时，窗口中每个字符最多出现一次。

时间为什么是 `O(n)`？右指针移动 `n` 次，左指针一生也最多移动 `n` 次，因此总操作是 `O(2n)`。

## 5. 最短窗口和最长窗口的更新时机

- 求**最长合法窗口**：通常收缩到合法后更新答案。
- 求**最短满足窗口**：窗口一旦满足，就在 `while` 中记录答案并继续收缩，尝试更短。

```python
for right in range(len(nums)):
    add(nums[right])
    while window_satisfies_requirement():
        answer = min(answer, right - left + 1)
        remove(nums[left])
        left += 1
```

## 6. 什么时候不能直接滑窗

滑动窗口通常需要某种单调性：扩张窗口只会让某条件朝一个方向变化，收缩可以恢复它。

例如“和至少为 target”的最短子数组，当所有数为正时可滑窗；若允许负数，移除左元素可能让和变大，单调性破坏，普通滑窗不再可靠，可能需要前缀和与单调队列。

## 7. 常见错误

- 用 `if` 收缩一次，而实际需要 `while` 直到合法。
- `right - left` 和 `right - left + 1` 混淆。
- 移动 `left` 前忘记从窗口状态删除旧元素。
- 用集合但需要频率；出现两次时集合无法表达“还剩一次”。
- 没有先证明指针不回退是安全的。

## 8. 代表题

- [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
- [15. 3Sum](https://leetcode.com/problems/3sum/)
- [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
- [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
