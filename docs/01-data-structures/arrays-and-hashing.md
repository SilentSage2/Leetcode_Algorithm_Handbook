# 数组与哈希表

## 1. 数组解决什么问题

数组把元素连续地组织起来，核心能力是**按下标随机访问**：知道位置 `i` 时，读取 `nums[i]` 是 `O(1)`。

代价是中间插入或删除通常为 `O(n)`，因为后面的元素需要移动。Python 的 `list` 是动态数组；`append` 是摊还 `O(1)`。

### 常见数组思维

- 原地覆盖：用写指针把保留元素写到前面。
- 从后向前合并：当数组尾部有空位，避免覆盖尚未处理的数据。
- 排序后利用顺序：相邻去重、双指针、区间合并。
- 下标本身作为信息：原地标记、循环置换，但必须确认能否修改输入。

### 原地删除指定值

```python
def remove_value(nums: list[int], target: int) -> int:
    write = 0
    for value in nums:
        if value != target:
            nums[write] = value
            write += 1
    return write
```

不变量：`nums[:write]` 始终是已经扫描部分中所有不等于 `target` 的元素，并保持原顺序。

## 2. 哈希表解决什么问题

哈希表把键映射到桶，平均 `O(1)` 完成查询、插入和删除。Python 中：

- `dict`：键到值，例如“数字 → 下标”“字符 → 次数”。
- `set`：只关心是否出现，例如 visited、去重。

它本质上常用于**用空间换时间**：把之后会重复询问的信息预先保存。

## 3. 两数之和：从 `O(n²)` 到 `O(n)`

对当前数 `x`，需要知道补数 `target - x` 是否在之前出现。

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return []
```

为什么先查再存？若 `target = 6` 且当前值为 `3`，先存再查可能让同一个元素被使用两次。

- 时间：`O(n)` 平均。
- 空间：`O(n)`。

## 4. 频率统计与分组

### 字母异位词分组

如果字符集固定为小写字母，可以用长度 26 的频率向量作为哈希键：

```python
from collections import defaultdict

def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in words:
        counts = [0] * 26
        for char in word:
            counts[ord(char) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())
```

列表不可哈希，所以要转成 tuple。若总字符数为 `L`，时间 `O(L)`，忽略固定的 26 维转换成本。

## 5. 原地哈希：利用输入范围

当题目说长度为 `n`，数字都在 `1..n`，下标可以充当哈希槽。常见技巧是把 `abs(nums[i]) - 1` 对应位置变负，表示该数字出现过。

使用前必须确认：

- 允许修改输入；
- 数字范围严格受控；
- 负号不会破坏后续读取，所以要使用绝对值。

这不是通用魔法，而是利用约束编码状态。

## 6. 什么时候先排序，什么时候用哈希

| 目标 | 哈希 | 排序 |
|---|---|---|
| 查询是否出现 | 平均 `O(1)`，额外 `O(n)` 空间 | 排序后 `O(log n)` 查询 |
| 保留原下标 | 容易 | 需要一起保存下标 |
| 需要有序关系 | 不直接支持 | 很适合双指针、相邻比较 |
| 空间要求严格 | 不利 | 原地排序可能更合适 |
| 输出顺序需确定 | 需额外处理 | 天然稳定可控 |

## 7. 代表题

- [1. Two Sum](https://leetcode.com/problems/two-sum/)：补数哈希。
- [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/)：设计规范化键。
- [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)：只从序列起点扩展。
- [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)：前缀积与后缀积。
- [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/)：下标原地哈希，进阶。

## 8. 面试自问

1. 哈希表里究竟保存“是否存在”“次数”“最近下标”还是“全部下标”？
2. 当前元素应该在查询前还是查询后写入？
3. 是否需要恢复输入顺序或输出稳定顺序？
4. 最坏哈希冲突通常是否需要讨论？一般说明平均复杂度即可，除非面试官追问。
