import unittest
from math import inf

from route import shortest_path


class RouteTests(unittest.TestCase):
    def test_indirect(self):
        edges = [(1, 2, 7), (1, 3, 2), (3, 2, 1), (2, 4, 3)]
        self.assertEqual(shortest_path(4, edges, 1, 4), (6, [1, 3, 2, 4]))

    def test_direction(self):
        self.assertEqual(shortest_path(2, [(1, 2, 1)], 2, 1), (inf, []))

    def test_identity(self):
        self.assertEqual(shortest_path(1, [], 1, 1), (0, [1]))

    def test_parallel_edges(self):
        self.assertEqual(shortest_path(2, [(1, 2, 0), (1, 2, 5)], 1, 2), (0, [1, 2]))

    def test_invalid_edges(self):
        for edge in [(0, 1, 0), (1, 2, -1), (1, 3, 2)]:
            with self.assertRaises(ValueError):
                shortest_path(2, [edge], 1, 2)
