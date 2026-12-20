# Moments, divisibility and reciprocal π · 幂和、整除与圆周率

Michael Li · 2026-12-20 · [Manuscripts / 原稿目录](README.md)

How many measurements identify an unknown multiset? The answer depends on what the observations preserve. The first example uses the same six values in two observation models. The second asks when different points produce a spurious polynomial factor. The third uses the extra structure of a Jacobi orbit to compute a reciprocal-π series.

要恢复一个未知多重集，需要测到几阶？下面用同一组六个数比较单层和多层观测，再说明不同点具有相同读数时，哪些公共因子会额外出现。最后一个例子利用 Jacobi 轨道的附加结构计算圆周率倒数。

| Manuscript · 研究稿 | Where to look · 重点页码 | Files · 文件 |
|---|---|---|
| AHG-R08 · Recovery and multiplicities · 幂和恢复与重数 | 2–5 threshold and proof · 6–9 alternative data · 13–16 multiplication and divisibility · 17–20 extensions | [PDF](Moment-Recovery.pdf) · [TeX](Moment-Recovery.tex) · [Checks](Moment-Checks.py) |
| PI-05 · Quintic example · 五次级数 | 1 identity · 2–4 derivation and tail bound · 5 independent differential-equation argument | [PDF](Pi-Quintic.pdf) · [TeX](Pi-Quintic.tex) · [Checks](Pi-Pairing.py) |
| PI-06 · Integer levels · 任意整数层 | 1 weights · 3–6 trace recurrence · 7–10 modular equations and the fifth level · 11 numerical table | [PDF](Pi-Pairing.pdf) · [TeX](Pi-Pairing.tex) · [Checks](Pi-Pairing.py) |

The PDFs are in Chinese. Page references use physical PDF pages. 本页提供双语摘要，全文为中文，页码对应 PDF 实际页码。

## 1. Six readings from four layers · 六个读数，四个约数层

Fix the number of real samples in a known closed interval. Let $p_j=\sum_i x_i^j$. Count occupied endpoints $e$, distinct repeated interior values $r$ and interior singletons $s$. Mark occupied endpoints and repeated interior values. Let $o$ count the gaps **between consecutive marks** with an odd number of singletons. For a feasible prefix, the following threshold is exact.

已知样本总数及闭区间，按重数计算幂和。令 $e$ 为已占端点数，$r$ 为不同内部重根数，$s$ 为内部单根数。标记已占端点和内部重根，令 $o$ 为相邻标记之间含奇数个单根的间隔数。对可行的前缀，最少需要的阶数为

$$
\tau=e+2r+s-o.
$$

The first $k$ sums determine the next sum exactly when $k\ge\tau$. This is also the criterion for recovering the whole multiset, including multiplicities. The sharpness proof compares two ordered samples by their cumulative counts, then splits a repeated value to realize the allowed local directions. Page 7 gives a test using the supplied prefix if the root pattern is unknown.

前 $k$ 阶能唯一确定下一阶，当且仅当 $k\ge\tau$。同一条件也保证恢复全部根和重数。证明先比较两个有序样本的累积计数，再通过分裂重根构造局部可行方向。若重数模式未知，第 7 页给出从读数出发的判定。

**Example · 算例**  Take $X=\mathbb Z/6\mathbb Z$ with representatives $j=0,\ldots,5$ and readings $F(j)=(j+1)/7$ in $[0,1]$. On $X[m]=\{j:mj=0\}$ record the count and two sums. 在六阶循环群上，取读数 $(j+1)/7$。对每层只记录点数与前两阶幂和。

| $m$ | $M_0(m)$ | $7M_1(m)$ | $49M_2(m)$ | Recovered values of exact order $m$ · 恢复的精确阶读数 |
|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 1 | $1/7$ |
| 2 | 2 | 5 | 17 | $4/7$ |
| 3 | 3 | 9 | 35 | $3/7,5/7$ |
| 6 | 6 | 21 | 91 | $2/7,6/7$ |

Möbius inversion separates points by their least positive return order. For a finite divisor-closed family $\Lambda$, assume that counts are known, each point has an arbitrary reading in the fixed interval, and its reading stays the same across layers. Write $\tau_d$ for the threshold of the exact-order group, with zero for an empty group. Then

$$
A_j(d)=\sum_{c\mid d}\mu(d/c)M_j(c),\qquad
k_{\min}=\max_{d\in\Lambda}\tau_d.
$$

For order six the two scaled sums are $21-9-5+1=8$ and $91-35-17+1=40$. The polynomial of the scaled pair is $z^2-8z+(8^2-40)/2=(z-2)(z-6)$. The sixth layer alone requires order six. The four layers together need only order two. The threshold measures the highest order required. The four layers still supply eight positive-order observations in total.

先按最小正回返阶反演。上式要求有限层集对因子封闭，各层点数已知，每个点可以独立赋值且跨层保持一致。空组阈值为零。第六层扣除真约数层的贡献后，缩放幂和为 8 和 40，得到二次式 $(z-2)(z-6)$。单看第六层需要六阶，四层合用只需二阶。这一比较针对最高观测阶数。四层共提供八个正阶读数。

## 2. When do polynomial gcds preserve intersections? · 公共因子何时准确反映交集

