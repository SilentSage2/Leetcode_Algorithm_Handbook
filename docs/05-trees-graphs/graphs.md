# 图：BFS、DFS、拓扑排序与最短路

## 1. 图是什么

图由顶点（vertices）和边（edges）组成：

- 有向/无向；
- 有权/无权；
- 可能连通，也可能有多个连通分量；
- 可能有环。

树是无环连通图的一种特殊形式。图没有天然根节点，因此必须显式防止重复访问。

## 2. 图的表示

### 邻接表

```python
adjacency = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1],
}
```

空间 `O(V + E)`，遍历所有邻居高效，是算法题最常见表示。

### 邻接矩阵

`matrix[u][v]` 表示是否有边或边权。空间 `O(V²)`；顶点少且图很稠密时适合。

## 3. DFS：深入一个分支

```python
def dfs_graph(start: int, adjacency: dict[int, list[int]]) -> set[int]:
    visited: set[int] = set()

    def dfs(node: int) -> None:
        if node in visited:
            return
        visited.add(node)
        for neighbor in adjacency.get(node, []):
            dfs(neighbor)

    dfs(start)
    return visited
```

适合：连通分量、环检测、路径存在性、拓扑 DFS、网格区域。

## 4. BFS：逐层扩张

无权图中，BFS 第一次到达节点时走过的边数最少。

```python
from collections import deque

def shortest_unweighted(
    start: int, adjacency: dict[int, list[int]]
) -> dict[int, int]:
    distance = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in adjacency.get(node, []):
            if neighbor in distance:
                continue
            distance[neighbor] = distance[node] + 1
            queue.append(neighbor)
    return distance
```

在**入队时**标记访问，避免同一节点被多个父节点重复入队。

- 时间 `O(V + E)`；
- 空间 `O(V)`。

## 5. 网格也是图

每个格子是节点，上下左右合法移动是边。常见方向数组：

```python
directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
```

岛屿数量：扫描所有格子，每遇到未访问陆地就启动一次 DFS/BFS，并将整个连通块标记；启动次数就是岛屿数。

## 6. 环检测

### 无向图

DFS 时忽略通向父节点的反向边。如果访问到已访问且不是父节点的邻居，则有环。

### 有向图

需要三种颜色：

- 0：未访问；
- 1：当前递归路径中；
- 2：已经完全处理。

遇到颜色 1 的节点表示回边，即有环。只用一个 visited 集合无法区分“当前路径”与“早已完成的其他分支”。

## 7. 拓扑排序：处理依赖关系

有向无环图（DAG）可以排出顺序，使每条边 `u → v` 中 `u` 在 `v` 前。

Kahn 算法：

1. 统计每个节点入度。
2. 把入度 0 的节点入队。
3. 弹出节点，相当于删除它的出边；邻居入度减 1。
4. 新变为 0 的邻居入队。
5. 若最终处理节点数小于总数，图中有环。

```python
from collections import deque

def topological_sort(
    num_nodes: int, edges: list[tuple[int, int]]
) -> list[int]:
    adjacency = [[] for _ in range(num_nodes)]
    indegree = [0] * num_nodes

    for source, target in edges:
        adjacency[source].append(target)
        indegree[target] += 1

    queue = deque(node for node in range(num_nodes) if indegree[node] == 0)
    order: list[int] = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adjacency[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == num_nodes else []
```

## 8. Dijkstra：非负权最短路

BFS 只适合每条边代价相同。边权非负时，用 Dijkstra：

1. `distance[start]=0`，其余无穷大。
2. 最小堆每次取当前距离最小的未确定节点。
3. 用该节点尝试松弛邻边。
4. 堆中可能有旧条目；弹出距离若不等于当前最优值就跳过。

```python
import heapq

def dijkstra(
    num_nodes: int,
    adjacency: list[list[tuple[int, int]]],
    start: int,
) -> list[float]:
    distance = [float("inf")] * num_nodes
    distance[start] = 0
    heap = [(0, start)]

    while heap:
        current_distance, node = heapq.heappop(heap)
        if current_distance != distance[node]:
            continue

        for neighbor, weight in adjacency[node]:
            candidate = current_distance + weight
            if candidate < distance[neighbor]:
                distance[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))
    return distance
```

使用二叉堆时复杂度常写 `O((V + E) log V)`。Dijkstra 不允许负权边；有负权应考虑 Bellman-Ford 等算法。

## 9. 算法选择

| 问题 | 首选 |
|---|---|
| 连通性、区域、任意路径 | DFS 或 BFS |
| 无权图最短步数 | BFS |
| 非负权图最短距离 | Dijkstra |
| 课程/任务依赖顺序 | 拓扑排序 |
| 动态合并集合并查询连通 | 并查集 |
| 所有顶点对最短路且顶点少 | Floyd-Warshall |

## 10. 代表题

- [200. Number of Islands](https://leetcode.com/problems/number-of-islands/)
- [133. Clone Graph](https://leetcode.com/problems/clone-graph/)
- [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
- [207. Course Schedule](https://leetcode.com/problems/course-schedule/)
- [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)
- [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/)
- [127. Word Ladder](https://leetcode.com/problems/word-ladder/)

## 11. 图题检查表

1. 有向还是无向？建边方向是否正确？
2. 有权还是无权？最短路算法是否匹配？
3. 图可能不连通吗？是否要遍历所有起点？
4. visited 何时标记？
5. 节点数量和边数量分别是多少？复杂度用 `V`、`E` 表达。
