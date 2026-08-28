# 子序列、区间与树形 DP

## 1. 子序列与子数组的区别

- 子数组/子串要求连续。
- 子序列保持相对顺序，但可以跳过元素。

“连续”问题常能用窗口或以位置结尾的线性 DP；“子序列”经常需要比较多个先前位置或两个序列前缀。

## 2. 最长递增子序列（LIS）

### `O(n²)` DP

定义：

> `dp[i]` 表示**必须以 `nums[i]` 结尾**的最长严格递增子序列长度。

枚举所有在 `i` 之前且值更小的位置 `j`：

```math
dp[i]=1+\max dp[j].
```

如果没有可接的前驱，`dp[i]=1`。答案是 `max(dp)`。

```python
def length_of_lis_quadratic(nums: list[int]) -> int:
    if not nums:
        return 0

    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
```

### `O(n log n)` 的 tails 思想

维护 `tails[length-1]`：长度为 `length` 的递增子序列中，可能的最小结尾值。结尾越小，未来越容易接新元素。

```python
from bisect import bisect_left

def length_of_lis(nums: list[int]) -> int:
    tails: list[int] = []
    for value in nums:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)
```

注意 `tails` 不一定是原数组中的某一条真实 LIS；它保存各长度的最佳结尾摘要。

## 3. 最长公共子序列（LCS）

两个字符串需要二维状态：

> `dp[i][j]` 表示 `text1` 前 `i` 个字符与 `text2` 前 `j` 个字符的 LCS 长度。

若最后字符相同，可以接到两个更短前缀的答案后；否则至少跳过其中一个最后字符：

```math
dp[i][j]=
\begin{cases}
dp[i-1][j-1]+1, & \text{if the last characters match},\\
\max\left(dp[i-1][j],dp[i][j-1]\right), & \text{otherwise}.
\end{cases}
```

```python
def longest_common_subsequence(text1: str, text2: str) -> int:
    rows, cols = len(text1) + 1, len(text2) + 1
    dp = [[0] * cols for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]
```

## 4. 编辑距离

状态仍是两个前缀：将 `word1[:i]` 转换为 `word2[:j]` 的最少操作数。

最后一步可能是：

- 删除：从 `dp[i-1][j]` 来；
- 插入：从 `dp[i][j-1]` 来；
- 替换：从 `dp[i-1][j-1]` 来；
- 若末字符相同，不需要操作，直接继承对角状态。

二维 DP 的常见思考方式就是“最后一步对两个前缀分别消耗了多少”。

## 5. 区间 DP

定义状态为一个区间：

> `dp[left][right]` 表示闭区间 `[left, right]` 上的答案。

区间状态通常依赖更短区间，因此计算顺序必须按长度从短到长：

```python
for length in range(1, n + 1):
    for left in range(0, n - length + 1):
        right = left + length - 1
        # 使用更短区间更新 dp[left][right]
```

### 回文子串判断

区间是回文，当且仅当两端字符相同，且内部区间是回文；长度 1 和 2 需要自然的边界处理。

```python
def longest_palindromic_substring(text: str) -> str:
    n = len(text)
    if n == 0:
        return ""

    palindrome = [[False] * n for _ in range(n)]
    best_left = best_length = 0

    for length in range(1, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            if text[left] == text[right] and (
                length <= 2 or palindrome[left + 1][right - 1]
            ):
                palindrome[left][right] = True
                if length > best_length:
                    best_left, best_length = left, length

    return text[best_left : best_left + best_length]
```

## 6. 树形 DP

树没有普通数组下标顺序，但后序遍历天然让子状态先于父状态计算。

### 树上打家劫舍

对于每个节点返回两个值：

- `skip`：不偷当前节点时，子树最大收益；
- `take`：偷当前节点时，子树最大收益。

```python
def rob_tree(root) -> int:
    def dfs(node) -> tuple[int, int]:
        """返回 (skip_current, take_current)。"""
        if node is None:
            return 0, 0

        left_skip, left_take = dfs(node.left)
        right_skip, right_take = dfs(node.right)

        take = node.val + left_skip + right_skip
        skip = max(left_skip, left_take) + max(right_skip, right_take)
        return skip, take

    return max(dfs(root))
```

这里“是否偷父节点”会影响孩子可选状态，所以一个标量返回值不够；增加一维二元状态即可保留未来所需信息。

## 7. 状态压缩 DP

当元素数量很小（常见约 15 到 20），可以用二进制 `mask` 表示已选集合：第 `i` 位为 1 表示元素 `i` 已选。

- 状态数 `2ⁿ`。
- 加入元素：`mask | (1 << i)`。
- 判断已选：`mask & (1 << i)`。

状态压缩不是把指数问题变成多项式，而是用紧凑表示和缓存把重复排列合并为集合状态。

## 8. 代表题

- [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)
- [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)
- [72. Edit Distance](https://leetcode.com/problems/edit-distance/)
- [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)
- [516. Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/)
- [312. Burst Balloons](https://leetcode.com/problems/burst-balloons/)
- [337. House Robber III](https://leetcode.com/problems/house-robber-iii/)

## 9. 一句话选状态

- 需要知道“以谁结尾”才能继续接：状态带结尾位置。
- 比较两个序列：状态常是两个前缀长度。
- 两端不断向内：状态常是左右边界。
- 父选择约束孩子：每个树节点返回多种选择状态。
