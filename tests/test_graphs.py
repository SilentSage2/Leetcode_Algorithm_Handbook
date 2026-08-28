import unittest

from algorithms.graphs import (
    UnionFind,
    dijkstra,
    shortest_unweighted,
    topological_sort,
)


class GraphTests(unittest.TestCase):
    def test_unweighted_shortest_paths(self):
        graph = {0: [1, 2], 1: [3], 2: [3], 3: [], 4: []}
        self.assertEqual(shortest_unweighted(0, graph), {0: 0, 1: 1, 2: 1, 3: 2})

    def test_topological_sort_respects_every_edge(self):
        edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
        order = topological_sort(4, edges)
        position = {node: index for index, node in enumerate(order)}
        self.assertEqual(len(order), 4)
        for source, target in edges:
            self.assertLess(position[source], position[target])

    def test_topological_sort_detects_cycle(self):
        self.assertEqual(topological_sort(2, [(0, 1), (1, 0)]), [])
        with self.assertRaises(ValueError):
            topological_sort(2, [(0, 2)])

    def test_dijkstra(self):
        graph = [
            [(1, 4), (2, 1)],
            [(3, 1)],
            [(1, 2), (3, 5)],
            [],
            [],
        ]
        self.assertEqual(dijkstra(5, graph, 0), [0, 3, 1, 4, float("inf")])

    def test_dijkstra_rejects_negative_weights(self):
        with self.assertRaises(ValueError):
            dijkstra(2, [[(1, -1)], []], 0)

    def test_union_find(self):
        sets = UnionFind(5)
        self.assertTrue(sets.union(0, 1))
        self.assertTrue(sets.union(1, 2))
        self.assertFalse(sets.union(0, 2))
        self.assertTrue(sets.connected(0, 2))
        self.assertFalse(sets.connected(0, 4))
        self.assertEqual(sets.components, 3)
        with self.assertRaises(IndexError):
            sets.find(5)


if __name__ == "__main__":
    unittest.main()
