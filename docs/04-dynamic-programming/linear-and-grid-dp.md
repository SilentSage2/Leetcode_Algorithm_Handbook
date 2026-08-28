# 线性 DP 与网格 DP

## 1. 打家劫舍：线性 DP 的标准推导

相邻房屋不能同时偷，求最大金额。

### 第一步：定义状态

> `dp[i]` 表示只考虑前 `i` 间房时能偷到的最大金额。

注意这里 `i` 是“房屋数量”，第 `i` 间房在数组中的下标是 `i-1`。这样 `dp[0]=0` 很自然。

### 第二步：最后一个决定

面对第 `i` 间房：

- 不偷：答案是 `dp[i-1]`；
- 偷：前一间不能偷，答案是 `dp[i-2] + nums[i-1]`。

```math
dp[i]=\max\left(dp[i-1],\ dp[i-2]+nums[i-1]\right).
```

### Bottom-up

```python
def rob(nums: list[int]) -> int:
    n = len(nums)
    dp = [0] * (n + 1)
    if n >= 1:
        dp[1] = nums[0]

    for i in range(2, n + 1):
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])
    return dp[n]
```

### Top-down

```python
from functools import lru_cache

def rob_top_down(nums: list[int]) -> int:
    @lru_cache(maxsize=None)
    def best(index: int) -> int:
        """返回从 index 开始能偷到的最大金额。"""
        if index >= len(nums):
            return 0
        skip = best(index + 1)
        take = nums[index] + best(index + 2)
        return max(skip, take)

    return best(0)
```

两段代码状态方向不同：bottom-up 的 `dp[i]` 看前缀，top-down 的 `best(index)` 看后缀。它们都正确，因为定义和转移一致。

## 2. 最大子数组：状态必须包含“以当前位置结尾”

如果只定义 `dp[i]` 为“前 `i` 个数的最大子数组和”，很难知道新元素能否接在旧答案后。加入关键约束：

> `dp[i]` 表示**必须以 `nums[i]` 结尾**的最大子数组和。

于是前一个结尾若为正就接上，否则从当前数重新开始：

```math
dp[i]=\max\left(nums[i],\ dp[i-1]+nums[i]\right).
```

全局答案是 `max(dp)`，不一定是最后一个状态。

```python
def max_subarray(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums must not be empty")

    ending_here = answer = nums[0]
    for value in nums[1:]:
        ending_here = max(value, ending_here + value)
        answer = max(answer, ending_here)
    return answer
```

这也叫 Kadane 算法。

## 3. 网格 DP：不同路径

机器人只能向右或向下。定义：

> `dp[row][col]` 表示从左上角走到 `(row, col)` 的路径数量。

最后一步来自上方或左方：

```math
dp[row][col]=dp[row-1][col]+dp[row][col-1].
```

第一行和第一列都只有一种走法。也可以用额外哨兵简化边界：

```python
def unique_paths(rows: int, cols: int) -> int:
    if rows <= 0 or cols <= 0:
        return 0

    dp = [0] * cols
    dp[0] = 1
    for _ in range(rows):
        for col in range(1, cols):
            dp[col] += dp[col - 1]
    return dp[-1]
```

一维压缩后：

- 更新前 `dp[col]` 仍是上方值；
- 更新后的 `dp[col-1]` 已是当前行左方值。

所以循环必须从左到右。

## 4. 最小路径和

定义 `dp[row][col]` 为到当前位置的最小代价。最后一步仍来自上方或左方，但把求和改成取最小：

```math
dp[row][col]=grid[row][col]+\min\left(dp[row-1][col],\ dp[row][col-1]\right).
```

边界只有一个来源，不能把不存在的来源默认为 0，否则算法会“从网格外免费进入”。可使用无穷大表示不可达：`float("inf")`。

## 5. 障碍物与不可达状态

有障碍时，该格路径数设为 0。求最小值时，不可达状态应设为正无穷；求最大值时常设为负无穷。初始化值必须表达真实语义。

## 6. 路径重建

只保存最优值无法直接输出具体路径。常用方法：

1. 额外保存 `parent[state]`，记录最优转移来自哪里；
2. 保留完整 DP 表，从终点根据相邻状态反向判断；
3. 在 top-down 中返回 `(最优值, 路径)`，但复制路径可能增加开销。

## 7. 代表题

- [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
- [198. House Robber](https://leetcode.com/problems/house-robber/)
- [213. House Robber II](https://leetcode.com/problems/house-robber-ii/)
- [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)
- [62. Unique Paths](https://leetcode.com/problems/unique-paths/)
- [63. Unique Paths II](https://leetcode.com/problems/unique-paths-ii/)
- [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/)
- [120. Triangle](https://leetcode.com/problems/triangle/)

## 8. 练习时必须说出的四句话

1. 我的状态 `dp[...]` 精确定义是……
2. 当前状态最后一步可能来自……
3. 基本状态是……，因为……
4. 我按……顺序计算，因为每个状态依赖……
