# 回溯：系统枚举选择树

## 1. 回溯是什么

回溯（backtracking）是带“做选择 → 递归探索 → 撤销选择”的深度优先搜索。它适合列出组合、排列、切分或满足约束的所有方案。

把过程想成一棵选择树：

- 节点：当前部分答案和剩余选择。
- 边：做一个新选择。
- 叶子：完整答案或无效路径。

## 2. 通用模板

```python
answers = []
path = []

def backtrack(state):
    if is_complete(state):
        answers.append(path.copy())
        return

    for choice in available_choices(state):
        if not is_valid(choice, state):
            continue

        apply(choice, state)
        path.append(choice)

        backtrack(state)

        path.pop()
        undo(choice, state)
```

撤销是为了让同一层的下一个分支从相同父状态出发。

## 3. 子集：每个元素选或不选

```python
def subsets(nums: list[int]) -> list[list[int]]:
    answers: list[list[int]] = []
    path: list[int] = []

    def dfs(start: int) -> None:
        answers.append(path.copy())
        for index in range(start, len(nums)):
            path.append(nums[index])
            dfs(index + 1)
            path.pop()

    dfs(0)
    return answers
```

这里每个节点本身都是一个合法子集，所以进入 DFS 就保存答案。`start` 保证只向后选择，既不会重复使用元素，也不会生成顺序不同但集合相同的重复答案。

时间通常写 `O(n · 2ⁿ)`：共有 `2ⁿ` 个子集，复制一个答案最多花 `O(n)`。

## 4. 排列：使用 used 数组

```python
def permutations(nums: list[int]) -> list[list[int]]:
    answers: list[list[int]] = []
    path: list[int] = []
    used = [False] * len(nums)

    def dfs() -> None:
        if len(path) == len(nums):
            answers.append(path.copy())
            return

        for index, value in enumerate(nums):
            if used[index]:
                continue
            used[index] = True
            path.append(value)
            dfs()
            path.pop()
            used[index] = False

    dfs()
    return answers
```

子集用 `start`，因为顺序不重要；排列用 `used`，因为每个位置都能选择尚未使用的任意元素。

## 5. 组合总和：剪枝

**剪枝（pruning）** 是在能确定某分支不可能产生答案时提前停止。

若候选正数已排序，当前和超过目标，继续加入只会更大，可立刻返回或 break。剪枝必须有正确性依据；不能只因为“看起来希望不大”就丢弃分支。

## 6. 重复元素去重

先排序，在同一递归层跳过相同选择：

```python
if index > start and nums[index] == nums[index - 1]:
    continue
```

这里必须是“同层去重”。前一层选过相同值并不代表当前层不能再次选，具体取决于题意。

## 7. 回溯与 DFS、DP 的关系

- DFS 是遍历方式；回溯是 DFS 中显式维护并撤销候选解状态。
- 纯回溯常枚举全部方案，最坏复杂度通常指数级。
- 如果状态重复且只求最优值或数量，可以 memo，转成 top-down DP。
- 如果只需找到一个解，找到后可以短路返回。

## 8. 常见错误

- 保存 `path` 时不复制。
- `path.pop()` 或状态恢复缺失。
- `start`、`index + 1`、`index` 使用错误，导致重复使用或漏选。
- 去重条件跨层生效，错误剪掉合法答案。
- 在遍历过程中修改可选集合，导致迭代行为异常。

## 9. 代表题

- [78. Subsets](https://leetcode.com/problems/subsets/)
- [46. Permutations](https://leetcode.com/problems/permutations/)
- [39. Combination Sum](https://leetcode.com/problems/combination-sum/)
- [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/)
- [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/)
- [79. Word Search](https://leetcode.com/problems/word-search/)
- [51. N-Queens](https://leetcode.com/problems/n-queens/)

## 10. 面试讲法

> 我把问题看成一棵选择树。`path` 保存当前部分解，`start/used` 限制剩余选择。每次做选择后递归，返回时撤销，因此同层分支互不污染。终止时复制路径。最坏需要枚举……个状态，剪枝条件……是安全的，因为……。
