import unittest

import sympy as sp

from ahg.t09 import layer_from_matrices, recover_degrees


class LayerTests(unittest.TestCase):
    def test_newton(self):
        self.assertEqual(recover_degrees([5, 9, 17, 33, 65]), {1: 1, 2: 2})
        self.assertEqual(recover_degrees([0, 0]), {})
        self.assertEqual(recover_degrees([4, 16, 64, 256]), {4: 1})
        for bad in ([], [3, 9], [0, 1], [2, 4, 9], [2, 3], [2, 6], [1.0]):
            with self.assertRaises(ValueError):
                recover_degrees(bad)

    def test_embedded_point(self):
        # A=Q[x,y]/(x^3,xy), F_0 has basis x,x^2. Top generic point x=0,y=t.
        x = sp.Matrix([[0, 0], [1, 0]])
        bottom = layer_from_matrices([x, sp.zeros(2)])
        self.assertEqual(bottom.grouped_degrees(), {2: 1})
        self.assertEqual(bottom.trace(3), 8)
        self.assertEqual(bottom.trace(2, (1, 0)), 0)
        t = sp.Symbol("t")
        top = layer_from_matrices([sp.zeros(1), sp.Matrix([[t]])])
        self.assertEqual(top.trace(3, (0, 2)), t**2)
        self.assertEqual(top.grouped_degrees(), {1: 1})

    def test_marked_trace(self):
        # Two copies of Q(sqrt(2)), plus a rational point at x=1.
        A = sp.Matrix([[0, 2], [1, 0]])
        layer = layer_from_matrices([sp.diag(A, A, 1)])
        self.assertEqual(layer.weight.rows, 3)
        self.assertEqual(layer.grouped_degrees(), {1: 1, 2: 2})
        self.assertEqual(layer.trace(4, (1,)), 1)
        self.assertEqual(layer.trace(4, (2,)), 65)
        self.assertEqual(layer.trace(4), 33)

    def test_equal_lengths(self):
        first = layer_from_matrices([sp.diag(1, 2)])
        second = layer_from_matrices([sp.Matrix([[0, 2], [1, 0]])])
        self.assertEqual(first.grouped_degrees(), second.grouped_degrees())
        self.assertEqual(first.trace(2, (1,)), 3)
        self.assertEqual(second.trace(2, (1,)), 0)

    def test_checks(self):
        self.assertEqual(layer_from_matrices([sp.zeros(0)]).grouped_degrees(), {})
        for mats in ([], [sp.diag(1, 2), sp.ones(2)], [sp.diag(1.5)],
                     [sp.diag(sp.sqrt(2))], [sp.ones(1, 2)]):
            with self.assertRaises(ValueError):
                layer_from_matrices(mats)


if __name__ == "__main__":
    unittest.main()
