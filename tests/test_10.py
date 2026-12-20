import unittest
from ahg.t10 import split_order


class ReflectionTests(unittest.TestCase):
    def test_three_branches(self):
        r = split_order(2, 3, 1)
        self.assertEqual(r["R"], (1,-3,3))
        self.assertEqual(r["dual"], (0,0,3,-6,4))
        self.assertFalse(r["self_reflecting"])
        self.assertEqual(r["G"],1)
        self.assertTrue(r["paired"])

    def test_degree_two(self):
        self.assertEqual(split_order(3,2,2)["R"],(1,-2,4,-6,9))

    def test_other_orders(self):
        for p,d,k in ((2,2,1),(3,2,2),(5,3,1),(2,4,2),(3,3,2)):
            a=split_order(p,d,k)
            self.assertTrue(a["paired"])
            self.assertEqual(a["self_reflecting"],d==2)
            self.assertEqual(a["dual"][0],int(d==2))
            self.assertEqual(a["G"],k*(d-2))

    def test_input(self):
        for args in ((4,3),(2,1),(2,3,0)):
            with self.assertRaises(ValueError):
                split_order(*args)
        with self.assertRaises(OverflowError):
            split_order(11,6)

