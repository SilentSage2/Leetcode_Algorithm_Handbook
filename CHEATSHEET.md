# LeetCode 算法一页速查表

这页用于复习，不用于第一次学习。每个模板都必须能解释不变量或状态语义。

## 题目信号 → 候选工具

| 信号 | 优先考虑 | 核心检查 |
|---|---|---|
| 查存在、次数、补数 | 哈希表 | 查询与写入先后顺序 |
| 有序数组两端排除 | 双指针 | 移动一端为何安全 |
| 连续区间、边界单调 | 滑动窗口 | 扩张/收缩是否单调 |
| 多次区间和 | 前缀和 | `prefix[i]` 是否含 `i` |
| 多次区间增量，最终查询 | 差分 | 右端撤销位置 |
| 单调真假分界 | 二分 | 区间定义与第一个 True |
| 最近加入先处理 | 栈 | 保存值还是下标 |
| 最早加入先处理 | 队列/BFS | 入队时标记 visited |
| 反复取极值 / Top K | 堆 | 堆大小和堆顶含义 |
| 枚举组合/排列 | 回溯 | 选择、递归、撤销、去重 |
| 重复子问题 + 最优/计数 | DP | 状态、转移、初值、顺序、答案 |
| 无权最短步数 | BFS | 按层扩张 |
| 非负权最短路 | Dijkstra | 旧堆条目、禁止负权 |
| 依赖顺序 | 拓扑排序 | 入度、是否有环 |
| 动态连通性 | 并查集 | 路径压缩、按秩合并 |
| 下一个更大/更小 | 单调栈 | 谁等待答案、何时出栈 |
| 窗口最大/最小 | 单调队列 | 过期下标、支配关系 |
| 前缀词典 | Trie | 前缀存在与完整单词区分 |

## 双指针

```python
left, right = 0, len(nums) - 1
while left < right:
    if found(nums[left], nums[right]):
        return left, right
    if should_increase_left():
        left += 1
    else:
        right -= 1
```

## 滑动窗口

```python
left = 0
for right, value in enumerate(items):
    add(value)
    while invalid():
        remove(items[left])
        left += 1
    update_answer(left, right)
```

## Lower bound

```python
left, right = 0, len(nums)
while left < right:
    middle = left + (right - left) // 2
    if nums[middle] < target:
        left = middle + 1
    else:
        right = middle
return left
```

## 回溯

```python
def dfs(state):
    if complete(state):
        answers.append(path.copy())
        return
    for choice in choices(state):
        if invalid(choice):
            continue
        apply(choice)
        path.append(choice)
        dfs(state)
        path.pop()
        undo(choice)
```

## BFS

```python
queue = deque([start])
visited = {start}
while queue:
    node = queue.popleft()
    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)
```

## Top-down DP

```python
@lru_cache(maxsize=None)
def solve(state):
    if base_case(state):
        return base_value
    return combine(solve(next_state) for next_state in transitions(state))
```

## Bottom-up DP

```python
dp = initialize_base_states()
for state in dependency_order:
    dp[state] = combine(dp[previous] for previous in dependencies(state))
return dp[target]
```

## 0/1 与完全背包

```python
# 0/1：容量倒序，每个物品一次
for value in nums:
    for capacity in range(target, value - 1, -1):
        update(capacity, value)

# 完全：容量正序，物品可重复
for value in nums:
    for capacity in range(value, target + 1):
        update(capacity, value)
```

## DFS 三问

1. 函数参数表示什么？
2. 返回值表示什么？
3. 当前节点在递归前还是递归后处理？

## DP 五问

1. 状态用一句话如何定义？
2. 最后一个选择是什么？
3. 初值为什么符合语义？
4. 依赖决定什么计算顺序？
5. 最终答案在哪个状态？

## 复杂度常用结论

- 排序：`O(n log n)`。
- 哈希查询：平均 `O(1)`。
- 堆 push/pop：`O(log n)`。
- 树/图完整遍历：`O(V + E)`，树可写 `O(n)`。
- 二分：`O(log n)` 次判断；答案二分还要乘一次判断成本。
- 回溯：通常指数或阶乘级，要计入答案复制成本。
- 递归空间：必须计算调用栈深度。

## 最后检查

- 空输入、单元素、无解、重复元素。
- 下标与长度是否混用。
- 闭区间与半开区间是否统一。
- 保存路径是否复制。
- visited 是否在正确时机标记。
- 不可达 DP 状态是否被 0 误伤。
- 空间压缩是否覆盖了尚需读取的旧状态。
