import unittest
from itertools import product

from ahg.t06 import count_sums, denominator, layer_index, triangular_height_power


class HeightCounting(unittest.TestCase):
    def test_rational_example(self):
        ops = [[["3/2"]]]
        self.assertEqual(denominator(ops), 2)
        self.assertEqual(triangular_height_power(ops), 3)
        self.assertEqual([layer_index(ops, k) for k in range(1, 5)], [2]*4)
        direct = {4*a + 6*b + 9*c for a, b, c in product(range(-9, 10), repeat=3)
                  if abs(a)+abs(b)+abs(c) <= 9}
        self.assertEqual(len(direct), 155)
        self.assertEqual(count_sums(ops, 2), len(direct))

    def test_nilpotent_stabilization(self):
        ops = [[[0, "1/2"], [0, 0]]]
        self.assertEqual(denominator(ops), 1)
        self.assertEqual(triangular_height_power(ops), 1)
        self.assertEqual([layer_index(ops, k) for k in (1, 2, 3)], [2, 1, 1])
        self.assertEqual(count_sums(ops, 1, 1), 7)

    def test_two_operators(self):
        ops = [[["1/2", 0], [0, "3/5"]], [[3, 0], [0, "1/7"]]]
        self.assertEqual(denominator(ops), 70)
        self.assertEqual(layer_index(ops, 2), 70)
        self.assertEqual(triangular_height_power(ops), 210)
        self.assertEqual(count_sums(ops, 0), 5)
        self.assertEqual(count_sums(ops, 2, 0), 1)
        self.assertEqual(count_sums([[[1]], [[1]]], 1), 17)

    def test_nonsplit(self):
        ops = [[[0, "1/2"], [1, 0]]]
        self.assertEqual(denominator(ops), 2)
        self.assertEqual(layer_index(ops, 3), 2)
        with self.assertRaises(ValueError):
            triangular_height_power(ops)

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            denominator([[[0, 1], [0, 0]], [[1, 0], [0, 0]]])
        with self.assertRaises(ValueError):
            layer_index([[[1.5]]], 1)
        with self.assertRaises(ValueError):
            layer_index([[[2]]], 0)
        with self.assertRaises(OverflowError):
            count_sums([[[2]]], 2, max_states=64)
