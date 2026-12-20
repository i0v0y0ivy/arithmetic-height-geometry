"""Four deterministic 100-label fixtures, with a full-table equality certificate.

Run 'python3 -B hundred.py' from this directory with assertions enabled.
The hidden permutation is fixed so the point-query totals are reproducible.
No fixture, matrix or ordering is passed to the learner.
"""
from itertools import combinations, product
from math import comb, factorial

from audit import calc
from normalized import recover_both
from recover import recover


ORDER = (
    65, 11, 41, 58, 28, 95, 55, 82, 54, 26, 60, 47, 19, 15, 76, 34, 91, 42, 81, 53,
    25, 80, 27, 66, 35, 51, 37, 52, 75, 14, 93, 88, 59, 39, 18, 48, 99, 83, 20, 8,
    7, 44, 94, 92, 90, 36, 5, 98, 74, 86, 62, 56, 24, 3, 49, 68, 57, 9, 45, 43,
    67, 97, 1, 64, 87, 2, 84, 17, 85, 77, 79, 16, 32, 10, 63, 22, 30, 33, 71, 61,
    23, 31, 40, 6, 70, 21, 89, 4, 100, 46, 73, 29, 96, 72, 50, 38, 13, 69, 12, 78,
)


def fixture(name):
    """Return a hidden order and row-major rational on-state matrices."""
    assert sorted(ORDER) == list(range(1, 101))
    if name == "old":
        return ORDER, {i: (1, i, i, 0) for i in ORDER}
    U, D, R, I = (1, 1, 0, 1), (1, 0, 0, 2), (1, 0, 1, 1), (1, 0, 0, 1)
    interior = {
        "two": [D]*49 + [U]*49,
        "passive": [I]*49 + [U]*49,
        "many": [D]*3 + [U, D]*45 + [U] + [D]*4,
    }[name]
    return ORDER, dict(zip(ORDER, [U, *interior, R], strict=True))


def multiply(A, B):
    columns = list(zip(*B))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in A]


def matrix(t):
    a, b, c, d = t
    return [[a, b], [c, d]]


def block_product(order, on, active):
    state = [[1, 0], [0, 1]]
    for label in order:
        if label in active:
            state = multiply(state, matrix(on[label]))
    return state


def squared_error(order, on, model, name):
    """Sum (f(S) - model(S))**2 over all 2**100 inputs by exact contraction."""
    candidate = model["order"]
    assert sorted(order) == sorted(candidate)
    if name == "old":
        reverse = set(order[:2]) != set(candidate[:2])
        sizes = [2] + [1]*96 + [2]
    else:
        reverse = order[-1] == candidate[0]
        sizes = [1]*100
    if reverse:
        order = order[::-1]
        on = {i: (a, c, b, d) for i, (a, b, c, d) in on.items()}
    if name != "old":
        # Move only factors whose commutativity has been checked directly.
        position = {label: i for i, label in enumerate(candidate)}
        for i, j in combinations(order, 2):
            if position[i] > position[j]:
                A, B = matrix(on[i]), matrix(on[j])
                assert multiply(A, B) == multiply(B, A)
        order = candidate
    # Accumulate the sum of outer products of paired prefix rows.
    row = [[1, 0, model["scale"], 0]]
    gram = multiply(zip(*row), row)
    j = 0
    for size in sizes:
        left = order[j:j+size]
        right = candidate[j:j+size]
        assert sorted(left) == sorted(right)
        j += size
        total = [[0]*4 for _ in range(4)]
        for bits in product((0, 1), repeat=size):
            active = {label for label, bit in zip(left, bits) if bit}
            A = block_product(left, on, active)
            B = block_product(right, model["on"], active)
            direct = [r + [0, 0] for r in A] + [[0, 0] + r for r in B]
            step = multiply(zip(*direct), multiply(gram, direct))
            total = [[x+y for x, y in zip(u, v)] for u, v in zip(total, step)]
        gram = total
    assert j == 100
    sign = [[1], [0], [-1], [0]]
    return multiply(zip(*sign), multiply(gram, sign))[0][0]


def verify():
    f = factorial
    # Expected query totals refer to the deterministic scan in recover.py.
    expected = {
        "old": (17673, 8, 8, "8", "8"),
        "two": (8541, 2*f(50)**2, 2*f(49)**2, "2*(50!)^2", "2*(49!)^2"),
        "passive": (14655, f(100), 2*f(100)//51, "100!", "2*100!/51"),
        "many": (9821, 5760, 288, "5760", "288"),
    }
    print("100 labels | queries | width | ordinary | identity-off | squared error")
    for name, (queries, n_opt, n_identity, s_opt, s_identity) in expected.items():
        order, on = fixture(name)
        calls = []

        def ask(active):
            assert tuple(sorted(set(active))) == active and len(active) <= 3
            calls.append(active)
            return calc(order, on, active)

        model = recover_both(100, ask)
        assert model["width"] == 2
        assert model["count"] == n_opt and model["N_I"] == n_identity
        assert model["queries"] == len(set(calls)) == len(calls) == queries
        assert queries <= 1 + 100 + comb(100, 2) + comb(100, 3) - comb(94, 3)
        previous = calls[:]
        calls.clear()
        ordinary = recover(100, ask)
        assert previous == calls and ordinary.items() <= model.items()
        err = squared_error(order, on, model, name)
        assert err == 0
        print(f"{name} | {queries} | 2 | {s_opt} | {s_identity} | {err}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    verify()
