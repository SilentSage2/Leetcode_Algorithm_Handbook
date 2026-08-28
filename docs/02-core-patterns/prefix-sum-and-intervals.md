# 前缀和、差分与区间

核心思想：预先保存累计信息，让之后的区间查询不再重复扫描。

## 1. 一维前缀和

定义 `prefix[i]` 为前 `i` 个元素之和，即 `nums[0:i]` 的和。注意它不含 `nums[i]`。

```python
prefix = [0] * (len(nums) + 1)
for i, value in enumerate(nums):
    prefix[i + 1] = prefix[i] + value
```

左闭右开区间 `[left, right)` 的和：

```math
\mathrm{rangeSum}(left,right)=prefix[right]-prefix[left].
```

多放一个开头的 `0`，可以统一处理从下标 0 开始的区间，无需特殊分支。

## 2. 和为 `k` 的子数组：前缀和 + 哈希

若当前位置前缀和是 `current`，需要之前存在前缀和 `current - k`：

```math
current-previous=k.
```

```python
def subarray_sum(nums: list[int], k: int) -> int:
    frequency = {0: 1}
    current = 0
    answer = 0

    for value in nums:
        current += value
        answer += frequency.get(current - k, 0)
        frequency[current] = frequency.get(current, 0) + 1
    return answer
```

`{0: 1}` 表示“在读取任何元素前，前缀和 0 已出现一次”，它让从下标 0 开始且和为 `k` 的子数组被正确计数。

为什么保存次数而不是是否存在？题目求子数组**数量**，相同前缀和可能在多个位置出现，每个位置都会形成一个不同子数组。

## 3. 二维前缀和

定义 `prefix[r+1][c+1]` 为矩形 `matrix[0:r+1][0:c+1]` 的元素和。用容斥：

```math
prefix[r+1][c+1]
=matrix[r][c]+prefix[r][c+1]+prefix[r+1][c]-prefix[r][c].
```

查询任意矩形时同样“总区域减去上方和左方，再加回被减两次的左上角”。

## 4. 差分数组：批量区间更新

如果频繁对区间 `[left, right]` 全部加 `delta`，逐个更新太慢。差分数组只记录变化点：

```python
difference[left] += delta
if right + 1 < n:
    difference[right + 1] -= delta
```

最后对 `difference` 求前缀和即可恢复每个位置的最终值。

前缀和与差分互为相反操作：

- 前缀和擅长“静态数组，多次区间查询”。
- 差分擅长“多次区间更新，最后统一读取”。

## 5. 区间合并

先按起点排序。维护已经合并的最后一个区间：

```python
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    if not intervals:
        return []

    intervals.sort(key=lambda interval: interval[0])
    merged = [intervals[0][:]]

    for start, end in intervals[1:]:
        previous = merged[-1]
        if start <= previous[1]:
            previous[1] = max(previous[1], end)
        else:
            merged.append([start, end])
    return merged
```

排序后，如果新区间起点已经超过最后区间终点，它也不可能和更早的任何区间重叠。

## 6. 代表题

- [303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/)
- [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)
- [304. Range Sum Query 2D](https://leetcode.com/problems/range-sum-query-2d-immutable/)
- [1109. Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/)
- [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- [57. Insert Interval](https://leetcode.com/problems/insert-interval/)

## 7. 易错点

- 没有明确前缀下标含义，导致 off-by-one。
- 子数组含负数时误用普通滑窗；前缀和哈希不依赖正数单调性。
- 求数量却只用 set。
- 区间端点是闭区间还是半开区间没有统一。