With a base point $0$ assume $r_x x=x$, $r_x^2=1$ and $r_x r_y r_x=r_{r_x y}$. Set $\delta_x=r_xr_0$. Define $[2j]x=\delta_x^j0$ and $[2j+1]x=\delta_x^j x$. These reflections give the identities below without a prescribed period or circle.

给定基点和上述三个反射关系，重复两次反射的复合即可定义整倍算子。无须预设等分或周期。记 $X[m]=\{x:[m]x=0\}$，则

$$
[m]\bigl([n]x\bigr)=[mn]x,\quad
X[m]\cap X[n]=X[\gcd(m,n)],\quad
[n]^{-1}(X[m])=X[mn].
$$

Assume each layer is finite. Give each point a fixed reading in a field and set $Q_m(Z)=\prod_{x\in X[m]}(Z-F(x))$. Take $g=\gcd(m,n)$. For each reading $a$, count its occurrences in $X[m]\setminus X[g]$ and $X[n]\setminus X[g]$ as $u_a,v_a$. With the monic gcd,

$$
\frac{\gcd(Q_m,Q_n)}{Q_g}=\prod_a (Z-a)^{\min(u_a,v_a)}.
$$

The quotient is always one precisely when the finite return orders in each reading class form a divisibility chain. For instance, equal readings at orders two and three create an extra common factor. Equal readings at orders two and four alone do not. Under this chain condition, $Q_m\mid Q_n\iff m\mid n$ for all positive integers exactly when every prime power occurs as a return order.

各层有限，点的读数取自同一域，跨层不变。$u_a,v_a$ 分别是两层扣除公共点后读数 $a$ 的重数。商恒为一的充要条件是每个同值类中的有限回返阶按整除关系排成一条链。二阶与三阶同值会产生额外公因子，单独合并二阶与四阶则不会。在链条件下，完整恢复正整数整除关系还要求每个素数幂都能作为回返阶出现。

## 3. The fifth level · 五次圆周率倒数级数

Set $a=6+3\sqrt5$, $h=a+\sqrt{a^2-1}$, $D=(1+2h^4)^2$ and $P=h(2h+1)(3h^5+4h^4+7h^3+3h^2-3)$. Take positive square roots. 取正平方根，得到

$$
\frac1\pi=\frac5D\sum_{n=0}^{\infty}
[P+2(D-2)n]\frac{(4n)!}{(n!)^4}
\left(\frac{D-1}{64D^2}\right)^n .
$$

PI-05 bounds the absolute error after $n=0,1,2$ by $1.32\times10^{-34}$. PI-06 generates the level-five polynomial before checking its radical form. Its three-sum recurrence uses the specified Jacobi orbit with known level and parameter. AHG-R08, pp. 10–12, gives a separate test on the full pairing matrix. Three sums of an arbitrary multiset need not determine the fourth.

PI-05 证明前三项的绝对误差小于 $1.32\times10^{-34}$。PI-06 先生成第五层方程，再验证根式权重。三幂和递推使用给定层数和参数的 Jacobi 轨道。AHG-R08 第 10–12 页另给出从完整配对矩阵识别这种结构的条件。任意多重集的前三阶幂和通常无法确定第四阶。

## Reproduce · 复算

Run from the repository root with Python 3.10 or later. The scripts run offline after installation. Leave assertions enabled. 在仓库根目录执行，安装依赖后可离线复算。请保留 Python 断言。

~~~sh
python3 -m pip install sympy==1.14.0 mpmath==1.3.0
python3 archive/Moment-Checks.py
python3 archive/Pi-Pairing.py 1 2 3 4 5 6 7 8 9 10 12
~~~

- **Moment-Checks.py** reconstructs the six-point example over the rationals. It checks 3,002 patterns, 7,177 feasible directions among 9,492 grid cases, 1,458 three-valued assignments on two groups and 3,600 pairs of folded phases. The function `identify` assumes a feasible prefix. A missing match alone cannot distinguish infeasibility from nonuniqueness.
- **Pi-Pairing.py** checks exact equations, weights and polynomial identities. The independent numerical test gives a three-term absolute error of approximately $1.312642117378\times10^{-34}$ for $1/\pi$. The program also checks divisor pairs at levels 6, 10 and 12.
- **读数检验**用有理数恢复六个读数，核对 3,002 种模式、9,492 个网格组合中的 7,177 个可行方向、两类群上的 1,458 种三值赋值和 3,600 对折叠相位。唯一性函数假定输入可行，单凭未匹配无法区分不可行与多解。
- **级数检验**区分精确代数运算与高精度数值校验。程序额外检查第 6、10、12 层各约数对的多项式最大公因式。

To build the manuscripts, run XeLaTeX twice on each source with Noto Serif CJK SC, Noto Sans CJK SC and Latin Modern Math installed. 使用所列字体和 XeLaTeX，每份原稿编译两遍。

**Status · 研究状态**  AI-assisted research drafts by Michael Li. The examples test finite cases. The manuscripts give the arguments under their stated hypotheses and cite related work. No claim of priority or peer review is made. 研究稿经 AI 辅助，尚未经过同行评审，不主张优先权。有限算例不能替代证明。相关文献见各稿中的注释和参考资料。

[Text and mathematics · 正文及数学内容 CC BY 4.0](../LICENSE-CONTENT.txt) · [Code · 代码 MIT](../LICENSE)
