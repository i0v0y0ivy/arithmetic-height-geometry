"""Cross-check the two appendices and the proof index on exact examples."""
from math import inf
from importlib.resources import files
import json
import unittest
import sympy as sp

from ahg import t02, t03, t06


class Connections(unittest.TestCase):
    def test_cubic_thresholds(self):
        for F, b, r in ((t03.cubic, 3, 3), (t03.boundary, inf, 6)):
            a = t03.recover(3, F)
            self.assertEqual(a["samples"], 28)
            self.assertEqual(sp.expand(a["form"]-F(a["variables"])), 0)
            self.assertEqual(t02.threshold(a["form"]), b)
            self.assertEqual(t02.log_rank(a["form"], 2), r)
            self.assertEqual(a["rank"], r)

    def test_same_ordinary_height_data(self):
        # Operators for the coordinate basis in Q[t]/(t^4) and
        # Q[u,v]/(u^2,v^2) respectively.
        t = sp.zeros(4)
        t[1,0] = t[2,1] = t[3,2] = 1
        u, v = sp.zeros(4), sp.zeros(4)
        u[1,0] = u[3,2] = v[2,0] = v[3,1] = 1
        a, b, c, d, z = sp.symbols("a b c d z")
        for A, B, C in ((t, t**2, t**3), (u, v, u*v)):
            M = a*sp.eye(4)+b*A+c*B+d*C
            self.assertEqual(sp.expand(M.charpoly(z).as_expr()-(z-a)**4), 0)
            self.assertEqual(t06.denominator([A.tolist(),B.tolist(),C.tolist()]), 1)

    def test_marked_separation(self):
        z = sp.Symbol("T")
        tag = sp.zeros(4)
        tag[0,0] = tag[0,3] = 1
        t = sp.zeros(4)
        t[1,0] = t[2,1] = t[3,2] = 1
        u = sp.zeros(4)
        u[1,0] = u[3,2] = 1
        self.assertEqual((t+tag).charpoly(z).as_expr(),z**4-z**3-1)
        self.assertEqual((u+tag).charpoly(z).as_expr(),z**4-z**3)

    def test_bilingual_index(self):
        base = files("ahg")
        records = json.loads((base/"theorems.json").read_text(encoding="utf-8"))["records"]
        self.assertEqual([x["id"] for x in records], [f"AHG-{i:02d}" for i in range(1,11)])
        for x in records:
            self.assertTrue((base/x["source"]).is_file())
            self.assertTrue((base/(x["module"].removeprefix("ahg.")+".py")).is_file())
            for lang in ("zh","en"):
                for field in ("title","statement_tex","proof_tex","scope_tex"):
                    self.assertTrue(x[lang][field].strip())

    def test_programmatic_access(self):
        from ahg import theorem, example
        self.assertEqual(theorem(3)["zh"], theorem("AHG-03", "zh"))
        self.assertIn("rank", theorem("03", "en")["title"])
        self.assertEqual(example("AHG-09"), {1:1,2:2})
        for arg in [0, True, 11, "AHG-00", 1.2]:
            with self.assertRaises(ValueError):
                theorem(arg)
        with self.assertRaises(ValueError):
            theorem(1, "test")

    def test_totally_real_bridge(self):
        from ahg import t04
        x, y = sp.symbols("x y")
        Q = (x*x - 2*y*y)**2
        field = t03.recover(2, lambda v: (v[0]**2-2*v[1]**2)**2)
        split = t04.split4(Q, (x,y), (1,0))
        self.assertEqual(field["samples"], 5)
        self.assertEqual(split.B, sp.diag(4,8))
        self.assertEqual(split.D, sp.zeros(2))
        self.assertEqual(split.operator((0,1)), field["left"][1])
        self.assertEqual(split.operator((0,1))**2, 2*sp.eye(2))
