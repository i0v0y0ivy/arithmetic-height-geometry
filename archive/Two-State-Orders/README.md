# Optimal orderings of two-state matrix products from sparse Boolean evaluations

**二状态矩阵乘积的最优顺序与稀疏布尔观测**  
Michael Li · AHG-R10 · 2026-12-20 · [English PDF, 9 pages](Two-State-Orders-EN.pdf) · [中文 PDF，8 页](Two-State-Orders-ZH.pdf)

[English TeX](Two-State-Orders-EN.tex) · [中文 TeX](Two-State-Orders-ZH.tex) · [Recovery algorithm · 恢复算法](code/recover.py) · [Both counts · 两种计数](code/normalized.py) · [Test record · 复算记录](code/results.txt) · [BibTeX](AHG-R10.bib)

## What changes when the order changes? · 换序改变了什么？

Four switches can have exactly the same responses at all inputs with at most two switches on and yet admit disjoint sets of optimal orders. In Corollary 5, labels 1 and 3 use the matrix unit $E_{12}$ and label 4 uses $E_{21}$. The order and the remaining matrix determine the outcome.

推论 5 中，标号 1 与 3 的开启矩阵都是矩阵单位 $E_{12}$，标号 4 使用 $E_{21}$。下表三者在至多开启两位的所有输入上完全一致，最优宽度均为二。前两行没有共同的最优顺序。

| Generating order · 生成顺序 | $M_2$ | Only nonzero triple · 唯一非零三阶项 | Ordinary count · 普通计数 | Identity-off count · 单位关闭计数 |
|---|---|---|---:|---:|
| 1234 | $E_{22}$ | 124 | 8 | 2 |
| 3214 | $E_{22}$ | 234 | 8 | 2 |
| 1234 | $0$ | None · 无 | 24 | 16 |

An ordinary optimum minimizes the maximum rank across prefix cuts. The last column additionally requires identity matrices for every off transition in the new realization. Proposition 4 gives the exact endpoint test for this stricter count.

普通最优顺序使所有前缀分界秩的最大值达到最小。末列还要求换序后能在同一宽度下保持关闭转移为单位阵。命题 4 给出严格的端点判据。

## Main result · 主要结论

The input is an exact rational value oracle. A hidden order with two states, identity off transitions and nonzero all-off value is promised. Singular on transitions and exact cancellations are allowed. Theorem 1 recovers an equivalent realization, all optimal orders in compact form, and the ordinary count in $O(n^2)$ queries of weight at most three. The stricter count needs no additional queries. Even with unrestricted Boolean inputs, finding one optimum or counting the optima separately requires $\Omega(n^2)$ queries for randomized worst-case success at least $2/3$.

输入为精确有理点值。假定存在隐藏的二状态顺序，关闭转移为单位阵，全关值非零。允许开启矩阵奇异和精确抵消。定理 1 只用 $O(n^2)$ 次至多开启三位的查询，恢复等价表示、全部最优顺序的紧凑描述和数量。单位关闭计数无需新增查询。即使允许查询任意布尔点，仅找一条顺序或仅求数量也各有二次量级的随机查询下界。

Section 6 accounts for preprocessing, query transport, exact arithmetic, discovery and output. The exponential comparison concerns a specified full graph construction. It does not give a measured time ratio or a general lower bound for algorithms with direct access to matrices.

第 6 节计入预处理、查询传输、精确运算、结构发现和输出。指数级分离只针对特定的完整建图算法。查询数与图顶点数不能直接换算成运行速度倍率，查询下界也不直接适用于可以读取隐藏矩阵的算法。

## Reproduce the results · 复算

From this directory, use Python 3.10 or newer with assertions enabled. Only the symbolic checks require SymPy. The run recorded here used Python 3.12 and SymPy 1.14.0. From the repository root, first enter `archive/Two-State-Orders`.

在本目录执行以下命令。仅符号检验需要 SymPy。保留 Python 断言。若从仓库根目录开始，请先进入 `archive/Two-State-Orders`。

```sh
python3 -B code/lower.py
python3 -B code/hundred.py
python3 -B code/run_checks.py
```

- [lower.py](code/lower.py) checks the four-switch examples and hidden placements through eight labels. 检验四位例子与最多八位的隐藏位置族。
- [audit.py](code/audit.py) checks 36,864 centered chains, 600 signed cases and 20 rational cases. It compares against direct cut ranks. 直接由分界秩核验普通最优顺序。
- [normalized.py](code/normalized.py) checks all 98,304 four-label word and permutation pairs for a finite centered alphabet. 对有限中心化字母表，用完整真值表的像集独立核验。
- [hundred.py](code/hundred.py) verifies four 100-label cases by contracting the exact sum of squared differences over every input. 百变量四组实例的全输入平方误差和均为零。
- [identities.py](code/identities.py) verifies the symbolic determinant and counts reachable prefix sets. 验算行列式恒等式和可达前缀集合数。

Each TeX file is self-contained. Compile the desired edition three times using XeLaTeX with Latin Modern and Latin Modern Math. The Chinese edition also needs Noto Serif CJK SC and Noto Sans CJK SC.

中英文 TeX 可各自独立编译。使用 XeLaTeX 连续编译三遍，中文另需 Noto Serif CJK SC 与 Noto Sans CJK SC 字体。

Michael Li is the author. ChatGPT assisted with analysis, writing and program testing. This preprint has not been peer reviewed. Text and data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under the [MIT license](https://github.com/i0v0y0ivy/arithmetic-height-geometry/blob/main/LICENSE-MIT.txt).

作者为 Michael Li。ChatGPT 参与分析、写作和程序测试。本文为未经同行评审的预印本，正文与数据采用 CC BY 4.0 许可，代码采用 MIT 许可。
