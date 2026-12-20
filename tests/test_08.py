import unittest
from sympy import eye, zeros, diag
from ahg.t08 import demo, pairing, ranks, sample_hankel


class TwoDirectionTests(unittest.TestCase):
    def test_six_and_four(self):
        self.assertEqual(demo(), (6, 4, 2))
        U, V = zeros(4), zeros(4)
        U[1, 0] = U[3, 2] = V[2, 0] = V[3, 1] = 1
        args = ((eye(4), U, V), (1, 0, 0, 0), (1, 0, 0, 1))
        self.assertEqual(sample_hankel(*args, (1,1,1), (2,1,2), 8).rank(), 6)
        self.assertEqual(sample_hankel(*args, (1,0,0), (2,0,0), 8).rank(), 2)
        self.assertEqual(pairing(*args, 2).rank(), 4)
        self.assertLess(pairing(*args, 1).rank(), 4)

    def test_sharp_cutoff(self):
        T = zeros(4)
        for j in range(3):
            T[j+1, j] = 1
        args = ((eye(4), T), (1,0,0,0), (0,0,0,1))
        self.assertEqual(ranks(*args), (8, 4, 3))
        self.assertLess(pairing(*args, 2).rank(), 4)
        self.assertEqual(ranks(args[0], (0,0,1,0), args[2]), (4, 2, 1))

    def test_several_blocks_and_zero(self):
        G = (eye(3), diag(0,1,9))
        self.assertEqual(ranks(G, (1,1,1), (1,1,1)), (6,3,2))
        self.assertEqual(ranks(G, (0,0,0), (1,1,1)), (0,0,None))
        self.assertEqual(ranks((eye(1),), (1,), (1,)), (2,1,0))

    def test_reject_bad_reading_or_matrices(self):
        with self.assertRaises(ValueError):
            ranks((eye(2),diag(1,2)), (1,1), (0,1))
        with self.assertRaises(ValueError):
            ranks((eye(2),diag(1,2),[[0,1],[0,0]]), (1,1), (1,1))
        with self.assertRaises(ValueError):
            ranks((eye(2),diag(1,2)), (1.,1), (1,1))
