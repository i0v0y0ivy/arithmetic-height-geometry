# Which arithmetic information can be compressed, and which is lost? · 哪些算术信息可以压缩，哪些会丢失？

Michael Li · Arithmetic Height Geometry · AHG-R13 · 2026-12-22

[Proof manuscript · 中文证明稿 (10 pp.)](AHG-Identities.pdf) · [TeX](AHG-Identities.tex) · [Python](AHG-Identities.py) · [Q247–Q252](../questions.md#q247) · [JSONL](../questions.jsonl) · [Archive](README.md)

## The three results · 三条主要结果

### 1. What can a single rational function of height increments recover?

Let O be a finite product of maximal rings of integers of finite extensions of Q_p. Sample x uniformly in O/p^N O. Let w_j(x) be the base-p logarithm of the image size of y↦(z↦Tr(xyz) mod p^j). Put Δ_N=w_N−w_{N−1} and R_N(t)=E[Δ_N(t/p)^{w_N}]/E[(t/p)^{w_N}]. The exact rational function determines the joint probability distribution of the two adjacent layers. Pairwise coprime denominators and second differences of numerator coefficients recover visible triples (L_i,f_i,h_i), where L_i=max(Ne_i−d_i,0)>0 and h_i=min(e_i,L_i).

一个高度增量有理函数可以恢复什么？

令 O 为有限个 Q_p 扩域的最大整环直积，均匀取 x∈O/p^N O。w_j(x) 为 y↦(z↦Tr(xyz) mod p^j) 的像大小的 p 底对数。设 Δ_N=w_N−w_{N−1}，R_N(t)=E[Δ_N(t/p)^{w_N}]/E[(t/p)^{w_N}]。精确有理函数 R_N 唯一确定相邻两层的联合概率分布。利用分母两两互素及分子系数的二阶差分恢复可见三元组 (L_i,f_i,h_i)，其中 L_i=max(Ne_i−d_i,0)>0，h_i=min(e_i,L_i)。

[Proof · 证明，第 2–4 页](AHG-Identities.pdf#page=2)

### 2. When can uniform inversion from one histogram fail as depth increases?

For every prime p≥7, fix total rank b=7p−1 in the product-of-maximal-local-orders model of Q247. Given only the complete histogram at depth N, the depths guaranteeing unique recovery of the (e,f,d) parameter multiset for every such model are exactly {2p+1}∪{N≥3p+1}. For p=7, b=48, depth 15 suffices, each depth 16–21 has a counterexample, and every depth from 22 suffices. This is a single-layer assertion. Retaining the previous data preserves already obtained information.

何时单层频数的统一反演保证会随深度失效？

对任意素数 p≥7，在 Q247 的局部最大整环直积模型中固定 b=7p−1。只保留深度 N 的完整频数时，对该秩所有模型保证唯一恢复 (e,f,d) 参数多重集的深度集合恰为 {2p+1}∪{N≥3p+1}。例如 p=7、b=48 时，第15层足够，第16至21层各有反例，第22层起均足够。结论只适用于当前层单独给出，保留历史数据时不会丢失已知信息。

[Proof · 证明，第 6–7 页](AHG-Identities.pdf#page=6)

### 3. What is the minimum index of a normalized integral unimodular sublattice in the fourth tensor power?

Let L be a free integral lattice of rank b≥1, G its nonsingular symmetric integral Gram matrix, d its largest Smith invariant and D=|det G|. Among full-rank sublattices M of L^{⊗4} for which dividing the restricted form by a common positive integer gives an integral unimodular form, the minimum index is I_4(G)=(d^b/D)^{2b³}, attained with normalization scalar d⁴. Smith invariants and determinants give the lower bound, achieved using local orthogonal blocks, cyclic groups of four blocks and the Chinese remainder theorem. M need not be closed under multiplication.

四次张量幂的最小归一化整幺模子格指数是多少？

设 L 是秩 b≥1 的自由整数格，G 是非退化整对称配对矩阵，d 为最大 Smith 因子，D=|det G|。在 L^{⊗4} 的满秩子格 M 中要求受限配对除以某个共同正整数后整且幺模，最小指数 I_4(G)=(d^b/D)^{2b³}，可取归一化标量 d⁴。证明以 Smith 因子及行列式给出下界，用局部正交块、四元循环及中国剩余定理实现下界。M 无须对乘法封闭。

[Proof · 证明，第 8–9 页](AHG-Identities.pdf#page=8)

## Recovery boundary and discriminant · 恢复边界与判别式

In the Q247 model with known total rank b=∑e_i f_i, R_N(+∞)=b iff N≥1+max_i⌈d_i/e_i⌉. At that depth e_i=h_i and d_i=Nh_i−L_i recover the multiset of (e_i,f_i,d_i). For the maximal order of a number field K, log|Disc(K)|=∑_p log(p)∑_{N≥1}(b−R_{p,N}(+∞)). This sum is a layered expression of the classical discriminant, equivalent to the Smith valuation calculation in AHG-R11 p. 15. The parameter multiset does not determine the local fields up to isomorphism.

在 Q247 模型且已知总秩 b=∑e_i f_i 时，R_N(+∞)=b 当且仅当 N≥1+max_i⌈d_i/e_i⌉。此时 e_i=h_i、d_i=Nh_i−L_i，得到 (e_i,f_i,d_i) 多重集。对数域 K 的最大整环，log|Disc(K)|=∑_p log(p)∑_{N≥1}(b−R_{p,N}(+∞))。该求和式是经典判别式的分层表达，与 AHG-R11 第15页的 Smith 赋值计算等价。参数多重集不确定局部域的同构类。

In general, no. For p=2, b=5 and N=2, the multisets A={(4,1,4),(1,1,0)} and B={(3,1,2),(2,1,2)} have identical marginal histograms at both layers. Among 1024 inputs per model, (w_2,w_1)=(2,1) occurs 32 times and zero times respectively. If total rank may grow with the depth set, distinct models can agree on separate histograms at any prescribed finite set of depths. This does not preclude recovery at sufficient depth when rank is fixed.

一般不能。p=2、b=5、N=2 时，参数多重集 A={(4,1,4),(1,1,0)} 与 B={(3,1,2),(2,1,2)} 的两张边缘频数完全相同，而在各 1024 个输入中，(w_2,w_1)=(2,1) 的次数分别为 32、0。允许总秩随深度集合增长时，任意预选有限多个深度也有同时具有相同边缘频数的不同模型。这不排除固定秩下充分深度的反演。

The discriminant sum is a corollary of the first result and is equivalent to the classical Smith invariant calculation already expressed in [AHG-R11, p. 15](AHG-Recognition.pdf#page=15). The new contribution in this manuscript concerns the exact rational-function inversion, the single-layer depth set and the fourth-power minimum-index construction. Priority in the wider literature has not been established.

判别式求和式是第一项的推论，等价于已公开 AHG-R11 第15页的经典 Smith 赋值计算。本稿重点在有理函数的精确反演、单层反演深度集合及四次张量幂的最小指数构造。尚未确认学术文献中的优先权。

## Reproduce and call the Python functions · 复算与调用

Use Python 3.10+ and SymPy 1.14.0. From the repository root:

```sh
python3 archive/AHG-Identities.py
```

```python
import runpy
import sympy as sp

m = runpy.run_path("archive/AHG-Identities.py")
p, N = 2, 2
triples = [(4, 1, 4), (1, 1, 0)]
hist = m["histogram"](p, N, triples)
R = m["response"](p, *m["compress"](hist))
print(m["recover"](p, N, 5, R))
# [(1, 1, 0), (4, 1, 4)]
print(m["min_index_four"](sp.diag(1, 3)))
# 43046721
```

The test suite runs exact arithmetic in 19 inversion layers, enumerates the 1024 inputs in each rank-five example, checks finite depth collision constructions and the indicated prime cases 7, 11, 13, 17, 19, and constructs the normalized Gram matrix for the fourth-power example. Exact averages and complete histograms are assumed as data. No polynomial-time data-acquisition or uniform sampling-complexity guarantee is asserted.

程序在19层执行精确有理数反演，对秩五反例各枚举1024个输入，检验有限深度碰撞构造及上述五个素数的临界条件，并构造四次张量幂算例的归一化 Gram 矩阵。结论使用精确平均值和频数，未声称获取这些数据具有多项式复杂度。有限测试不能代替一般证明。

## Citation and scope · 引用与范围

Li, Michael (2026). *Which arithmetic information can be compressed, and which is lost?* Arithmetic Height Geometry, AHG-R13, 10 pp. Cite the page and commit used. The proof is in Chinese and the guide and supplementary questions are bilingual.

AI-assisted research draft, pending independent peer review. 研究稿经 AI 辅助，尚未经同行评审。 [CC BY 4.0 · Text](../LICENSE-CONTENT.txt) · [MIT · Code](../LICENSE-MIT.txt)
