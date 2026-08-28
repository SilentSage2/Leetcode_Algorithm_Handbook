# 贪心：局部选择何时能得到全局最优

## 1. 贪心不是“每次选看起来最好的”

贪心算法每一步做局部选择，并且不回头。它正确的关键不是代码简单，而是能证明：这个选择不会排除任何更优的全局解。

DP 会保留多个状态并比较未来结果；贪心主动丢弃其他选择，因此证明负担更高。

## 2. 常见证明方法

### 交换论证（exchange argument）

假设存在一个最优解没有采用贪心选择。证明可以把其中某个选择交换为贪心选择，结果不会变差。反复交换，就得到包含贪心选择的最优解。

### 领先法（stays ahead）

证明贪心方案在每个前缀上都不比任意其他方案差。

### 切割性质

在图算法中，证明跨越某个切割的最轻安全边可以属于最小生成树。

## 3. 区间调度：按结束时间最早

目标是选择最多个互不重叠区间。贪心策略：每次选择结束最早的可行区间。

为什么不是开始最早、长度最短？结束越早，为未来保留的时间越多。

交换证明：任意最优方案的第一个区间若不是结束最早者，把它换成结束最早区间，不会与后续区间产生新冲突，方案数量不减少。

```python
def max_non_overlapping(intervals: list[tuple[int, int]]) -> int:
    intervals.sort(key=lambda interval: interval[1])
    count = 0
    previous_end = float("-inf")

    for start, end in intervals:
        if start >= previous_end:
            count += 1
            previous_end = end
    return count
```

## 4. Jump Game：维护最远可达位置

```python
def can_jump(nums: list[int]) -> bool:
    farthest = 0
    for index, jump in enumerate(nums):
        if index > farthest:
            return False
        farthest = max(farthest, index + jump)
    return True
```

不变量：扫描到 `index` 前，`farthest` 是从所有已可达位置出发能到达的最远下标。只需要知道可达范围，不需要保存每条具体路径。

## 5. 买卖股票

只能交易一次时，扫描过程中维护此前最低价格；在当天卖出的最好利润是 `price - minimum_so_far`。

```python
def max_profit(prices: list[int]) -> int:
    minimum = float("inf")
    answer = 0
    for price in prices:
        minimum = min(minimum, price)
        answer = max(answer, price - minimum)
    return answer
```

这里的贪心摘要保留了未来计算所需的全部信息：过去价格中只可能由最低价带来更大利润。

## 6. 贪心失败示例：零钱

硬币 `[1, 3, 4]`，目标 6。每次拿最大硬币会得到 `4+1+1` 共 3 枚，但最优是 `3+3` 共 2 枚。

因此“看起来合理”不等于正确。若无法给出交换论证、不变量或问题特有性质，应考虑 DP。

## 7. 常见贪心信号

- 区间选择，按起点或终点排序后扫描；
- 只需维护前缀中的最佳摘要；
- 可以证明一个选择支配另一个选择；
- 最小生成树、Huffman 编码等有成熟切割/合并性质。

## 8. 代表题

- [55. Jump Game](https://leetcode.com/problems/jump-game/)
- [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/)
- [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)
- [763. Partition Labels](https://leetcode.com/problems/partition-labels/)
- [134. Gas Station](https://leetcode.com/problems/gas-station/)

## 9. 面试时必须回答

1. 局部选择是什么？
2. 哪些候选被丢弃？
3. 为什么被丢弃者不可能导致更优解？
4. 排序键为什么是这个，而不是另一个？
