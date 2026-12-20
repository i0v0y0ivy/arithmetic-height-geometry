# One theta series and the recovery of multiplication · 单变量反射与乘法恢复

**AHG-R09** · Michael Li · 2026-12-20 · [Archive · 原稿目录](README.md)

[Chinese manuscript · 中文研究稿，17 页](One-Theta.pdf) · [XeLaTeX](One-Theta.tex) · [Python checks · 复算程序](One-Theta-Checks.py)

Can the positions of nonzero coefficients identify a ring? This note constructs a series for which the answer is yes. The choice of series matters. Two rings in the opening example have isomorphic reductions modulo every positive integer and different multiplication over the integers.

只知道哪些系数非零，能认出一个环吗？本文为此构造了一条能反推乘法的级数。选用哪种计数很关键。开篇两个环在每个正整数模数下都同构，整体乘法却不同。

## 1. A test case · 局部相同，整体有别

For a positive definite integral symmetric matrix $B$, let $R(B)=\mathbb Z\oplus\mathbb Z^2\oplus\mathbb Z y$. The first summand acts by scalars. For $u,v\in\mathbb Z^2$, put $uv=(u^t Bv)y$ and $uy=y^2=0$. The two matrices on pages 2–3 are

$$
B_1=\begin{pmatrix}2&1\\1&12\end{pmatrix},\qquad
B_2=\begin{pmatrix}4&1\\1&6\end{pmatrix}.
$$

Both determinants equal 23. For $J$ the nilradical and $Y=\operatorname{Ann}(J)$, the minimum of $[Y:\mathbb Z u^2]$ over nonzero classes in $J/Y$ equals 2 for the first ring and 4 for the second. The script also checks the congruence maps for every modulus from 2 through 100. Page 2 proves the claim for all moduli.

在上述环中，第一项按整数标量作用，两向量相乘后落入 $\mathbb Z y$，且 $y$ 与幂零根基的乘积恒为零。两矩阵行列式都是 23。取幂零根基 $J$ 及其零化子 $Y$，对 $J/Y$ 的非零类计算平方生成子群的指数，最小值分别为 2 和 4。程序逐一检验模 2 至模 100 的同构，任意模数的证明在第 2 页。

## 2. Three ways to recover information · 三种反演各自恢复什么

| PDF pages · 页码 | Input · 输入 | Conclusion and scope · 结论与范围 |
|---|---|---|
| 4–8 | Nonzero indices in a constructed Dirichlet series · 特制级数的非零下标 | The isomorphism class of a nonzero commutative unital ring with a finite free additive group · 加法群有限自由的非零交换含幺环的同构类 |
| 10–11 | One complete good-prime factor for weighted pairs of invertible ideals · 可逆理想对加权计数的一个完整好素数因子 | Layer ranks, residue degrees and multiplicities. Different products between layers can give the same data. · 分层秩、剩余次数和重数。不同的层间乘法仍可能给出相同数据。 |
| 13–15 | A symmetric multiadditive reading with at least three slots, constructed from zero records · 从判零记录构造的至少三槽对称多加性读数 | Under the three conditions of Theorem 8, the projected readings recover multiplication and determinants even with additive torsion or infinite rank · 在定理八的三个条件下，方向投影可恢复乘法与行列式，允许加法挠元和无限秩。 |

For the construction on pages 4–7, write $Z_R(w)=\sum_{m\ge1}a_m m^{-w}$, $M=\min\{m:a_m>0\}$ and $N=n^2$, where $n$ is the additive rank. The completed function satisfies

$$
\Lambda_R(s)=(M/\pi)^{Ns}\Gamma(Ns)Z_R(Ns)=\Lambda_R(1-s).
$$

The prime base in the construction lets the exponent in the prime power $M$ determine $n$. The support up to $(2n+1)M$ then recovers the tables of minimum height. The construction uses all distinct minimizing tables. No efficient general method for finding them is claimed. The real-length version on page 9 and the countable family of tests on page 16 have different input requirements.

第 4–7 页的构造选用素数底数，首个非零下标 $M$ 的素数幂指数就能给出加法秩 $n$。再读到 $(2n+1)M$ 为止的非零下标，可恢复全部不同的最小高度乘法表。一般情形下如何高效求得这些表仍需研究。第 9 页的实数长度方案和第 16 页的可数测试方案各有额外的数据要求。

## 3. Reproduce the examples · 复算

From the repository root, use Python 3.10+ and SymPy 1.14.0, with assertions enabled. 在仓库根目录执行以下命令，保留 Python 的断言检查。

```sh
python -m pip install sympy==1.14.0
python archive/One-Theta-Checks.py
```

The rank-two test enumerates all 729 candidate tables of height at most one, selects four discriminants and gives only the set of nonzero indices to the decoder. The script checks equality of the recovered and original table sets for each discriminant.

秩二实验枚举高度至多一的 729 张候选乘法表，选取四种判别式，只把非零下标集合传给反演程序。程序逐组核对恢复前后的乘法表集合是否相等。

| Discriminant · 判别式 | Nonzero indices · 非零下标数 | Tables recovered · 恢复表数 |
|---:|---:|---:|
| 0 | 12,289 | 12 / 12 |
| 1 | 9,365 | 12 / 12 |
| −3 | 14,461 | 12 / 12 |
| 5 | 9,293 | 8 / 8 |

Here $M=1153^{28}$. Enumerating lattice points in a small ball avoids scanning all integers through $5M$. The last output line should be `All checks passed.`

本例 $M=1153^{28}$。程序枚举小球内的格点，避开逐项扫描到 $5M$ 的开销。全部检验通过时，最后一行为 `All checks passed.`

AI-assisted research draft, pending peer review. The calculations test finite examples. 研究稿经 AI 辅助整理，尚未经过同行评审，复算覆盖有限算例。 [Text · 论文 CC BY 4.0](../LICENSE-CONTENT.txt) · [Code · 程序 MIT](../LICENSE)
