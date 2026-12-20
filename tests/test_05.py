import unittest

from ahg.t05 import split


class DiagonalTests(unittest.TestCase):
    def test_all_seven_positive(self):
        r = split(2, [0, 1, 1, 2, 1, 1], 3)
        self.assertEqual(r['terms'], (5, 6, 10, 2, 12, 2, 4))
        self.assertEqual((r['stable'], r['disc_valuation']), (41, 23))
        self.assertEqual(r['layers'], (28, 39, 41))
        self.assertEqual(r['hilbert'], (1, 4, 1))
        self.assertEqual(r['jordan'], (4, 2))

    def test_tame_and_wild_normal_orders(self):
        self.assertEqual(split(3, [0, 0], 3)['layers'], (1, 1, 1))
        self.assertEqual(split(2, [0, 0], 2)['terms'], (1, 2, 0, 0, 0, 0, 0))
        self.assertEqual(split(3, [0, 0, 0], 2)['layers'], (5, 5))

    def test_change_characteristic(self):
        r = split(3, [0, 1, 1, 2, 1], 9)
        self.assertEqual(r['terms'], (4, 0, 9, 1, 6, 0, 4))
        self.assertEqual(r['layers'][-1], 24)
        self.assertEqual(r['jordan'], (3, 1, 1))

    def test_reject_invalid_lattices(self):
        for p, levels in [(1, [0, 0]), (2, [0, 1, 4]), (3, [0, 2, 1]),
                          (2, [0, 0.5]), (4, [0, 1]), (2, [0])]:
            with self.assertRaises(ValueError):
                split(p, levels)
