"""图算法与并查集参考实现。"""

from __future__ import annotations

import heapq
from collections import deque
from typing import Dict, Iterable, List, Mapping, Sequence, Tuple


def shortest_unweighted(
    start: int, adjacency: Mapping[int, Iterable[int]]
) -> Dict[int, int]:
    """使用 BFS 返回 start 到所有可达节点的最少边数。"""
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


def topological_sort(
    num_nodes: int, edges: Iterable[Tuple[int, int]]
) -> List[int]:
    """使用 Kahn 算法返回拓扑序；存在环时返回空列表。"""
    if num_nodes < 0:
        raise ValueError("num_nodes must be non-negative")

    adjacency = [[] for _ in range(num_nodes)]
    indegree = [0] * num_nodes

    for source, target in edges:
        if not 0 <= source < num_nodes or not 0 <= target < num_nodes:
            raise ValueError("edge endpoint is outside the graph")
        adjacency[source].append(target)
        indegree[target] += 1

    queue = deque(node for node in range(num_nodes) if indegree[node] == 0)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in adjacency[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == num_nodes else []


def dijkstra(
    num_nodes: int,
    adjacency: Sequence[Iterable[Tuple[int, float]]],
    start: int,
) -> List[float]:
    """返回非负权有向图中 start 到每个节点的最短距离。"""
    if num_nodes < 0 or len(adjacency) != num_nodes:
        raise ValueError("adjacency length must equal num_nodes")
    if not 0 <= start < num_nodes:
        raise ValueError("start is outside the graph")

    normalized = []
    for neighbors in adjacency:
        row = []
        for neighbor, weight in neighbors:
            if not 0 <= neighbor < num_nodes:
                raise ValueError("edge endpoint is outside the graph")
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            row.append((neighbor, weight))
        normalized.append(row)

    distance = [float("inf")] * num_nodes
    distance[start] = 0
    heap = [(0.0, start)]

    while heap:
        current_distance, node = heapq.heappop(heap)
        if current_distance != distance[node]:
            continue

        for neighbor, weight in normalized[node]:
            candidate = current_distance + weight
            if candidate < distance[neighbor]:
                distance[neighbor] = candidate
                heapq.heappush(heap, (candidate, neighbor))
    return distance


class UnionFind:
    """带路径压缩和按秩合并的并查集。"""

    def __init__(self, size: int):
        if size < 0:
            raise ValueError("size must be non-negative")
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def _validate(self, node: int) -> None:
        if not 0 <= node < len(self.parent):
            raise IndexError("node is outside the union-find")

    def find(self, node: int) -> int:
        self._validate(node)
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

    def connected(self, first: int, second: int) -> bool:
        return self.find(first) == self.find(second)
