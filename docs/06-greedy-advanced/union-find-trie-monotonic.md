# 并查集、Trie 与单调结构

这些结构不是每题都用，但识别到对应操作模式时非常强。

## 1. 并查集（Union-Find / DSU）

并查集维护若干互不相交的集合，支持：

- `find(x)`：查询 `x` 所属集合的代表根；
- `union(a, b)`：合并两个集合。

```python
class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def find(self, node: int) -> int:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, first: int, second: int) -> bool:
        root_a = self.find(first)
        root_b = self.find(second)
        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        self.components -= 1
        return True
```

两项优化：

- 路径压缩：`find` 后让路径节点直接指向根。
- 按秩合并：把较矮树接到较高树下。

合并使用这两项后，单次操作摊还复杂度近似 `O(1)`，严格写作反 Ackermann 复杂度。

适用：动态连通性、冗余边、Kruskal 最小生成树、账号合并。

## 2. Trie（前缀树）

Trie 按字符边组织单词，共享相同前缀。查询时间取决于单词长度，而不是词典中单词数量。

```python
class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_word = True

    def _find(self, text: str) -> TrieNode | None:
        node = self.root
        for char in text:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._find(prefix) is not None
```

`is_word` 很重要：插入 `apple` 后，`app` 是存在的前缀，但未必是完整单词。

适用：前缀搜索、字典匹配、Word Search II、自动补全。

## 3. 单调栈

单调栈保持栈内值单调，常用于寻找每个元素左/右侧第一个更大或更小元素。

### 每日温度

栈保存尚未找到更高温度的下标，并维持对应温度递减：

```python
def daily_temperatures(temperatures: list[int]) -> list[int]:
    answer = [0] * len(temperatures)
    stack: list[int] = []

    for index, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous = stack.pop()
            answer[previous] = index - previous
        stack.append(index)
    return answer
```

每个下标入栈一次、出栈一次，总时间 `O(n)`，即使代码中有嵌套 `while`。

为什么存下标而不是值？答案需要距离；下标同时可访问原值。

适用：next greater element、柱状图最大矩形、接雨水、股票价格跨度。

## 4. 单调队列

单调队列同时维护：

- 队首是当前窗口最大值；
- 队列中的下标对应值单调递减；
- 移除已滑出窗口的下标；
- 新值进入时，从队尾删除不可能再成为最大值的较小元素。

```python
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    if k <= 0 or not nums:
        return []

    queue: deque[int] = deque()
    answer: list[int] = []

    for index, value in enumerate(nums):
        while queue and queue[0] <= index - k:
            queue.popleft()
        while queue and nums[queue[-1]] <= value:
            queue.pop()
        queue.append(index)
        if index >= k - 1:
            answer.append(nums[queue[0]])
    return answer
```

被新值从队尾删除的旧值更小、过期更早，所以永远不可能在未来成为窗口最大值。

## 5. Fenwick Tree 与 Segment Tree 概览

当数组会在线更新，又要反复查询区间：

- Fenwick Tree（树状数组）：单点更新、前缀和查询均 `O(log n)`，实现较短。
- Segment Tree（线段树）：支持更通用的区间聚合和懒更新，查询/更新常为 `O(log n)`，代码更复杂。

普通前缀和更新一个元素后需要重算后续所有值；这些树结构用层级区间摘要避免全量更新。初学阶段先掌握前缀和，遇到“动态更新 + 多次查询”再学习它们。

## 6. 位运算基础

| 操作 | 含义 |
|---|---|
| `x & 1` | 判断奇偶 |
| `x & (x - 1)` | 去掉最低位的 1 |
| `x & -x` | 取最低位的 1（lowbit） |
| `mask | (1 << i)` | 把第 `i` 位置 1 |
| `mask & (1 << i)` | 判断第 `i` 位 |
| `a ^ a = 0` | 异或抵消相同元素 |

Python 负整数位运算使用无限精度补码语义；涉及固定 32 位时要显式掩码。

## 7. 代表题

- [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/)
- [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/)
- [208. Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/)
- [212. Word Search II](https://leetcode.com/problems/word-search-ii/)
- [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)
- [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)
- [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)
- [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/)
