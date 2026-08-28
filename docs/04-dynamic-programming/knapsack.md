# 背包 DP：循环顺序为什么会改变题意

背包问题是理解二维状态、空间压缩和循环顺序的最佳模型。

## 1. 0/1 背包

有 `n` 个物品，第 `i` 个重量 `weight[i]`、价值 `value[i]`，容量为 `capacity`。每个物品最多使用一次。

### 二维状态

> `dp[i][c]` 表示只考虑前 `i` 个物品、容量上限为 `c` 时的最大价值。

面对第 `i` 个物品：

- 不选：`dp[i-1][c]`；
- 若装得下，选择：`dp[i-1][c-weight] + value`。

```math
dp[i][c]=\max\left(dp[i-1][c],\ dp[i-1][c-weight_i]+value_i\right).
```

两个候选都来自上一行，体现每个物品只能使用一次。

```python
def zero_one_knapsack(
    weights: list[int], values: list[int], capacity: int
) -> int:
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = weights[i - 1]
        value = values[i - 1]
        for current_capacity in range(capacity + 1):
            dp[i][current_capacity] = dp[i - 1][current_capacity]
            if weight <= current_capacity:
                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    dp[i - 1][current_capacity - weight] + value,
                )
    return dp[n][capacity]
```

## 2. 一维压缩：容量必须倒序

```python
def zero_one_knapsack_optimized(
    weights: list[int], values: list[int], capacity: int
) -> int:
    dp = [0] * (capacity + 1)

    for weight, value in zip(weights, values):
        for current_capacity in range(capacity, weight - 1, -1):
            dp[current_capacity] = max(
                dp[current_capacity],
                dp[current_capacity - weight] + value,
            )
    return dp[capacity]
```

为什么倒序？处理当前物品时，`dp[current_capacity - weight]` 必须仍代表“没用过当前物品”的上一行。倒序确保较小容量尚未被当前物品更新。

若正序，较小容量先加入当前物品，较大容量又读取这个新值，相当于同一物品可重复使用。

## 3. 完全背包：容量正序

完全背包允许每种物品无限次使用。此时正序正是我们想要的：

```python
for weight, value in zip(weights, values):
    for current_capacity in range(weight, capacity + 1):
        dp[current_capacity] = max(
            dp[current_capacity],
            dp[current_capacity - weight] + value,
        )
```

| 题型 | 容量遍历 | 原因 |
|---|---|---|
| 0/1 背包 | 从大到小 | 当前物品只能用一次 |
| 完全背包 | 从小到大 | 当前物品可以重复用 |

## 4. 分割等和子集

总和为 `total`。若总和为奇数，不可能平分；否则问题变成：能否从每个数字最多选一次，凑出 `total // 2`。

定义 `dp[c]` 为是否能凑出和 `c`：

```python
def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2 == 1:
        return False

    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True

    for value in nums:
        for current in range(target, value - 1, -1):
            dp[current] = dp[current] or dp[current - value]
    return dp[target]
```

`dp[0]=True` 表示“不选任何元素可以凑出 0”。

## 5. 零钱兑换：求最少硬币

每种硬币可无限使用，是完全背包。定义 `dp[amount]` 为凑出该金额的最少硬币数：

```python
def coin_change(coins: list[int], amount: int) -> int:
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0

    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= current:
                dp[current] = min(dp[current], dp[current - coin] + 1)

    return -1 if dp[amount] == unreachable else dp[amount]
```

不能把所有状态初始化为 0，因为 0 会被误认为“无需硬币即可到达”。使用 `amount + 1` 作为不可能的上界哨兵。

## 6. 求组合数和排列数：外层循环决定含义

若求凑出金额的**组合数**，顺序不同视为同一种：

```python
dp = [0] * (amount + 1)
dp[0] = 1
for coin in coins:                    # 先固定硬币
    for current in range(coin, amount + 1):
        dp[current] += dp[current - coin]
```

若求**排列数**，`1+2` 与 `2+1` 不同：

```python
dp = [0] * (target + 1)
dp[0] = 1
for current in range(1, target + 1):  # 先固定总和/位置
    for value in nums:
        if value <= current:
            dp[current] += dp[current - value]
```

不要死记“谁在外层”。问自己：当前转移是在枚举最后一个元素，还是逐个引入物品种类？

## 7. 背包识别信号

- 从一组数中选一些；
- 每个可选一次或无限次；
- 有容量、目标和、预算；
- 问最大价值、最小数量、是否可行或方案数。

## 8. 代表题

- [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/)
- [494. Target Sum](https://leetcode.com/problems/target-sum/)
- [474. Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/)
- [322. Coin Change](https://leetcode.com/problems/coin-change/)
- [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/)
- [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/)

## 9. 面试自问

1. 每个物品能用几次？
2. 求最值、可行性还是计数？不可达状态应初始化为什么？
3. 顺序不同是否算不同方案？
4. 空间压缩后，当前更新应读取上一层还是本层状态？
