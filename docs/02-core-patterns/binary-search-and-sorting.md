# 二分查找与排序

## 1. 二分的本质：寻找分界

二分查找不只是“在有序数组找某个数”。更一般地，它在一个单调的真假序列中寻找边界：

```text
False False False | True True True
                  ^ 第一个 True
```

## 2. 推荐模板：左闭右开

寻找第一个大于等于 `target` 的位置（lower bound）：

```python
def lower_bound(nums: list[int], target: int) -> int:
    left, right = 0, len(nums)  # 搜索区间 [left, right)

    while left < right:
        middle = left + (right - left) // 2
        if nums[middle] < target:
            left = middle + 1
        else:
            right = middle

    return left
```

不变量：答案始终位于 `[left, right]` 中。循环结束时 `left == right`，这个位置就是分界；若所有值都小于目标，返回 `len(nums)`。

由 lower bound 可以得到：

- 是否存在：`index < n and nums[index] == target`。
- 第一个大于 `target`：把条件改为 `nums[middle] <= target` 时丢弃左半边。
- 最后一个小于等于 `target`：`upper_bound(target) - 1`。

## 3. 在答案空间二分

有些题的数组本身未必是要搜索的对象，但候选答案具有单调性。

例如“最小速度使得能在 `h` 小时内吃完香蕉”：

- 给定速度 `speed`，可以 `O(n)` 判断能否按时完成。
- 若速度 `speed` 可行，更快速度一定也可行。
- 因而可寻找“第一个可行速度”。

```python
def first_true(low: int, high: int, feasible) -> int:
    """返回闭区间 [low, high] 中第一个使 feasible 为 True 的值。"""
    left, right = low, high
    while left < right:
        middle = left + (right - left) // 2
        if feasible(middle):
            right = middle
        else:
            left = middle + 1
    return left
```

看到“最小的最大值”“最大的最小值”，要考虑答案二分，但必须先证明 `feasible` 具有单调性。

## 4. 排序算法应该理解什么

LeetCode 中大部分时候可以使用 `sorted`，但你应理解几个基本算法：

| 算法 | 平均时间 | 最坏时间 | 额外空间 | 稳定性 | 核心思想 |
|---|---:|---:|---:|---|---|
| 冒泡/选择/插入 | `O(n²)` | `O(n²)` | `O(1)` | 各异 | 基础教学、小规模数据 |
| 归并排序 | `O(n log n)` | `O(n log n)` | `O(n)` | 稳定 | 分开排序再线性合并 |
| 快速排序 | `O(n log n)` | `O(n²)` | 递归栈 | 通常不稳定 | partition 后递归两侧 |
| 堆排序 | `O(n log n)` | `O(n log n)` | `O(1)` | 不稳定 | 反复取堆顶 |

**稳定排序**：相等键的元素在排序后保持原相对顺序。Python 的 Timsort 是稳定的。

## 5. 归并排序

```python
def merge_sort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums[:]

    middle = len(nums) // 2
    left = merge_sort(nums[:middle])
    right = merge_sort(nums[middle:])

    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
```

正确性来自：两边各自有序，因此每次取两边头部较小者，就是剩余所有元素中的最小值。

## 6. 快速选择（Quickselect）

求第 `k` 大/小时，不一定要全部排序。Quickselect 使用 partition，只递归答案所在一侧：平均 `O(n)`，最坏 `O(n²)`。面试中要说明随机 pivot 可降低遇到最坏情况的概率。

## 7. 代表题

- [704. Binary Search](https://leetcode.com/problems/binary-search/)
- [34. Find First and Last Position](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)
- [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
- [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)
- [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)
- [912. Sort an Array](https://leetcode.com/problems/sort-an-array/)

## 8. 二分调试三问

1. 搜索区间的端点是否包含？
2. 判断为 True 时保留哪一半，`middle` 本身是否可能是答案？
3. 循环结束条件与返回值代表什么？

不要混用不同模板的初始化、更新和循环条件。
