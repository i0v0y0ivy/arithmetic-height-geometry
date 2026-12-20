"""Executable examples, one per theorem."""
from sympy import symbols, eye
from ahg import t01, t02, t03, t04, t05, t06, t07, t08, t09, t10


def example(number):
    x, y, z = symbols("x y z")
    if number == 1:
        a = t01.demo()
        return {"readings": a.readings.tolist(),
                "product": a.multiply((1, 2, 3), (4, 5, 6))}
    if number == 2:
        f = x*y*(x+y)
        return {"threshold": t02.threshold(f),
                "packings": {str(p): t02.packing(f,p) for p in (2,3,5)},
                "nonsplit": str(t02.threshold(x*z-y**2))}
    if number == 3:
        a, b = t03.recover(3,t03.cubic), t03.recover(3,t03.boundary)
        return {"samples_each":a["samples"], "field_rank":a["rank"],
                "boundary_rank":b["rank"],
                "theta_action":a["left"][1].tolist(),
                "theta_cubed_equals_two": a["left"][1]**3==2*eye(3)}
    if number == 4:
        return {"xy":t04.split4(x*y,(x,y),(1,1)).blocks,
                "xy(x+y)": t04.split4(x*y*(x+y),(x,y),(1,1)).blocks}
    if number == 5:
        return t05.split(2,[0,1,1,2,1,1],3)
    if number == 6:
        ops = [[["3/2"]]]
        return {"count":t06.count_sums(ops,2),
                "layer_index":t06.layer_index(ops,2),
                "exp_nh":t06.triangular_height_power(ops)}
    if number == 7:
        u,v,w,q = (1,0),(0,1),(1,1),(1,-1)
        return {"preserving_dimension":len(t07.preservers([[u],[v],[w]])),
                "form":str(t07.recover_form(u, [(u,v),(w,q)]).as_expr())}
    if number == 8:
        return t08.demo()._asdict()
    if number == 9:
        return t09.recover_degrees([5,9,17,33,65])
    if number == 10:
        return t10.split_order(2,3,1)
    raise ValueError("Select a number from 1 to 10")
