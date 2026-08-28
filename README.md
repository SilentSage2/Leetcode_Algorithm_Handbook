# LeetCode Algorithm Handbook

一份面向算法初学者的中文 LeetCode 学习手册：不仅告诉你“模板怎么背”，更解释算法为什么成立、如何识别题型、状态如何设计，以及面试时怎样把思路说清楚。

> 如果你看到 `top-down`、`bottom-up`、状态转移、单调栈、并查集这些词就发懵，请从头按顺序读。这里默认你会 Python 基础语法，但不假设你学过算法。

## 你会建立什么能力

学完后，你应该能回答四个问题：

1. **识别**：题目属于哪类模式？哪些信号支持这个判断？
2. **建模**：变量、状态、边、区间或搜索空间分别是什么？
3. **证明**：为什么不会漏解、重复计算或得到错误顺序？
4. **实现**：复杂度是多少？边界条件和 Python 陷阱在哪里？

## 从哪里开始

| 阶段 | 主题 | 你要掌握的核心问题 |
|---|---|---|
| 0 | [复杂度与 Python 基础](docs/00-foundations/complexity-and-python.md) | 程序为什么快或慢？递归栈算不算空间？ |
| 0 | [通用解题框架](docs/00-foundations/problem-solving-framework.md) | 拿到陌生题时如何从暴力解走到优化解？ |
| 1 | [数组与哈希表](docs/01-data-structures/arrays-and-hashing.md) | 如何用额外空间换查询速度？ |
| 1 | [链表、栈、队列与堆](docs/01-data-structures/linked-list-stack-queue-heap.md) | 数据访问顺序如何决定结构？ |
| 2 | [双指针与滑动窗口](docs/02-core-patterns/two-pointers-and-sliding-window.md) | 指针为什么只需单向移动？ |
| 2 | [前缀和、差分与区间](docs/02-core-patterns/prefix-sum-and-intervals.md) | 如何复用重复的区间计算？ |
| 2 | [二分查找与排序](docs/02-core-patterns/binary-search-and-sorting.md) | 如何在“答案空间”上二分？ |
| 3 | [递归与分治](docs/03-recursion-backtracking/recursion-and-divide-conquer.md) | 调用栈到底保存了什么？ |
| 3 | [回溯](docs/03-recursion-backtracking/backtracking.md) | 如何系统枚举且正确撤销选择？ |
| 4 | [动态规划核心原理](docs/04-dynamic-programming/README.md) | top-down 和 bottom-up 到底是什么？ |
| 4 | [线性与网格 DP](docs/04-dynamic-programming/linear-and-grid-dp.md) | 状态、转移、初值、顺序如何确定？ |
| 4 | [背包 DP](docs/04-dynamic-programming/knapsack.md) | 为什么循环顺序会改变题意？ |
| 4 | [子序列、区间与树形 DP](docs/04-dynamic-programming/subsequence-interval-tree-dp.md) | 一维状态不够时怎样增加维度？ |
| 5 | [树](docs/05-trees-graphs/trees.md) | DFS 返回值应表达什么？ |
| 5 | [图](docs/05-trees-graphs/graphs.md) | BFS、DFS、拓扑排序和最短路怎样选择？ |
| 6 | [贪心](docs/06-greedy-advanced/greedy.md) | 局部最优何时能推出全局最优？ |
| 6 | [并查集、Trie、单调结构](docs/06-greedy-advanced/union-find-trie-monotonic.md) | 特殊结构如何把复杂操作降到线性或对数级？ |
| 7 | [面试表达与训练计划](docs/07-interview/study-plan-and-interview.md) | 如何在 35 分钟内完成澄清、建模、编码与测试？ |

赶时间时可以先看 [一页速查表](CHEATSHEET.md)，但速查表不能替代对不变量和状态定义的理解。

## 最重要的学习方式

每学一个模式，按同一套流程：

1. 先写最直接的暴力解，并算清复杂度。
2. 找出暴力解中重复计算的部分。
3. 用一句完整的话定义不变量或 DP 状态。
4. 不看答案，独立写出模板。
5. 用最小输入、空输入、重复元素和极端输入手动运行。
6. 隔一天、隔一周各重写一次。

不要用“看懂题解”代替“能够从信号推导出解法”。真正的掌握标准是：你能解释为什么这样做，以及换一个题面后还能认出来。

## 动态规划先给一个直觉

动态规划不是某一段固定代码，而是把一个问题拆成**有依赖关系、会重复出现的子问题**。

- **Top-down（自顶向下）**：从原问题开始递归询问子问题；用 memo（缓存）保证每个状态只算一次。
- **Bottom-up（自底向上）**：先算最小子问题，再按依赖顺序填表，直到原问题。

二者通常在计算同一张“状态依赖图”，区别只是执行顺序。完整推导见 [动态规划核心原理](docs/04-dynamic-programming/README.md)。

## 可运行代码

`algorithms/` 提供不依赖第三方库的 Python 参考实现，`tests/` 覆盖主要模板。

```bash
python3 -m unittest discover -s tests -v
```

代码的作用是帮助验证理解，不建议在第一次做题时整段复制。

## 推荐刷题顺序

每章都列了代表题。对初学者，更有效的顺序是：

```text
同一模式 2 道简单题
→ 1 道中等题
→ 隔天盲写模板
→ 一周后做同模式的新题
```

题量不是目标。能够独立复现“识别信号 → 建模 → 证明 → 复杂度”才是目标。

## 约定

- 主要语言：Python 3。
- 复杂度中，`n` 通常表示输入规模，`V/E` 表示图的顶点数/边数。
- 区间默认优先使用左闭右开 `[left, right)`，除非题目另有说明。
- LeetCode 题目链接指向英文站；题号与中文站一致。

## License

[MIT](LICENSE)
