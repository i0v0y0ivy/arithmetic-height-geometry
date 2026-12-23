# Arithmetic Height Geometry · 246 questions / 数学问题索引

Michael Li · v1.2.0 (Q001–Q240) + GitHub supplement 2026-12-22 (Q241–Q246) · CC BY 4.0 · AI-assisted draft. Verify all assumptions and proofs in the original source. 核对原稿中的假设和证明后再使用。

## Q001 · Can a tagged spectral height recover the nilpotent part of an algebra?

Yes. For a finite-dimensional commutative unital ℚ-algebra with independent, normalized, jointly separating rational functionals, the coordinate basis, unit and exact height function determine the ordered functionals and the full multiplication table, including nilpotents.

### 带标记的谱高度能恢复代数中的幂零部分吗？

可以。对有限维交换含幺有理代数，若归一化有理读数线性无关且联合分离，给定坐标基、单位和精确高度函数，就能恢复全部有序读数及乘法表，包括幂零部分。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q001) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q001)

## Q002 · Must the bilinear pairing for each reading be nondegenerate?

Individual pairings may be degenerate. Joint separation means that λᵢ(az)=0 for every i and z forces a=0. An ideal invisible to every pairing can only be factored out.

### 每个读数给出的双线性配对都必须非退化吗？

单个配对可以退化。联合分离要求若对每个 i 和每个 z 都有 λᵢ(az)=0，则 a=0。所有配对共同看不见的理想只能在取商时消去。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q002) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q002)

## Q003 · How are distinct integer tags attached to several readings?

With unit e, set Pᵢ(z)=λᵢ(z)e. Since λᵢ(e)=1, Pᵢ is a rank-one idempotent. With mₓ denoting multiplication by x, form Tₓ as the direct sum of mₓ+iPᵢ for integers i=1,…,g.

### 怎样给多个读数加上可区分的整数标记？

令 e 为单位，Pᵢ(z)=λᵢ(z)e。由 λᵢ(e)=1，Pᵢ 是秩一幂等算子。把乘法算子 mₓ 加上 iPᵢ，再将各块直和得到 Tₓ，其中 i=1,…,g。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q003) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q003)

## Q004 · How does the height at twice the unit determine the number g of readings?

In dimension n, n(H_*(2e)−log 2) is the mean of log(1+i/2) for i=1,…,g. These initial means increase strictly, so exactly one g between 1 and n matches the height.

### 只看两倍单位的高度，如何确定读数个数 g？

在 n 维模型中，n(H_*(2e)−log 2) 等于 log(1+i/2) 从 i=1 到 g 的平均值。这些前段平均严格递增，故在 1≤g≤n 中有唯一匹配。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q004) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q004)

## Q005 · Why do integer shifts along the unit leave the finite-place contributions unchanged?

Each eigenvalue α of Tₓ becomes α+m. An integer m has p-adic absolute value at most 1, so the ultrametric inequality gives max(1,∣α+m∣ₚ)=max(1,∣α∣ₚ).

### 为什么沿单位方向做整数平移不会改变谱高度的有限位贡献？

Tₓ 的每个根 α 都变为 α+m。整数 m 在每个素数位的绝对值至多为 1，由强三角不等式，max(1,∣α+m∣ₚ)=max(1,∣α∣ₚ)。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q005) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q005)

## Q006 · Why do 4D+1 shifts spaced two units apart suffice for interpolation?

For D=ng and m=0,2,…,8D, each complex root is clipped at most once. At least 3D+1 values of exp(2D H_*(x+me)) fit a polynomial of degree at most 2D. Two candidates agree at 2D+1 or more nodes, forcing equality.

### 为什么用间隔为 2 的 4D+1 个平移点就能插值？

设 D=ng，取 m=0,2,…,8D。每个复根至多在一点触发截断，故至少 3D+1 个 exp(2D H_*(x+me)) 落在同一个次数至多 2D 的多项式上。两候选至少共有 2D+1 个匹配点，必相同。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q006) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q006)

## Q007 · How can traces of powers be read from a squared determinant?

Set Q(u)=det(I+uTₓ)². Since Q(0)=1, expand Q′/(2Q) as a formal series. For r≥1, the coefficient of u^(r−1) is (−1)^(r−1)Tr(Tₓʳ).

### 从平方行列式怎样读出各次幂的迹？

令 Q(u)=det(I+uTₓ)²。因 Q(0)=1，可在形式幂级数中展开 Q′/(2Q)。对 r≥1，u 的 r−1 次项系数是 (−1)^(r−1)Tr(Tₓʳ)。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q007) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q007)

## Q008 · How can the first three moments of each reading be separated from the combined traces?

Compare coefficients of t in Tr(T_{tx}ʳ) and subtract the known lower moments at each step. The remaining matrix (i^s), 1≤s,i≤g, is invertible because the tags are distinct and nonzero. The samples t=0,…,g+3 suffice.

### 怎样从总迹中分离每个读数的前三阶矩？

在 Tr(T_{tx}ʳ) 中比较 t 的各次幂系数并逐阶扣除已知的低阶矩，余下线性系统的矩阵为 (i^s)，1≤s,i≤g。标记互异且非零，矩阵可逆。取 t=0,…,g+3 足以插值。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q008) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q008)

## Q009 · How can values of λᵢ(xᵏ) give mixed moments in different directions?

Take the mixed forward difference of x↦λᵢ(xᵏ) at zero along the k directions and divide by k! to obtain the reading of their product. For k=1,2,3, sums of at most three basis vectors, with repetitions allowed, suffice.

### 只知道 λᵢ(xᵏ)，怎样得到不同方向的混合矩？

对函数 x↦λᵢ(xᵏ) 在零点沿 k 个方向作混合前向差分，再除以 k!，就得到这些方向乘积的读数。对 k=1,2,3，只需求至多三个基向量之和，允许重复。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q009) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q009)

## Q010 · How do second and third moments give the product of two basis vectors?

Let Bᵢ and Cᵢ denote the second and third mixed moments. Solve Bᵢ(w,z)=Cᵢ(b,b′,z) for every i and every basis vector z. The product bb′ solves the system, and joint separation makes the solution unique.

### 如何用二阶和三阶矩求两个基向量的乘积？

令 Bᵢ 和 Cᵢ 分别为二阶和三阶混合矩。对所有 i 和基向量 z，联立 Bᵢ(w,z)=Cᵢ(b,b′,z)。乘积 bb′ 满足方程，联合分离保证解 w 唯一。

[AHG-01](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-01#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q010) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q010)

## Q011 · How is the divisibility threshold b(Q) of an integral form defined?

For a nonzero integral form Q of positive degree, take the least positive b such that gcdᵢ |Q(xᵢ)| divides the product of Q(xᵢ−xⱼ) over i<j for every b+1 distinct integer vectors with nonzero Q-values. If none exists, set b(Q)=∞.

### 整系数齐次式的整除阈值 b(Q) 怎样定义？

设 Q 非零且次数至少为一。取最小正整数 b，使任意 b+1 个互异整数向量 xᵢ 在 Q(xᵢ) 均非零时，都有 gcdᵢ |Q(xᵢ)| 整除所有 i<j 的 Q(xᵢ−xⱼ) 的乘积。无此 b 时阈值为无穷。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q011) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q011)

## Q012 · Must every linear factor be rational for the divisibility threshold to be finite?

No. A nonzero integral form of positive degree has finite threshold exactly when it splits into linear factors over the algebraic closure of ℚ.

### 整除阈值有限是否要求所有线性因子都在有理数域上定义？

不必。对正次数非零整系数齐次式，阈值有限的充要条件是在有理数的代数闭包上完全分裂成线性因子。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q012) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q012)

## Q013 · Does doubling the multiplicities of linear factors change a finite divisibility threshold?

No. For a completely split integral form the threshold counts distinct linear factors up to proportionality. Multiplicities and a nonzero integer scale factor leave it unchanged.

### 把线性因子的重数加倍会改变有限整除阈值吗？

不会。完全分裂时，阈值只数互不成比例的线性因子。重数和整体非零整数倍都不影响结果。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q013) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q013)

## Q014 · Which zero sets over finite fields measure the integer divisibility threshold?

For each prime p, maximize the number αₚ of zeros of Q modulo p with every pairwise difference outside the zero set. For a nonzero positive-degree integral form, limsup αₚ as p grows equals b(Q).

### 在有限域里选哪些零点才能测出整数整除阈值？

设 Q 是正次数非零整系数齐次式。对每个素数 p，在 Q 的模 p 零点中选尽可能多的点，要求任意两点之差都不是零点。最大点数 αₚ 随 p 趋于无穷的上极限就是 b(Q)。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q014) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q014)

## Q015 · How can one configuration modulo a prime disprove a proposed divisibility bound?

Lift b+1 zeros modulo p with pairwise differences outside the zero set to integer vectors with nonzero Q-values. The gcd is divisible by p, whereas the product of Q-values at the differences is not. Thus b is too small.

### 为什么一个模素数的选点实例就能否定某个整除上界？

若能选 b+1 个模 p 零点且各两点之差的 Q 值非零，可将各点提升为 Q 值非零的整数向量。原值的公因数含 p，而差值乘积不含 p，故 b 不够。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q015) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q015)

## Q016 · Why is the threshold of xy(x+y) equal to 3 while its packing number modulo 2 is 1?

There are three distinct linear factors in characteristic zero. Over 𝔽₂ every vector is a zero, so every difference is a zero as well. A single prime can underestimate the threshold.

### 为什么 xy(x+y) 的整除阈值是 3，模 2 却只能选 1 个点？

在特征零下有三个不同线性因子。模 2 时每个向量都是零点，任意两点之差也必是零点，所以最多选一个。单个素数的读数可能偏低。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q016) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q016)

## Q017 · How can finitely many logarithmic derivatives determine b(Q)?

For a nonzero integral form of degree m≥1, let rⱼ be the function rank of its order-j logarithmic derivatives. Take s=max(2,m−r₁+1). Then b(Q)=rₛ if rₛ≤m, and b(Q)=∞ otherwise.

### 如何用有限阶对数微分直接算出 b(Q)？

设 Q 是次数 m≥1 的非零整系数齐次式，rⱼ 为 j 阶对数偏导的函数秩。取 s=max(2,m−r₁+1)。若 rₛ≤m，则 b(Q)=rₛ。若 rₛ>m，则 b(Q)=∞。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q017) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q017)

## Q018 · Can derivatives evaluated at one regular point replace the logarithmic derivative rank?

In general, no. The rank rⱼ is the dimension over ℚ spanned by all order-j logarithmic derivatives as rational functions. Clear denominators and compute coefficient rank. One evaluation may lose independence.

### 对数微分秩能由一个正则点处的导数数值直接代替吗？

一般不能。rⱼ 计算所有 j 阶对数偏导作为有理函数的有理线性张成维数。清分母后可对系数作精确消元，单点求值可能丢失独立性。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q018) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q018)

## Q019 · How does a nonlinear absolutely irreducible factor affect higher logarithmic ranks?

For an integral form with such a factor, rⱼ≥r₁+j for every j≥2. The ranks are unbounded and the divisibility threshold is infinite.

### 非线性绝对不可约因子会怎样影响高阶对数微分秩？

对含这种因子的正次数整系数齐次式，每个 j≥2 都满足 rⱼ≥r₁+j，因此各阶秩无界，整除阈值也为无穷。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q019) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q019)

## Q020 · Why do h+1 inputs guarantee divisibility for a form with h distinct linear factors?

At each prime, normalize the linear factors and choose an input of maximal valuation for each. At least one input remains. Its differences from the chosen inputs contribute enough valuation, with multiplicities, to cover the gcd.

### 为何完全分裂成 h 个不同线性因子时，h+1 个输入就足以保证整除？

固定素数上方的赋值并把各因子归一化。每个因子选一个赋值最大的输入，至少剩一个未选输入。它与各选中输入的差，按因子和重数合计，提供足够的赋值覆盖公因数。

[AHG-02](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-02#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q020) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q020)

## Q021 · When can a height table be represented by squared field norms?

Assume a symmetric nonnegative integer table vanishes exactly on the diagonal, satisfies extension and cross checks, has m=2d, H(o,e)=1 and an integer-square origin column. A marked injection j with H(x,y)=N(j(x)−j(y))² exists exactly when the second rank r<2d.

### 什么样的高度表可以用数域范数的平方表示？

设对称非负整数高度表恰在对角线上为零，满足片段延长和交叉检查，m=2d，H(o,e)=1，原点列取整数平方。则存在保持 0 和 1 标记的单射 j，使 H(x,y)=N(j(x)−j(y))²，当且仅当第二秩 r<2d。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q021) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q021)

## Q022 · Can the second rank of a squared height table lie strictly between d and 2d?

No, under all the height-table hypotheses with m=2d. The strict inequality r<2d forces r=d. The gap cannot be assumed without the square-value and sequence hypotheses.

### 第一秩为 d 的平方高度表能否出现 d<r<2d 的第二秩？

在满足全部高度表公理且 m=2d 时不能。只要 r<2d，就有 r=d。缺少平方值或片段条件时不能直接套用这个间隙。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q022) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q022)

## Q023 · What interpolation tests must a sequence of 2m+1 points pass in the height table?

The points must be distinct with H(aᵢ,aⱼ)=(i−j)ᵐH(a₀,a₁). For every test point z, the values H(aⱼ,z) must interpolate to a rational polynomial of degree at most m with coefficient H(a₀,a₁) at degree m.

### 高度表中一段 2m+1 个点要通过哪些插值检查？

点须互异，H(aᵢ,aⱼ)=(i−j)ᵐH(a₀,a₁)。对每个测试点 z，序列 H(aⱼ,z) 都须由次数至多 m 的有理多项式给出，且 m 次项系数为 H(a₀,a₁)。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q023) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q023)

## Q024 · How is the dimension d obtained from a height table without given coordinates?

For each admissible sequence A and point z, take the coefficient of degree m−1 in the difference of the interpolants for z and o. These entries form L. Its rank over ℚ is d, defined for infinite matrices as the supremum of finite submatrix ranks.

### 没有预先给定坐标时，怎样从高度表读出维数 d？

对合格片段 A 和点 z，取插值式 p(A,z) 与 p(A,o) 之差的 m−1 次项系数为 L(A,z)。第一秩 d 是 L 在 ℚ 上的秩。矩阵无限时取有限子矩阵秩的上确界。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q024) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q024)

## Q025 · Why does a row basis of the first matrix distinguish every pair of points?

For x≠y, extension gives a sequence A starting at x,y. Its row satisfies L(A,y)−L(A,x)=−mH(x,y)≠0. If every basis row agreed on x and y, so would this row.

### 为什么选取第一张矩阵的独立行就能区分任意两点？

若 x≠y，延长条件给出以它们开头的片段 A。该行满足 L(A,y)−L(A,x)=−mH(x,y)≠0。若所有基行都无法区分两点，这一行也不可能区分它们。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q025) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q025)

## Q026 · How is the second rank matrix defined on a set with no prescribed addition?

Define R(x,y) by the third point of an admissible sequence and set R(x,x)=x. Compose reflections centered at a and b to obtain U. Interpolate H(Uᵗx,o) at t=0,…,m with coefficients cᵢ. The entry indexed by x and (a,b) is c₁²−2c₀c₂.

### 如何在没有预设加法的点集上构造计算第二秩的矩阵？

用合格片段的第三点定义反射 R(x,y)，约定 R(x,x)=x。复合中心为 a、b 的两次反射得到 U。对 t=0,…,m 的 H(Uᵗx,o) 插值得系数 cᵢ。矩阵按 x 和 (a,b) 编号，条目为 c₁²−2c₀c₂。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q026) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q026)

## Q027 · Why is the second rank the dimension spanned by the coefficient matrices of a polynomial matrix?

For the recovered form Q, put M=∇Q∇Qᵀ−Q Hess Q. Entries are vᵀM(u)v. Both ranges contain full lattices, so evaluations at u span the coefficient space and evaluations at v separate symmetric quadratic forms.

### 为什么第二秩等于一个多项式矩阵的系数张成维数？

恢复齐次式 Q 后，令 M=∇Q∇Qᵀ−Q Hess Q。矩阵条目为 vᵀM(u)v。允许的 u 和 v 各含一个满格，因此前者使取值张满系数空间，后者足以区分所有对称二次型。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q027) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q027)

## Q028 · Why do the linear factors of the square root F form one Galois orbit in the low-rank case?

The hypotheses give Q=F² with F of degree d and no nonzero rational zero. The bound r<2d excludes nonlinear absolute factors. Each orbit must span d dimensions, so the degree permits just one orbit, with each factor occurring once.

### 低秩条件下，为什么平方根多项式 F 的所有线性因子属于同一个共轭轨道？

表的公理给出 Q=F²，F 的次数为 d，且无非零有理零点。r<2d 排除非线性绝对因子。每个共轭轨道都必须张满 d 维，因此次数只容纳一个轨道，且各因子重数为一。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q028) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q028)

## Q029 · How can second and third logarithmic derivatives of a squared height recover field multiplication?

Under the reconstruction hypotheses and r<2d, let ε be the unit coordinate and B=−Hess log Q. Then B(ε) is invertible and u⋆v=−½ B(ε)⁻¹(DᵤB)(ε)v. This is componentwise multiplication in embedding coordinates.

### 怎样从平方高度的二阶和三阶对数微分恢复域乘法？

在数域恢复条件及 r<2d 下，令 ε 为单位坐标，B=−Hess log Q。则 B(ε) 可逆，乘法为 u⋆v=−½ B(ε)⁻¹(DᵤB)(ε)v。在各嵌入坐标中它就是逐项乘法。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q029) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q029)

## Q030 · Can number fields of different degrees realize the same marked height table?

No, under the rank-gap theorem’s hypotheses. Even without assuming linearity of the realization, every realizing field has degree d, the first rank. A unique field isomorphism matches all point labels.

### 同一张带标记的高度表能否由不同次数的两个数域实现？

在秩间隙定理的假设下不能。即使未预设实现是线性的，所有标记实现的域次数都等于第一秩 d，且两者之间有唯一保持全部点标记的域同构。

[AHG-03](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-03#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q030) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q030)

## Q031 · Which real forms admit the single-point fourth-order splitting test?

H must be a real form of positive degree with H(e)≠0. For every v, all roots of H(te−v) must be real, and B=−Hess log|H| must be nondegenerate at e.

### 单点四阶分解判据适用于哪些实齐次多项式？

H 须为正次数实齐次式，H(e)≠0，每个方向 v 的 H(te−v) 都只有实根，且 B=−Hess log|H| 在 e 处非退化。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q031) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q031)

## Q032 · Why does hyperbolicity make a nondegenerate negative logarithmic Hessian positive definite?

Let λᵢ be the real roots of H(te−v), counted with multiplicity. Then H(e+tv)/H(e)=∏ᵢ(1+tλᵢ). Twice differentiating the logarithm gives B(v,v)=∑ᵢλᵢ²≥0. Nondegeneracy excludes nonzero null vectors.

### 双曲性为何使非退化的负对数 Hessian 正定？

若 λᵢ 是 H(te−v) 的实根，按重数计，则 H(e+tv)/H(e)=∏ᵢ(1+tλᵢ)。取对数再求二阶导数得 B(v,v)=∑ᵢλᵢ²≥0。非退化性排除了非零零向量。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q032) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q032)

## Q033 · How do derivatives at one point define the bilinear form detecting independent blocks?

Put Bₓ=−Hess log|H(x)| and Lᵤ=−½Bₑ⁻¹(DᵤB)ₑ with Bₑ invertible. Let G be half the Hessian of log|det Bₓ| at e. The detecting form is 𝒟(u,v)=G(u,v)−tr(LᵤLᵥ).

### 怎样用单点微分写出识别独立变量块的双线性型？

写 Bₓ=−Hess log|H(x)|，Lᵤ=−½Bₑ⁻¹(DᵤB)ₑ。取 G 为 log|det Bₓ| 在 e 处 Hessian 的一半，则 𝒟(u,v)=G(u,v)−tr(LᵤLᵥ)。Bₑ 必须可逆。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q033) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q033)

## Q034 · How many independent variable blocks can an n-dimensional hyperbolic form have?

If H(e)≠0 and Bₑ is nondegenerate, the finest decomposition has exactly n−rank 𝒟 blocks. Each nonconstant factor uses its own subspace. The kernel is spanned by the components eⱼ of the base point in those blocks.

### 一个 n 维双曲齐次式最多能拆成几个相互独立的变量块？

当 H(e)≠0 且 Bₑ 非退化时，最细分解恰有 n−rank 𝒟 个块，每个因子非恒定并使用独立子空间。核由各块内的基点分量 eⱼ 张成。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q034) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q034)

## Q035 · Once the fourth-order kernel is known, how can the actual block subspaces be found?

For a hyperbolic form with nondegenerate Bₑ, take a generic kernel direction u=∑cⱼeⱼ. On block j, Lᵤ acts by cⱼI. When these scalars are distinct, the eigenspaces of Lᵤ are exactly the blocks.

### 知道四阶差值的核后，如何找出各变量块的具体子空间？

在双曲且 Bₑ 非退化的情形，取核中一般方向 u=∑cⱼeⱼ。Lᵤ 在第 j 块作用为 cⱼI。系数两两不同时，Lᵤ 的各特征空间恰为这些块。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q035) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q035)

## Q036 · Can a hyperbolic form have two different finest independent decompositions?

With the nondegeneracy hypothesis, the finest decomposition is unique up to order. In the common kernel, avoid the finitely many hyperplanes where block scalars coincide in either decomposition. Both then give the eigenspaces of the same operator.

### 同一个双曲齐次式会有两种互不相同的最细独立分解吗？

在非退化假设下，最细分解除排列外唯一。若有两套分解，可在公共核中避开两套块标量相等的有限多个超平面，使两者都成为同一算子的特征空间分解。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q036) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q036)

## Q037 · Does the fourth-order test require one determinantal representation of the full multivariate hyperbolic polynomial?

No. The proof uses a real symmetric determinantal representation separately for each ternary slice H(te+su+rv)/H(e). For fixed u the diagonal spectrum can be aligned, while matrices for different v need not come from one linear map.

### 四阶判据是否需要给整个多元双曲多项式找到一个行列式表示？

不需要。证明只对每个三元切片 H(te+su+rv)/H(e) 使用实对称行列式表示。固定 u 时可以统一其对角谱，代表不同 v 的矩阵无需来自同一个线性映射。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q037) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q037)

## Q038 · Why does the fourth-order kernel of a rational hyperbolic form give totally real number fields?

With rational H,e and nondegenerate Bₑ, multiplication a·b=Lₐb on the kernel becomes coordinatewise over ℝ. A rational element separating the blocks has distinct real roots in its minimal polynomial. Factoring it yields a finite product of totally real fields.

### 为什么有理双曲多项式的四阶核会产生全实数域？

当 H 和 e 有理且 Bₑ 非退化时，核上的乘法 a·b=Lₐb 扩张到实数后是逐坐标乘法。取能分开各块的有理元，其最小多项式的根互异且全实。分解该多项式得到全实数域的有限直积。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q038) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q038)

## Q039 · Why do xy and xy(x+y) have different numbers of independent blocks?

At e=(1,1), xy splits into two independent one-dimensional blocks. The three distinct linear factors of xy(x+y) prevent it from being a product of powers of two independent linear forms in two variables. It has one block.

### 为什么 xy 与 xy(x+y) 的最细独立分块数不同？

在 e=(1,1) 处，xy 直接分成两个独立的一维块。xy(x+y) 具有三个不同线性因子，不能在二维内变为两个独立线性形式的幂积，所以只有一个块。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q039) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q039)

## Q040 · Do fourth derivatives and the recovered subspaces determine all block polynomials?

In general one also needs slices of the original polynomial. With eⱼ the jth component of the base point, keep the other components fixed there. The normalized factor on block j is H(e−eⱼ+xⱼ)/H(e).

### 已知四阶微分和分块子空间，能直接写出所有块内多项式吗？

一般还需要原多项式的切片。若 eⱼ 是基点的第 j 个分量，将其他分量固定在基点，则归一化的第 j 个因子为 H(e−eⱼ+xⱼ)/H(e)。

[AHG-04](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-04#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q040) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q040)

## Q041 · From which layer are the successive diagonal quotients of a rank d order guaranteed to have equal length?

For a finite free commutative unital algebra A of rank d≥2 over a DVR with finite étale generic fibre, let I be the kernel of multiplication. The length of Iⁿ/Iⁿ⁺¹ is constant for n≥max(1,d(d−1)/2−1). This bound need not be sharp.

### 秩为 d 的整阶，其对角理想的相邻幂商从第几层起一定等长？

在离散赋值环上，若 A 有限自由、交换含幺、泛纤维为有限可分域扩张的直积且 d≥2，则乘法核 I 满足 ℓ(Iⁿ/Iⁿ⁺¹) 在 n≥max(1,d(d−1)/2−1) 时恒定。这个界可能偏大。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q041) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q041)

## Q042 · How can one element attain the minimum valuation of the differences of basis images for every pair of distinct embeddings?

Take θ=∑Yₗuₗ for a basis uₗ and independent variables Yₗ. The Gauss extension of the valuation on the splitting field prevents cancellation, so v(σᵢθ−σⱼθ)=minₗ v(σᵢuₗ−σⱼuₗ).

### 怎样取一个元素，使每对不同嵌入之差同时达到基向量上的最小赋值？

取基 uₗ 和独立变量 Yₗ，令 θ=∑Yₗuₗ。对分裂域上的赋值取 Gauss 延伸，各系数不会相消，故 v(σᵢθ−σⱼθ)=minₗ v(σᵢuₗ−σⱼuₗ)。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q042) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q042)

## Q043 · When does the stable diagonal length equal the discriminant valuation?

Let R′ be R[Y] localized at (π), A′ the base change of A, and θ the generic linear combination of its basis. For finite étale generic fibre the excess is 2ℓ(A′/R′[θ]), so equality holds precisely when A′=R′[θ].

### 稳定对角长度等于判别式赋值的充要条件是什么？

设 R′=R[Y] 局部化于 (π)，A′=A⊗R′，θ 是基的通用线性组合。在泛纤维为有限可分域扩张的直积时，两者之差为 2ℓ(A′/R′[θ])，故恰在 A′=R′[θ] 时相等。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q043) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q043)

## Q044 · Which terms of the seven-term splitting of stable diagonal length contribute to the discriminant?

For an order with finite étale generic fibre, the discriminant valuation is T+W_ram+C+G, the basic ramification term, excess ramification, conductor length and conductor defect. The remaining terms E_H, E_J and E_{>1} are nonnegative even integers.

### 稳定对角长度的七项分解中，哪些项计入判别式？

在泛纤维为有限可分域扩张的直积的整阶中，判别式赋值为 T+W_ram+C+G，依次计入分歧基项、额外分歧、导子长度和导子缺额。超过判别式的三项 E_H、E_J、E_{>1} 都是非负偶数。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q044) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q044)

## Q045 · When does the excess ramification term W_ram vanish over a possibly imperfect residue field?

On every branch of the normalization the residue extension must be separable and the ramification index eᵢ must be nonzero in the base residue field. These conditions are also sufficient.

### 剩余域可能不完美时，何时额外分歧项 W_ram 为零？

正规化的每一支都须满足剩余域扩张可分，且分歧指数 eᵢ 在基剩余域中非零。这两个条件合起来也充分。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q045) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q045)

## Q046 · Why is the conductor length ℓ(O/𝔣) at most twice ℓ(O/A)?

Let O be the normalization and ω the trace dual of A. After a length-preserving generic flat extension, choose w∈ω with wO=ωO. The inclusions wA⊆ω⊆wO give 2ℓ(O/A)−ℓ(O/𝔣)=ℓ(ω/wA)≥0.

### 为什么导子长度 ℓ(O/𝔣) 至多是 ℓ(O/A) 的两倍？

设 O 为正规化，ω 为 A 的迹对偶。经保持长度的通用平坦扩张，取 w∈ω 使 wO=ωO。由 wA⊆ω⊆wO 得 2ℓ(O/A)−ℓ(O/𝔣)=ℓ(ω/wA)≥0。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q046) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q046)

## Q047 · How does the Hilbert function of the special fibre determine whether E_H vanishes?

In each local block of the geometric special fibre let hᵢ=dim(𝔪ⁱ/𝔪ⁱ⁺¹). Summing hᵢ(hᵢ−1) over all layers and blocks gives E_H, which vanishes exactly when every layer has dimension at most one.

### 特殊纤维的 Hilbert 函数怎样决定 E_H 是否为零？

在几何特殊纤维的各局部块中，令 hᵢ=dim(𝔪ⁱ/𝔪ⁱ⁺¹)。E_H 是所有块、所有层的 hᵢ(hᵢ−1) 之和，故恰在每层维数至多为一时消失。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q047) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q047)

## Q048 · Why is the correction E_J from the Jordan partition nonnegative?

In each geometric local block let a be the decreasing rearrangement of the Hilbert layers and b the conjugate Jordan partition of the nilpotent part of generic multiplication. The partial sums of b dominate those of a, with equal totals. Thus ∑(bⱼ²−aⱼ²)≥0, with equality precisely for b=a.

### 为什么 Jordan 分拆给出的修正项 E_J 不会为负？

逐几何局部块将 Hilbert 层维数降序排列为 a。令 b 为通用乘法算子的幂零部分对应的 Jordan 分拆的共轭分拆。b 的各前缀和至少为 a 的对应和，总和相等。因此 ∑(bⱼ²−aⱼ²)≥0，取等恰在 b=a 时。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q048) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q048)

## Q049 · How do Smith exponents of the commutator map isolate the contribution beyond the first layer?

For the generic commutator map modulo multiplication operators, let αₗ be its Smith exponents. Then E_{>1}=∑ₗ max(αₗ−1,0). The associated form is alternating, so exponents occur in pairs and this sum is even.

### 怎样从交换子映射的 Smith 指数剥离第一层之后的贡献？

对去掉乘法算子方向后的通用交换子映射，设 Smith 指数为 αₗ。则 E_{>1}=∑ₗ max(αₗ−1,0)。映射对应交替型，指数成对出现，所以该量为偶数。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q049) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q049)

## Q050 · How can the conductor length of a monomial order with ϖᵈ=p be computed from its basis exponents?

Take a multiplicatively closed ℤₚ-span of p^{aⱼ}ϖʲ for 0≤j<d, with a₀=0 and 0≤a₁≤aⱼ for j>0. The valuations occupy distinct classes modulo d, giving C=1−d+maxⱼ(daⱼ+j).

### 在 ϖᵈ=p 的单项式整阶中，如何从基的指数计算导子长度？

设 p^{aⱼ}ϖʲ（0≤j<d）张成的 ℤₚ 格对乘法封闭，且 a₀=0，正下标满足 0≤a₁≤aⱼ。各基向量的赋值模 d 互异，逐剩余类计得 C=1−d+maxⱼ(daⱼ+j)。

[AHG-05](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-05#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q050) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q050)

## Q051 · Does N_q(H) count expressions or elements of the algebra?

Each element counts once. Use integer combinations of a^α bⱼ, where the monomial has total degree at most q and the bⱼ form a rational basis. The sum of the absolute coefficients must be at most H.

### 整数词和计数 N_q(H) 是数表达式还是数代数元素？

每个元素只计一次。用总次数至多 q 的单项式 a^α 乘以有理基向量 bⱼ，再作整数线性组合，要求所有整数系数的绝对值之和至多 H。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q051) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q051)

## Q052 · How does the growth rate of distinct integer sums give global height?

For s≥1 elements of a commutative unital ℚ-algebra B of dimension n>0, set H=(q+1)^(s+1). As q tends to infinity, log N_q(H)/(nq) tends to h_B(1:a), independently of the rational basis.

### 怎样从不同整数和的增长率计算全局高度？

对 n>0 维交换含幺有理代数 B 中的 s≥1 个元素，取 H=(q+1)^(s+1)。当 q 趋于无穷时，log N_q(H)/(nq) 收敛到 h_B(1:a)。改换有理基不改变极限。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q052) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q052)

## Q053 · Can a repetition budget growing linearly with word length suffice?

Yes. For a constant C depending on the algebra, elements and basis, H≥C(q+1) and log H=o(q) give the same height limit. A linear budget therefore works with a sufficiently large coefficient.

### 重复次数的预算只随词长线性增长也够吗？

可以。存在依赖固定代数、元素和基的常数 C，只要 H≥C(q+1) 且 log H=o(q)，就得到同一高度极限。线性预算的系数要足够大。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q053) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q053)

## Q054 · How small is the error in the logarithmic counting formula for a reduced algebra?

For H≥C(q+1), the main terms of log N_q(H) are nq h_B(1:a)+n log H. The general error is O(log(q+1)). In a reduced algebra the multiplication matrices are simultaneously diagonalizable over ℂ, giving O(1).

### 约化代数能把计数公式的对数误差缩小到多少？

当 H≥C(q+1) 时，log N_q(H) 的主项为 nq h_B(1:a)+n log H。一般误差为 O(log(q+1))。约化时乘法矩阵可在复数域上同时对角化，误差为 O(1)。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q054) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q054)

## Q055 · When does the index between successive monomial lattices stabilize?

For a full lattice L in dimension n, let M_q be the sum of a^α L over total degrees at most q. For q≥n, [M_q:M_{q−1}] equals the least positive common denominator D of the coefficients of det(X₀I+∑ᵢ Xᵢm_{aᵢ}).

### 相邻单项式格的指数从哪一阶开始稳定？

设 L 是 n 维代数中的满格，M_q 为所有总次数至多 q 的 a^α L 之和。自 q=n 起，[M_q:M_{q−1}] 恒为 det(X₀I+∑ᵢ Xᵢm_{aᵢ}) 各系数的最小正公分母 D。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q055) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q055)

## Q056 · How are conjugate characters and multiplicities counted in the height?

Count complex conjugates separately. Each unital character σ has weight ℓσ equal to its joint generalized eigenspace dimension. Include a₀=1, add the terms ℓσ log maxᵢ∣σ(aᵢ)∣ to log D for the determinant denominator D, and divide by the dimension n.

### 用复特征计算高度时，共轭和重数怎样计入？

复共轭分别计数。每个含幺同态 σ 的权重 ℓσ 是对应联合广义特征空间的维数。取 a₀=1，将各项 ℓσ log maxᵢ∣σ(aᵢ)∣ 与行列式公分母的对数 log D 相加，再除以维数 n。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q056) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q056)

## Q057 · Why does one determinant denominator encode all finite places?

At each prime, divide each split linear factor by a coefficient of maximal absolute value. The reductions are nonzero and so is their product, giving multiplicativity of the maximum coefficient norm. Since X₀ⁿ has coefficient 1, this norm equals the p-part p^(vₚ(D)) of the denominator D.

### 为什么一个行列式的公分母能同时记录所有有限位？

在每个素数位，将行列式分裂后的每个线性因子除以绝对值最大的系数。约化后的因子非零，乘积也非零，故最大系数范数相乘。又因 X₀ⁿ 的系数为 1，该范数就是公分母 D 的 p 部分 p^(vₚ(D))。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q057) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q057)

## Q058 · How can one linear combination attain the maximum for every p-adic character at once?

Take a finite splitting extension with residue field of size greater than the dimension n. After scaling each character row by a largest entry, avoid at most n residue hyperplanes. Lifting the coefficients gives c with ∣χ(c)∣ₚ=maxᵢ∣χ(aᵢ)∣ₚ for every χ.

### 怎样选一个线性组合，同时达到所有 p 进特征的最大绝对值？

取分裂各局部因子的有限扩张，使剩余域大小大于代数维数 n。各特征行按最大项归一化后，系数只需避开至多 n 个剩余域超平面。提升这些系数得到 c，满足 ∣χ(c)∣ₚ=maxᵢ∣χ(aᵢ)∣ₚ。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q058) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q058)

## Q059 · Why does converting real coefficients on pure powers to integers cost only a linear overhead?

For a point in the pure-power lattice, begin with any integral representation. Clearing fixed matrix denominators gives one bounded-cost integer relation per positive-degree column. Expand the difference of representations in these O(q) relations and round the coefficients, adding O(q) to the cost.

### 把单幂列的实系数表示改成整数表示，为什么只多花线性预算？

对已在单幂格中的点，先取一个整数表示。清除乘法矩阵的固定分母后，每个正次列给出一条代价有界的整数关系。用这 O(q) 条关系展开两表示之差并逐项取整，额外代价为 O(q)。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q059) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q059)

## Q060 · For a=3/2 over ℚ, what are the degree-two count and the limiting height?

With basis 1, q=2 and H=9, the count is N₂(9)=155. The determinant denominator is 2 and the height is log 2+log(3/2)=log 3. A single normalized finite count generally only approximates the limit.

### 在 ℚ 中取 a=3/2，二阶计数和极限高度各是多少？

用基 1，取 q=2、H=9，得 N₂(9)=155。行列式公分母为 2，高度为 log 2+log(3/2)=log 3。单个有限阶的归一化计数一般只能近似极限。

[AHG-06](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-06#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q060) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q060)

## Q061 · How can zero tests for top mixed differences eliminate invisible directions?

Collect the directions that give zero for every choice of the other arguments into N. Verify symmetry, the subgroup property and descent in every slot, then take the effective group V=A/N.

### 怎样只凭最高混合差分的零值记录，剔除所有不可见方向？

把与任意其余输入配合都标零的方向组成 N。先验表对换槽不变、N 是子群且表在每一槽均能下降到商，再取有效方向群 V=A/N。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q061) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q061)

## Q062 · How does the highest mixed difference of a degree-d form give a multilinear form?

In characteristic zero write P(x)=B(x,…,x) with B symmetric and multilinear. The d-fold mixed difference at zero is d! B(v₁,…,v_d), since the alternating sum removes terms missing any direction.

### 怎样从 d 次齐次式的最高混合差分得到多线性型？

在特征零域上，若 P(x)=B(x,…,x) 且 B 对称多线性，则原点处的 d 重混合差分为 d! B(v₁,…,v_d)。交替求和消掉了缺少任一方向的项。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q062) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q062)

## Q063 · Can additive maps preserving every contraction kernel determine an unknown scalar field?

Yes. For a characteristic-zero form of degree at least two in finite effective dimension at least two, fix all but one slot to obtain each kernel L. The additive maps with T(L)⊆L for every L are exactly scalar multiplications, with addition and composition as field operations.

### 未知标量域能否由保持所有收缩核的加性映射确定？

能。对特征零、次数至少二、有效维数有限且至少二的齐次模型，固定其余各槽得到核 L。逐个满足 T(L)⊆L 的加性自映射恰为标量乘法，域运算由加法与复合给出。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q063) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q063)

## Q064 · Why does preserving kernels constrain a map assumed only to be additive?

For a nonzero contraction ℓ, surjectivity and kernel preservation give ℓT=σ_ℓ∘ℓ. For independent contractions ℓ and m differing in one slot, preservation for ℓ+cm gives σ_ℓ(ct)=cσ_m(t). Setting c=1 and then t=1 gives the same scalar multiplication for both.

### 保核条件为什么能约束原本只要求可加的映射？

对非零收缩 ℓ，满射性和保核性使 ℓT=σ_ℓ∘ℓ。若 ℓ 和 m 只差一槽且线性无关，保持 ℓ+cm 的核就给出 σ_ℓ(ct)=cσ_m(t)。依次令 c=1、t=1，得两者是同一个标量乘法。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q064) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q064)

## Q065 · How can one change one slot at a time between nonzero contractions without passing through zero?

Choose an intermediate tuple over the infinite field. At every step from either endpoint, some coordinate of the contraction is a nonzero polynomial in the intermediate parameters. Their finite product is nonzero, so a tuple avoiding all their zeros exists.

### 为什么两个非零收缩之间可以逐槽换参而不经过零收缩？

在无限域上选一组中间参数。从两端依次换到这组参数时，每一步至少有一个收缩坐标可取非零值。这些坐标多项式的有限乘积不恒为零，因此可同时避开全部零点。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q065) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q065)

## Q066 · Does codimension one of the span of zero-labelled products suffice to realize the whole predicate?

Further checks are needed. After symmetry, effective quotient and field conditions hold, the span L must also exclude eᵈ and every pure product labelled nonzero. Otherwise the resulting functional would falsely vanish on a required nonzero input.

### 标零乘积张成的空间余维为一，是否足以实现完整的真假表？

还须检查其他条件。对称性、有效商和保核域条件成立后，零乘积的线性包 L 还须避开 eᵈ 及每个未标零的纯乘积，否则所得泛函会把某个应非零的输入误判为零。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q066) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q066)

## Q067 · How does the zero hyperplane in the symmetric power give the value of P(x)?

For a realizable table set P(e)=1. If L is the span of the zero-labelled products, [eᵈ] is a basis of the one-dimensional quotient. P(x) is the unique scalar c satisfying xᵈ−ceᵈ∈L.

### 恢复了对称幂中的零超平面后，怎样算出 P(x) 的具体值？

对可实现的表，取 P(e)=1。若 L 为标零乘积的张成空间，则 [eᵈ] 是一维商空间的基，P(x) 就是使 xᵈ−ceᵈ∈L 的唯一标量 c。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q067) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q067)

## Q068 · Can different number fields yield the same top-difference zero tests in effective dimension one?

Yes. For P(x)=xᵈ, identify the standard additive bases of ℚ(√2) and ℚ(√3) while preserving 1. Both tables only detect whether some argument is zero, although the fields are nonisomorphic.

### 有效维数为一时，两个不同数域能给出相同的最高差分判零表吗？

能。取 P(x)=xᵈ，把 ℚ(√2) 与 ℚ(√3) 的标准加法基对应并保留 1。两表都只检测是否至少有一个输入为零，尽管这两个域不同构。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q068) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q068)

## Q069 · Which additional comparison recovers scalar multiplication in dimension one?

Compare arbitrary pairs of top mixed differences for equality and require T on the first slot to preserve each equality. For d≥2 in characteristic zero, scaling the second slot gives σ(c)=cσ(1) for the induced reading, forcing T to be scalar.

### 在一维情形，多记录哪种比较可以重新确定标量乘法？

允许比较任意两组最高混合差分是否相等，并要求 T 作用于第一槽后保持每个相等关系。当 d≥2 且特征为零时，在第二槽缩放可推出诱导读数满足 σ(c)=cσ(1)，从而 T 是标量乘法。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q069) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q069)

## Q070 · Do all order-d mixed-difference zero sets determine lower-degree terms?

No. Adding any polynomial of degree below d leaves all d-fold mixed differences unchanged. Normalized uniqueness applies to a homogeneous form of degree d. Lower-degree terms require additional observations.

### 知道所有 d 阶混合差分的零集，还能恢复多项式的低次项吗？

不能。添加任意次数小于 d 的多项式都不会改变 d 阶混合差分。归一化唯一恢复的结论针对 d 次齐次式，低次项需要额外观测。

[AHG-07](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-07#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q070) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q070)

## Q071 · How can one Hankel matrix detect whether the principal ideal Aa is finite-dimensional?

Let A=K[W] be commutative and unital in characteristic zero, with finite-dimensional W containing 1 and a multiplication-separating λ. For independent generic X,Y set cₙ=∑ⱼ₌₀ⁿ λ(aXʲYⁿ⁻ʲ). Then Aa is finite-dimensional exactly when (cᵢ₊ⱼ) has finite rank over K(X,Y).

### 怎样用一个 Hankel 矩阵判断主理想 Aa 是否有限维？

设 A=K[W] 交换含幺，K 特征为零，W 有限维且含 1，λ 分离乘法。对两组独立通用方向 X、Y，取 cₙ=∑ⱼ₌₀ⁿ λ(aXʲYⁿ⁻ʲ)。Aa 有限维当且仅当矩阵 (cᵢ₊ⱼ) 在 K(X,Y) 上秩有限。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q071) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q071)

## Q072 · What role does a multiplication-separating λ play in computing the dimension of a principal ideal?

If λ(bz)=0 for every z implies b=0, then the kernel of b↦(z↦λ(abz)) is precisely Ann(a). The full product-pairing matrix therefore has rank dim A/Ann(a)=dim Aa.

### 读数 λ 分离乘法的条件在主理想维数公式中起什么作用？

若对所有 z 有 λ(bz)=0 就能推出 b=0，则映射 b↦(z↦λ(abz)) 的核恰为 Ann(a)。因此完整乘积配对矩阵的秩等于 dim A/Ann(a)=dim Aa。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q072) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q072)

## Q073 · Why does the generating function for total word length involve two inverses?

Expand (1−tX)⁻¹ and (1−tY)⁻¹ formally in the commutative unital algebra. In their product the coefficient of tⁿ collects every XʲYⁿ⁻ʲ of total degree n. Multiplication by a followed by λ gives cₙ without analytic convergence.

### 总字长数列的生成函数为什么涉及两个逆元？

在交换含幺代数中分别展开 (1−tX)⁻¹ 与 (1−tY)⁻¹。两列相乘后，tⁿ 的系数恰好收集总次数为 n 的全部 XʲYⁿ⁻ʲ。乘以 a 再施加 λ 即得 cₙ，无须解析收敛。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q073) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q073)

## Q074 · Why does the reduced denominator of rational Fₐ(x,y)=λ(ax⁻¹y⁻¹) split as Q(x)R(y)?

In characteristic zero, two differential identities for inverses force any mixed pole factor p to be homogeneous of positive degree in y and satisfy p(x,y+tx)=p(x,y). Then p(x,x)=0, contradicting nonvanishing of the reduced denominator at (1,1).

### 为什么有理函数 Fₐ(x,y)=λ(ax⁻¹y⁻¹) 的既约分母能分离为 Q(x)R(y)？

特征零时，逆元的两个微分恒等式迫使任何混合极点因子 p 对 y 正次齐次，且满足 p(x,y+tx)=p(x,y)。于是 p(x,x)=0，与 Fₐ 在 (1,1) 的既约分母非零矛盾。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q074) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q074)

## Q075 · Why must a finite two-direction Hankel rank be even?

Under the ideal criterion, for a≠0 split A/Ann(a) into local blocks over an algebraic closure. Each block with maximal-ideal nilpotency index h contributes a pole of order h from X and another from Y. Independence prevents cancellation, so the rank is 2∑h. For a=0 it is zero.

### 双方向 Hankel 秩有限时，为什么一定是偶数？

在主理想判据的假设下，若 a≠0，把 A/Ann(a) 在代数闭包上分成局部块。每块极大理想的幂零指数 h 各在 X、Y 两侧给出一个 h 阶极点。独立性防止抵消，秩为 2∑h。a=0 时秩为零。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q075) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q075)

## Q076 · Is the dimension of a principal ideal always half the two-direction Hankel rank?

No. In ℚ[u,v]/(u²,v²), let a=1 and let λ add the constant and uv coefficients. The maximal ideal has nilpotency index 3, giving generic Hankel rank 6, while the ideal dimension is 4.

### 主理想的维数总等于双方向 Hankel 秩的一半吗？

不一定。在 ℚ[u,v]/(u²,v²) 取 a=1，λ 读常数项加 uv 的系数。极大理想的幂零指数为 3，故通用 Hankel 秩为 6，但主理想维数为 4。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q076) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q076)

## Q077 · Given generic Hankel rank 2r, how long must words be to compute the ideal dimension?

In the nonzero finite case of the two-direction criterion, use all generator monomials u and v of length at most r−1 on each side. The rank of (λ(auv)) over the base field equals dim Aa.

### 知道通用 Hankel 秩为 2r 后，计算主理想维数需要多长的词？

在双方向判据的非零有限情形，两侧各取字长至多 r−1 的全部生成元单项式 u、v。矩阵 (λ(auv)) 在基域上的秩就是 dim Aa。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q077) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q077)

## Q078 · Can the word-length cutoff r−1 for the ideal dimension always be lowered by one?

No. For r≥2 use A=K[z]/(zʳ), a=1 and W=span{1,z}, reading the coefficient of zʳ⁻¹. Length r−1 gives a full-rank antidiagonal pairing. Shorter words cannot span the r-dimensional space.

### 主理想维数公式中的字长上界 r−1 能统一减一吗？

不能。对 r≥2，取 A=K[z]/(zʳ)、a=1、W=span{1,z}，读 zʳ⁻¹ 的系数。长度 r−1 给出满秩反对角配对，更短的词无法张成整个 r 维空间。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q078) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q078)

## Q079 · Do all elements generating finite-dimensional principal ideals together form a finite-dimensional space?

Yes in a finitely generated commutative unital K-algebra. These elements form an ideal by closure under addition and arbitrary multipliers. Noetherianity makes it finitely generated, hence a finite sum of finite-dimensional principal ideals.

### 所有生成有限维主理想的元素放在一起，仍然有限维吗？

在有限生成的交换含幺 K 代数中，是。这样的元素对加法及任意乘子封闭，构成理想。诺特性使它由有限多个元素生成，因此是有限多个有限维主理想之和。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q079) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q079)

## Q080 · Does a temporary rank plateau in a finite Hankel prefix certify a finite-dimensional ideal?

No such conclusion follows from a plateau alone. The criterion uses the full infinite matrix over two independent sets of indeterminates. The finite cutoff presupposes a known generic rank 2r, which may instead be computed from finite-dimensional multiplication matrices.

### 有限前缀中的 Hankel 秩暂时停止增长，能断言整个主理想有限维吗？

不能据此断言。判据使用两组独立不定元上的完整无限矩阵。有限截断公式以已经确定的通用秩 2r 为前提，有限维乘法矩阵可以另行提供这一信息。

[AHG-08](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-08#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q080) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q080)

## Q081 · How can one isolate the layer of dimension d among components of different dimensions?

In a finite-type commutative unital ℚ-algebra A, put in F_d all a for which the support of Aa has dimension at most d. Use F_d/F_{d−1}. After a general d-dimensional linear projection and extension to its fraction field, lower layers vanish, so F_d gives the same module.

### 怎样从不同维数的分量中单独取出 d 维层？

在有限型交换含幺 ℚ 代数 A 中，令 F_d 收集使 Aa 的支撑维数至多为 d 的元素 a。取 F_d/F_{d−1}。经一般 d 维线性投影并换到投影的分式域后，低维层消失，直接用 F_d 也得到同一模。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q081) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q081)

## Q082 · How is local multiplicity defined at an embedded associated prime in the diagonal formula?

In Aₚ take all elements killed by some power of p. The length of this submodule is μₚ, the length of zeroth local cohomology. The entire local ring at an embedded prime need not have finite length.

### 在嵌入素理想处，怎样定义对角公式里的局部重数？

在局部环 Aₚ 中取被某次 p 幂消去的全部元素。这个子模的长度为 μₚ，即零次局部上同调的长度。整个 Aₚ 在嵌入素处可能不是有限长度模。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q082) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q082)

## Q083 · Why are the weights in the diagonal dimension formula embedding degrees?

Fix the affine embedding and a general rational linear projection to d dimensions for the d-dimensional components. The degree of each function field over the projection field L equals its projective-closure degree Δₚ. Separability gives Δₚ geometric points after extension to an algebraic closure.

### 为什么对角维数公式中的权重是嵌入次数？

固定仿射嵌入，对 d 维分量作一般的 d 维有理线性投影。其函数域在投影分式域 L 上的次数等于射影闭包的次数 Δₚ。扩到代数闭包后，可分性使该分量贡献 Δₚ 个几何点。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q083) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q083)

## Q084 · What power of the slot-difference ideal suffices for the diagonal quotient of j tensor copies?

Let h>0 be the dimension over L of the projected layer module M. Generate Jⱼ by differences of generators from the first slot. Quotienting by its power 1+j(h−1) suffices. This is a sufficient bound. For h=0 take the zero space.

### 对 j 份张量取对角商时，槽差理想要取到多少次幂？

设一般投影后的层模 M 在 L 上的维数为 h>0。以各槽相对第一槽的生成元差生成 Jⱼ，取模 Jⱼ 的 1+j(h−1) 次幂即可。这是充分界。h=0 时直接取零空间。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q084) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q084)

## Q085 · Why does quotienting by a power of slot differences retain only blocks over the same geometric point?

After scalar extension, some slot difference acts on each mixed-point block as a nonzero scalar plus a nilpotent, hence invertibly. On a same-point block, each expanded term of length 1+j(h−1) has h maximal-ideal factors in one slot and vanishes, where h is the projected layer dimension.

### 为什么槽差幂商只保留各槽属于同一几何点的块？

扩到代数闭包后，异点块上某个槽差是非零标量加幂零算子，因此可逆。同点块上的槽差乘积展开后，长度达到 1+j(h−1) 时每项至少有一槽受到 h 次极大理想作用，从而为零，其中 h 为投影层维数。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q085) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q085)

## Q086 · How many diagonal quotient dimensions suffice to determine the multiplicity distribution?

For a fixed layer, Nⱼ=∑ₚ Δₚ μₚʲ. Set h=N₁. The first h moments determine the weighted product of factors (1−μₚz), each raised to Δₚ, by its formal logarithm and degree bound h. Equal multiplicities contribute combined degrees.

### 只知道对角商的维数，前多少项足以确定重数分布？

固定维数层后有 Nⱼ=∑ₚ Δₚ μₚʲ，取 h=N₁。以形式对数反演前 h 项即可确定各因子 (1−μₚz) 的加权乘积，其中因子指数为 Δₚ，总次数至多 h。相同重数的次数会合并。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q086) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q086)

## Q087 · If every diagonal dimension equals 2, can one determine the number of components over ℚ?

No. Two reduced rational points and one reduced point with quadratic residue field both give Nⱼ=2. Unlabelled dimensions reveal only a total degree of 2 at multiplicity 1.

### 如果各阶对角维数都是 2，能确定有几个有理分量吗？

不能。两个约化有理点与一个约化二次域点均给出 Nⱼ=2。无标记维数只看出重数 1 对应的合计次数为 2。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q087) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q087)

## Q088 · How can all first-order traces with multipliers yield the higher diagonal traces?

Keep the operations of the projected algebra B. Quotient by all a with T₁(ab)=0 for every b to get a product of fields E. The equations Tr_L(m_{ua})=T₁(a), with m denoting multiplication on E, determine a unique multiplicity element u. Then Tⱼ(a)=T₁(uʲ⁻¹a).

### 有了所有带乘子的一阶迹，怎样求高阶对角迹？

保留投影代数 B 的运算，将 B 商去满足所有 T₁(ab)=0 的 a，得到域的直积 E。解 Tr_L(m_{ua})=T₁(a) 得唯一重数元 u，其中 m 表示在 E 上乘法。于是 Tⱼ(a)=T₁(uʲ⁻¹a)。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q088) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q088)

## Q089 · With generator matrices on an h-dimensional layer, how can one certify that the whole image algebra is spanned?

For h>0 start with the identity and extend the span of products by word length. Equality of consecutive spans makes the space stable under all generators. The image algebra has dimension at most h², so length h²−1 suffices.

### 给定 h 维层上的生成矩阵，怎样保证已张成整个像代数？

当 h>0 时从单位矩阵开始，按字长扩大乘积的线性包。若相邻两层相同，乘每个生成元都不再扩大该空间。像代数维数至多 h²，所以字长 h²−1 足够。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q089) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q089)

## Q090 · What does the embedded point of ℚ[x,y]/(x³,xy) contribute to diagonal dimensions?

The zero-dimensional layer is spanned by x and x². Multiplication by x is a nilpotent Jordan block of size two, and y acts by zero. The point has degree 1 and multiplicity 2, so its layer has j-th diagonal dimension 2ʲ.

### 环 ℚ[x,y]/(x³,xy) 中的嵌入点会给对角维数带来什么贡献？

零维层由 x 和 x² 张成，x 的作用是二阶幂零 Jordan 块，y 作用为零。该点的次数为 1、重数为 2，因此零维层的第 j 个对角维数为 2ʲ。

[AHG-09](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-09#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q090) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q090)

## Q091 · What is the minimum determinant of a positive definite form dominating the norm height on a number field order?

For a full order R in a degree d number field, impose g[x]≥d|N(x)|^{2/d} for all x∈R. In an integral basis of R the minimum is |disc R|, attained by g₀[x]=∑ᵥ dᵥ|xᵥ|² with weights 1 at real and 2 at complex places.

### 数域整阶上支配范数高度的正定型，其行列式最小值是多少？

设 R 是 d 次数域中的满秩整阶，要求所有 x∈R 满足 g[x]≥d|N(x)|^{2/d}。在 R 的整基下，最小值是 |disc R|，由 g₀[x]=∑ᵥ dᵥ|xᵥ|² 达到，实位权重为 1，复位为 2。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q091) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q091)

## Q092 · Why can cross terms between archimedean places never lower the determinant bound?

Use real coordinates with each complex pair scaled by √2. Write H⁻¹=LLᵀ for the admissible form, with L lower triangular and positive on the diagonal. Choose signs row by row so y=Lε has |yᵢ|≥Lᵢᵢ. Then g[x]=d and 1≥|N(x)|²≥∏yᵢ²≥1/det H.

### 允许不同无穷位之间出现交叉项，为什么也不能降低度量的行列式下界？

在复坐标按 √2 缩放的实坐标中，写容许型矩阵的逆为 H⁻¹=LLᵀ，L 下三角且对角为正。逐行选符号使 y=Lε 满足 |yᵢ|≥Lᵢᵢ。此时 g[x]=d，故 1≥|N(x)|²≥∏yᵢ²≥1/det H。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q092) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q092)

## Q093 · When does the minimum determinant for a number field order R equal |disc O|[O:𝔣]?

Let O be the maximal order and 𝔣 the conductor. The ratio is [O:R]²/[O:𝔣]=∏ₚ p^{Gₚ} with all Gₚ≥0. Equality means every Gₚ vanishes, equivalently the trace dual ω=R# is an invertible fractional R-ideal.

### 数域整阶 R 的最小行列式何时恰等于 |disc O|[O:𝔣]？

设 O 为最大整阶，𝔣 为导子。两量之比为 [O:R]²/[O:𝔣]=∏ₚ p^{Gₚ}，各 Gₚ≥0。取等当且仅当所有 Gₚ=0，等价于迹对偶 ω=R# 是可逆分式 R 理想。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q093) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q093)

## Q094 · Does the series Z_ω(s) for the trace dual ω count all its finite-index R-submodules?

Only full-rank invertible fractional R-ideals I contained in ω contribute, each with weight [ω:I]^{−s}. For a number field order R the series converges absolutely for Re(s)>1.

### 迹对偶格 ω 对应的 Z_ω(s) 是否计入它的所有有限指数 R 子模？

只计 ω 内满秩且可逆的分式 R 理想 I，每项权重是 [ω:I]^{−s}。对数域整阶 R，这一级数在 Re(s)>1 绝对收敛。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q094) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q094)

## Q095 · What reflection law survives for the invertible-ideal zeta function of an order with noninvertible trace dual ω?

For both M=R and M=ω, complete Z_M(s) with |disc R|^{s/2} and the same archimedean gamma factor of the number field. After meromorphic continuation one has Λ_R(s)=Λ_ω(1−s).

### 当迹对偶 ω 不可逆时，整阶的可逆理想 ζ 函数还有怎样的反射关系？

对 M=R、ω，均以 |disc R|^{s/2} 和同一数域的无穷位伽马因子完成 Z_M(s)。亚纯延拓后仍有 Λ_R(s)=Λ_ω(1−s)。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q095) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q095)

## Q096 · How does the index-one term show that self-reflection forces invertibility of the trace dual?

Self-reflection of Λ_R and paired reflection for R and ω give Z_R=Z_ω. As real s tends to positive infinity, R itself contributes 1 on the left. The only possible invertible ideal of index one in ω is ω itself, so it must be invertible.

### 如何仅用指数为一的理想判定自反射蕴含迹对偶可逆？

Λ_R 的自反射和 R、ω 的成对反射推出 Z_R=Z_ω。令实数 s 趋于正无穷，R 侧仅余 R 本身，值为 1。ω 侧若要有指数一的可逆理想，只能是 ω 自身可逆。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q096) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q096)

## Q097 · What is the annihilator of R/aO under the trace character pairing on the local conductor quotient O/aO?

At p write the conductor as aO, O#=b⁻¹O and ω=R#. Applying an additive character with kernel ℤₚ to Tr(xy/(ab)) gives a perfect pairing. The annihilator is abω/aO of size [O:R].

### 在局部导子商 O/aO 上，R/aO 关于迹字符配对的消灭子是什么？

在 p 处写导子为 aO，O#=b⁻¹O，ω=R#。将 Tr(xy/(ab)) 代入核为 ℤₚ 的加法特征便得完美配对，消灭子是 abω/aO，阶为 [O:R]。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q097) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q097)

## Q098 · What multiplicative volume is occupied by all generators of one local invertible ideal?

Over a semilocal order R a full-rank invertible ideal is xR with every component of x nonzero. Its generators form xR×. Normalizing the multiplicative volume of O× to 1 gives the orbit volume 1/[O×:R×].

### 局部计数时，同一个可逆理想的所有生成元占多大乘法体积？

在半局部整阶 R 中，满秩可逆理想写成 xR，x 各分量非零。其生成元恰为 xR×。若 O× 的乘法体积归一为 1，则该轨道的体积为 1/[O×:R×]。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q098) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q098)

## Q099 · How do the two correction polynomials transform after removing the Euler factor of the maximal order?

At p let t=p^{−s}, δ=vₚ[O:R] and fᵢ be the residue degrees. For M=R or ω set Q_M(t)=Z_{M,p}(t)∏ᵢ(1−t^{fᵢ}). Then Q_R(t)=p^δ t^{2δ}Q_ω(1/(pt)).

### 剔除最大整阶的局部 Euler 因子后，两个修正多项式怎样互换？

在 p 处令 t=p^{−s}，δ=vₚ[O:R]，fᵢ 为各支剩余次数。对 M=R、ω 置 Q_M(t)=Z_{M,p}(t)∏ᵢ(1−t^{fᵢ})，则 Q_R(t)=p^δ t^{2δ}Q_ω(1/(pt))。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q099) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q099)

## Q100 · Must the local conductor defect G equal the lowest degree of the trace-dual correction polynomial Q_ω?

No. For the order of triples in ℤ₂³ whose coordinates agree modulo 2, G=1 while Q_ω(t)=3t²−6t³+4t⁴ starts in degree 2.

### 局部导子缺额 G 一定等于迹对偶修正多项式 Q_ω 的最低次数吗？

不一定。取 ℤ₂³ 中三个坐标模 2 同余的整阶，G=1，而 Q_ω(t)=3t²−6t³+4t⁴，最低次数是 2。

[AHG-10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/theorems/AHG-10#proof) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q100) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q100)

## Q101 · Why can dropping an expression with zero reading change a later product?

In the dual numbers, let ε²=0 and λ(1)=λ(ε)=1. Then λ(1−ε)=0, yet λ(ε(1−ε))=1. Substitution requires a relation that vanishes in every multiplicative context.

### 一个表达式的读数为零，为什么不能在后续乘法中删掉它？

在双数代数中令 ε²=0，λ(1)=λ(ε)=1。此时 λ(1−ε)=0，却有 λ(ε(1−ε))=1。只有在所有乘法背景下读数都为零的关系才能安全代入。

[AHG-M01 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q101) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q101)

## Q102 · Can one fixed mixed directional derivative recover a smooth log-homogeneous potential?

Yes, up to an additive constant. Take a nonempty open convex cone Ω strictly contained in a finite-dimensional real vector space. Fix m≥1 directions in Ω and know the mixed derivative at every point of Ω. One base value then fixes the potential.

### 只测一组固定方向的混合导数，能恢复整个光滑对数齐次势吗？

可以，差一个加法常数。设势定义在有限维实空间的非空开凸锥 Ω 上，Ω 不等于全空间。固定 m≥1 个锥内方向，须知道该混合导数在整个锥上的值。选定一个基点值即可恢复势。

[AHG-M01 · p. 24](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=24) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q102) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q102)

## Q103 · How many independent coefficients survive truncation at order r at one real character?

In the continuous observation algebra of smooth potentials, let 𝔪 be the character kernel and k the number of section coordinates. The quotient modulo 𝔪^(r+1) is the polynomial algebra in k variables truncated through degree r. It has dimension binomial(k+r,k).

### 在一个实特征处截断到 r 阶，能保留多少个独立系数？

对光滑势的连续观测代数，令 𝔪 为该特征的核，截面有 k 个坐标。模 𝔪^(r+1) 的商同构于 k 元多项式截断到总次数 r 的代数，维数为二项式系数 C(k+r,k)。

[AHG-M01 · p. 33](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=33) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q103) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q103)

## Q104 · How can distinct sums with nonnegative repetitions reveal rational rank?

For a finite list U in a torsion-free abelian group, repeat each entry independently from 0 to L times and count distinct sums N_U(L). The limit of log N_U(L)/log(L+1) is the dimension of the span of U after tensoring the group with ℚ.

### 如何通过非负整数重复的不同结果数求有理秩？

对无挠阿贝尔群中的有限表 U，各项独立重复 0 到 L 次，记不同和数为 N_U(L)。则 log N_U(L)/log(L+1) 的极限等于 U 在群有理化后张成空间的维数。

[AHG-M01 · p. 64](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=64) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q104) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q104)

## Q105 · How do dimension and degree change across scalar realizations of one zero table?

Fix finitely many generators. If the rational rank s of the readings is finite, every separating realization has the Krull dimension of the rational model. For projective closure degrees, the model degree Δ₀ and realization degree Δ satisfy Δ₀/s≤Δ≤Δ₀.

### 同一张判零表换一个标量实现，几何维数和次数会怎样变化？

固定有限组生成元，若读数的有理秩 s 有限，则各分离实现的 Krull 维数都等于有理模型的维数。设该模型的射影闭包次数为 Δ₀，则实现的次数 Δ 满足 Δ₀/s≤Δ≤Δ₀。

[AHG-M01 · p. 64](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=64) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q105) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q105)

## Q106 · Does recovering higher mixed moments require more interpolation nodes?

In a reduced commutative unital ℚ-algebra of dimension n, take λ(x)=Tr(m_{x/E}) with E invertible and λ(1)=1. For a product w of any order, det(I+t m_{w/E})² has degree at most 2n and constant term 1. Values at t=1,…,2n give half its derivative at zero, λ(w).

### 混合矩的阶数升高时，有限反演所需的采样点也要增加吗？

在 n 维约化交换含幺有理代数中，设 λ(x)=Tr(m_{x/E})，E 可逆且 λ(1)=1。令 w 为任意阶方向乘积。多项式 det(I+t m_{w/E})² 次数至多 2n，常数项为 1，取 t=1,…,2n 就能求出在零点的一阶导数，除以 2 即得 λ(w)。

[AHG-M01 · p. 96](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=96) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q106) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q106)

## Q107 · If the nilradical has dimension r, how many extra readings determine the functional?

Given a finite-dimensional commutative unital ℚ-algebra B and Euler element E admitting a compatible normalized separating functional, exactly r−1 suitably chosen fixed linear readings suffice and are necessary for r≥1. Use representatives of a basis of B/(EB+ℚ1).

### 幂零根维数为 r 时，还要补充多少个读数才能确定原泛函？

设有限维交换含幺有理代数 B 和欧拉元 E 已知，且存在相容的归一化分离泛函。若 r≥1，恰需 r−1 个适当选取的固定线性读数。可取商空间 B/(EB+ℚ1) 的一组基的代表。

[AHG-M01 · p. 97](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=97) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q107) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q107)

## Q108 · How do second and third derivatives recover t²=2 in the quadratic example?

For f(x+yt)=½log(x²−2y²), put g=−D²f and C=½D³f at the unit. In the basis 1,t the matrix of g is diag(1,2). Insert t²=a+bt into g(t²,w)=C(t,t,w). Testing w=1,t gives a=2 and 2b=0.

### 在二次域例子里，怎样从二阶和三阶微分读出 t²=2？

对 f(x+yt)=½log(x²−2y²)，在单位处令 g=−D²f、C=½D³f。基 1,t 下 g 的矩阵是 diag(1,2)。将 t²=a+bt 代入 g(t²,w)=C(t,t,w)，分别取 w=1,t 得 a=2、2b=0。

[AHG-M01 · p. 102](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=102) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q108) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q108)

## Q109 · Why does every positive diagonal layer of ℤ[√2] have eight elements?

Take R=ℤ[t] with t=√2. The kernel J of multiplication R⊗ℤR→R is free as a left R-module on δ=t⊗1−1⊗t, and δ²=2tδ. Thus Jʲ/J^(j+1) is isomorphic to R/(2t) of order eight for j≥1.

### 为什么 ℤ[√2] 的每个正阶对角层都有 8 个元素？

令 R=ℤ[t]，t=√2。乘法映射 R⊗ℤR→R 的核 J 由 δ=t⊗1−1⊗t 作为左 R 模自由生成，且 δ²=2tδ。因此 j≥1 时 Jʲ/J^(j+1) 同构于 R/(2t)，阶为 8。

[AHG-M01 · p. 103](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=103) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q109) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q109)

## Q110 · Why is the global height of the quadratic unit 1+√2 half of log(1+√2)?

It is an algebraic integer, so every finite contribution vanishes. Of the two real conjugates 1+√2 and 1−√2, only the first has absolute value greater than 1. Dividing the sum by the field degree 2 gives ½log(1+√2).

### 二次单位 1+√2 的全局高度为什么是 log(1+√2) 的一半？

它是代数整数，所有有限位贡献为零。两个实共轭为 1+√2 和 1−√2，只有前者的绝对值超过 1。把贡献之和除以域次数 2，得到 ½log(1+√2)。

[AHG-M01 · p. 103](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M01/Arithmetic-Height-Geometry.pdf#page=103) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q110) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q110)

## Q111 · When is a zero table based only on nonnegative repetitions realizable?

Let P₊ be the commutative polynomials with nonnegative integer coefficients, Z₊ those reading zero, and U the ℚ-span of Z₊. A normalized realization over a characteristic-zero field with separating multiplication pairing exists exactly when 1∉Z₊ and U∩P₊=Z₊.

### 只允许非负整数重复时，怎样判断一张判零表能否实现？

在交换模型中，令 P₊ 是非负整数系数多项式集，Z₊ 是判零子集，U 是 Z₊ 的有理张成。存在特征零域上的归一化、乘法配对分离的实现，当且仅当 1∉Z₊ 且 U∩P₊=Z₊。

[AHG-M02 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q111) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q111)

## Q112 · When do positive zero tests uniquely determine all signed comparisons?

For a realizable commutative table, at most one monomial may be absent from every nonnegative sum with zero reading. If two such monomials u,v exist, adjoining u−v to the rational span of positive zero relations changes the signed kernel while preserving the positive table.

### 哪些正重复判零表能唯一确定所有带减法的比较？

对可实现的交换判零表，恰好要求从未在任何正零和中出现的单项式至多有一个。若有两个这样的单项式 u,v，加入关系 u−v 会改变有符号核，同时保持正零表。

[AHG-M02 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q112) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q112)

## Q113 · When can a field inside the zero-test model serve as the reading field?

In the canonical visible algebra A, let H be the reading kernel and C={c∈A∶cH⊆H}. A normalized reading linear over an internal field with kernel H exists exactly when C is a field and A=H⊕C additively. The reading is projection onto C along H.

### 判零模型内部何时存在一个能作为读数值域的域？

在规范可见代数 A 中，令 H 为读数核，C={c∈A∶cH⊆H}。存在核为 H 的归一化内在域线性读数，当且仅当 C 是域且 A=H⊕C 为加法直和。此时读数就是沿 H 到 C 的投影。

[AHG-M02 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q113) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q113)

## Q114 · What does the count ratio reveal after appending an integer combination to a word list?

Append the combination with coefficients v and count distinct sums Cᵥ(R) with coefficient Euclidean norm at most R. Then (Cᵥ(R)/C₀(R))²−1 tends to vᵀΠv, where Π projects orthogonally onto the row space of the reading matrix in a lattice basis. Its rational kernel gives all rational zero relations.

### 给词表多加一个整数线性组合，计数比能告诉我们什么？

把由 v 给出的组合作为附加项，令 Cᵥ(R) 统计系数欧氏范数至多 R 的不同和。则 (Cᵥ(R)/C₀(R))²−1 趋于 vᵀΠv，其中 Π 是读数坐标矩阵行空间的正交投影。其有理核给出词表的全部有理零关系。

[AHG-M02 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q114) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q114)

## Q115 · How many counting heights suffice to recover all rational relations on N words?

At most 1+N(N+1)/2 exact values suffice. Sample at 0, each coordinate vector eᵢ and each eᵢ+eⱼ for i<j. The single directions determine the projection diagonal and polarization of the pair sums gives the off-diagonal entries.

### 有 N 项的词表，恢复全部有理关系需要测多少个计数高度？

至多 1+N(N+1)/2 个精确值。测 0、各坐标向量 eᵢ 及每个 i<j 的 eᵢ+eⱼ 所对应的高度。单项给出投影矩阵的对角元，两项和通过极化给出非对角元。

[AHG-M02 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q115) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q115)

## Q116 · If the visible algebra has dimension at most n, how long must words be for reconstruction?

For n≥1, retain all monomials of length at most 2n−1 and their exact relation-counting heights. They determine the full marked zero-test model. This uniform length bound is sharp even for a single generator.

### 已知可见代数维数至多为 n，词要取多长才足以重建？

对 n≥1，取所有长度至多 2n−1 的单项式并保留精确的关系计数高度，就能确定整个带标记判零模型。这是最小的通用长度上界，即使只有一个生成元也不能统一降一阶。

[AHG-M02 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q116) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q116)

## Q117 · Why can finitely many yes-or-no tests fall short even in dimension one?

Take the identity reading on ℚ and an unknown rational mark a. Each comparison asks whether p(a)=0. A negative answer for a nonzero polynomial rules out only finitely many values. No adaptive procedure with a fixed query bound can identify every rational a.

### 为什么代数只有一维，有限次是非判零仍可能不够？

设有理数域中的标记 a 未知，读数为恒等映射。每次比较只问 p(a)=0。每个非零有理多项式仅排除有限个可能值，因此任何预设次数上限的自适应询问都不能保证识别任意 a。

[AHG-M02 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q117) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q117)

## Q118 · Can changing a generator in ℚ alter the torsion of successive word lattices?

Yes. For a prime p and mark x=1/p, words of length at most q span L_q=p^(−q)ℤ. For q≥1, L_q/L_{q−1} has order p. With x=1 every lattice is ℤ and each quotient has order one.

### 在 ℚ 中换一个生成元，相邻整数词格的挠群会改变吗？

会。取素数 p 和标记 x=1/p，长度至多 q 的词生成 L_q=p^(−q)ℤ。对 q≥1，L_q/L_{q−1} 的阶为 p。改取 x=1 时所有词格均为 ℤ，商群的阶恒为 1。

[AHG-M02 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q118) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q118)

## Q119 · How can two ordinary spectral height values detect nilpotence?

In a nonzero finite-dimensional commutative unital ℚ-algebra, let H(x) be the ordinary spectral height of multiplication by x. Then x is nilpotent exactly when H(x)=H(2x)=0. If H(x)=0, H(2x)/log 2 is the fraction of nonzero eigenvalues counted with multiplicity.

### 普通谱高度只取两次值，怎样判断一个元素是否幂零？

对非零有限维交换含幺有理代数，取 H(x) 为乘法算子的普通谱高度。x 幂零当且仅当 H(x)=H(2x)=0。若 H(x)=0，则 H(2x)/log 2 等于非零特征值按重数计的比例。

[AHG-M02 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q119) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q119)

## Q120 · Does ordinary height determine the original zero-test reading even in a number field?

No. In ℚ[t]/(t²−2), both λ₀(a+bt)=a and λ₁(a+bt)=a−b are normalized and separating. They give the same ordinary height everywhere because multiplication is unchanged, yet only λ₀ vanishes on t.

### 即使代数是数域，普通高度能唯一确定原来的判零读数吗？

不能。在 ℚ[t]/(t²−2) 上，λ₀(a+bt)=a 和 λ₁(a+bt)=a−b 都归一且分离。它们使用相同的乘法，普通高度处处相同，却只有 λ₀ 把 t 判为零。

[AHG-M02 · p. 12](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-M02/Height-Reconstruction.pdf#page=12) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q120) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q120)

## Q121 · Does increasing the multiplicities of linear factors change the divisibility threshold of a form?

For a nonzero integral form Q of positive degree splitting completely over the algebraic closure, b(Q) counts distinct linear factors up to scaling, regardless of multiplicity. It is the least positive b such that for any b+1 distinct integer vectors with nonzero values, the gcd of their values divides the product of Q(xᵢ−xⱼ) over all pairs.

### 给齐次多项式的线性因子增加重数，会改变整除阈值吗？

对非零正次整系数齐次式 Q，若在代数闭包上完全线性分裂，阈值 b(Q) 只计不同线性因子，成比例者算一个。它是使任意 b+1 个互异整数点的非零取值的最大公因数整除全部两两差值 Q(xᵢ−xⱼ) 之积的最小正整数 b。

[AHG-R01 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q121) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q121)

## Q122 · Can a fixed positive integer multiplier on the right of the divisibility formula lower the required point count?

No. For a nonzero integral form of positive degree, sets of zeros modulo primes whose pairwise differences avoid the zero set give the necessary lower bounds at infinitely many primes. Excluding the finitely many prime divisors of the multiplier leaves those bounds intact.

### 在整除公式右边允许乘一个固定正整数，能降低所需点数吗？

不能。对正次非零整系数齐次式，可在无穷多个素数上选出一组模素数零点，使任意两点之差都落在零集外，从而给出所需下界。避开固定乘数的有限个素因子后，仍能得到同一下界。

[AHG-R01 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q122) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q122)

## Q123 · Why do three quartic examples have divisibility thresholds 2, 4 and infinity?

For (x²+y²)², x⁴+y⁴ and (x²+y²+z²)², the third partial derivatives of log∣Q∣ have rational-function ranks 2, 4 and 10. The first two forms have two and four distinct linear factors respectively. The third contains an absolutely irreducible quadratic factor.

### 同为四次式，为什么三个例子的整除阈值分别是 2、4 和无穷？

对 (x²+y²)²、x⁴+y⁴ 和 (x²+y²+z²)²，log∣Q∣ 的三阶偏导数作为有理函数的秩依次为 2、4、10。前两式分别有两个和四个不同线性因子，第三式含绝对不可约二次因子。

[AHG-R01 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q123) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q123)

## Q124 · Why use a limsup to recover the threshold from counts of zeros modulo primes?

Take Q=(x²+y²)². Among zeros modulo p, the largest set whose pairwise differences avoid the zero set has size 2 for p≡1 mod 4 and 1 for p≡3 mod 4. Both classes contain infinitely many primes, so the ordinary limit fails and the limsup is 2.

### 从模素数零点数恢复阈值，为什么要取上极限？

取 Q=(x²+y²)²。在模 p 的零点中，取一个任意两点之差都落在零集外的最大集合。其大小在 p≡1 mod 4 时为 2，在 p≡3 mod 4 时为 1。两类素数均有无穷多个，故普通极限不存在，上极限为 2。

[AHG-R01 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q124) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q124)

## Q125 · Can repeated diagonal moments distinguish two components of equal generic length?

No, given only numerical moments for the top-dimensional components. The jth moment weights each component’s embedded degree and vertical coefficient at a prime by ℓᵢʲ. Components of equal generic length ℓᵢ contribute only totals. Lower dimensions require separate localization.

### 多重对角的矩能区分泛点长度相同的两个分量吗？

只保留顶维分量的数值矩时不能。第 j 阶矩以 ℓᵢʲ 加权各分量的嵌入次数和素数处的竖直系数。相同长度 ℓᵢ 的分量只能得到合计值，低维分量还需另行局部化。

[AHG-R01 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q125) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q125)

## Q126 · Why does the stable diagonal length 41 exceed the discriminant valuation of the normalization in the degree-six example?

In this rank-six example over a complete discrete valuation ring, n≥14 suffices for stability. The length is (5+6)+(10+2)+(12+2+4). The normalization contributes discriminant valuation 11, the gap between order and normalization contributes 12, and the generic power basis adds 18.

### 六次算例中的稳定对角长度 41 为什么比正规化的判别式赋值大？

在这个完备离散赋值环上的六次算例中，n≥14 已足以稳定。长度分为 (5+6)+(10+2)+(12+2+4)。正规化的判别式赋值为 11，另有整阶与正规化之差贡献的 12，以及通用幂基贡献的 18。

[AHG-R01 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q126) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q126)

## Q127 · Must the four exponents used to test a polynomial of degree at most two in ℝ[t] be consecutive?

No. A fixed normalized real linear functional λ exists such that, for deg a≤2 and any nonconstant linear u, vanishing of λ(auⁿ) at any four distinct nonnegative integers n forces a=0. This depends on the choice of functional.

### 在 ℝ[t] 中用四个幂次的读数判别多项式是否为零，幂次必须连续吗？

无需连续。存在一个固定的归一化实线性泛函 λ，使得当 deg a≤2、u 为非常数一次多项式时，只要在任选四个互异非负整数 n 处均有 λ(auⁿ)=0，就能推出 a=0。此结论依赖所选泛函。

[AHG-R01 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q127) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q127)

## Q128 · How does binary expansion show that the counting height of 2 is log 2?

In ℚ with basis 1, use powers of 2 from degree 0 through q and bound the sum of absolute coefficients by H=(q+1)². Binary expansion gives at least 2^q distinct values. The magnitude bound gives at most 2H·2^q+1. Hence log N_q/q tends to log 2.

### 怎样用二进制展开证明 2 的计数高度是 log 2？

在 ℚ 中用基 1 和 2 的零次至 q 次幂，系数绝对值之和至多 H=(q+1)²。二进制展开至少给出 2^q 个不同值，绝对值上界给出至多 2H·2^q+1 个值。故 log N_q/q 趋于 log 2。

[AHG-R01 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q128) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q128)

## Q129 · Does a uniform cost bound for all truncated moment systems guarantee an actual division solution?

Yes. Assume a separating multiplication pairing on a real commutative algebra, powers of u separating elements, and cost given by the gauge of a fixed nonempty weakly compact absolutely convex set. Uniformly bounded minimum costs for λ((p−dy)uᵏ)=0 with 0≤k≤n give a finite-cost solution dy=p by nested compactness.

### 各阶截断矩方程组都能以一致有界的代价求解，能推出真正的除法解吗？

可以。设实交换代数的乘法配对分离，u 的各次幂能分离元素，代价由固定非空弱紧绝对凸集的规范给出。若各阶方程 λ((p−dy)uᵏ)=0（0≤k≤n）的最小代价一致有界，则嵌套闭集的交给出有限代价的解 dy=p。

[AHG-R01 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q129) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q129)

## Q130 · How do the conductor and order index test self-reflection of the invertible-ideal counting function?

For an order R in a number field with ring of integers O and conductor 𝔠, compute Gₚ=2vₚ([O:R])−vₚ([O:𝔠]) at each prime p. Vanishing of all Gₚ is equivalent both to invertibility of the trace dual and to invariance of the completed full-rank invertible-ideal series under s↦1−s.

### 怎样利用导子和整阶指数判别可逆理想计数函数的自身反射？

设 R 是数域整阶，O 是全整数环，𝔠 是导子。对每个素数 p 算 Gₚ=2vₚ([O:R])−vₚ([O:𝔠])。所有 Gₚ 为零等价于迹对偶可逆，也等价于完备化的满秩可逆理想级数在 s↦1−s 下不变。

[AHG-R01 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R01/Ten-Formulas.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q130) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q130)

## Q131 · Why does the recovered point set contain twice a full lattice?

The coordinates S span ℚᵈ and interpolation bounds all denominators by divisors of m!, so Λ=ℤS is a full lattice. Two reflections translate by twice a point difference. Hence S+2Λ=S and 0∈S imply 2Λ⊆S.

### 为何从高度表恢复的点集包含一个满格的两倍？

坐标集 S 张满 ℚᵈ，插值使各坐标分母整除 m!，故 Λ=ℤS 是满格。两次反射给出任意两点之差的两倍平移。于是 S+2Λ=S，且 0∈S，所以 2Λ⊆S。

[AHG-R02 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q131) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q131)

## Q132 · How can integer squares in the origin column force the entire form Q to be a polynomial square over ℚ?

For m=2d, Q(ε)=1 and fixed v∈2Λ in the full lattice, expand √Q(nε+v) along positive even n. The polynomial part has bounded denominators and the error tends to zero. Integrality forces equality eventually. Square, set n=0 and use lattice density.

### 为何原点列是整数平方就能推出齐次式 Q 本身是有理多项式的平方？

在 m=2d、Q(ε)=1 和满格条件下，固定 v∈2Λ。沿正偶数 n 展开 √Q(nε+v)，其多项式部分分母有界，余项趋于零。整数性使余项最终为零。平方后取 n=0，再用格点稠密性即可。

[AHG-R02 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q132) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q132)

## Q133 · How many essential variables must a nonlinear irreducible complex form have?

At least three. The essential variable count is the complex dimension spanned by the first partial derivatives, or the codimension of the directional derivative kernel. Forms in one or two variables split into linear factors over ℂ.

### 非线性复不可约齐次式最少需要几个本质变量？

至少三个。本质变量数是各偏导数张成空间的复维数，也等于方向导数核的余维。若只有一两个变量，复齐次式会分裂为线性因子。

[AHG-R02 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q133) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q133)

## Q134 · How does the 3t−3 dimension bound survive when the normalized normal map has differential rank at most one?

For an irreducible nonlinear complex form in t essential variables, outer squares of normalized normals span t dimensions in the first column. Outer squares of tangent derivatives contribute at least 2t−3 dimensions with zero first column. The bounds add.

### 当归一化法向量映射的微分秩至多为一时，如何得到 3t−3 维下界？

对有 t 个本质变量的非线性复不可约齐次式，归一化法向量的外积提供 t 维首列。切向导数的外积在首列为零的子空间中再提供至少 2t−3 维，两部分可相加。

[AHG-R02 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q134) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q134)

## Q135 · How is double counting avoided when conjugate factors share essential variables?

For a rational form without nonzero rational zeros, add nonlinear conjugate factors in turn. A t-dimensional space meeting the previous span in dimension b contributes at least 2(t−b) new matrix directions. One orbit spans d dimensions, giving rank at least 2d.

### 共轭因子的本质变量有重叠时，如何避免重复计算秩？

在无非零有理零点的有理齐次式中，逐个加入非线性共轭因子。若新空间维数为 t，与旧空间交维为 b，则只计至少 2(t−b) 个新矩阵方向。一个轨道张满 d 维，故总秩至少为 2d。

[AHG-R02 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q135) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q135)

## Q136 · Can the number-field criterion be relaxed from r<2d to r≤2d?

No. On ℤ³, evaluate (x³+2y³+4z³)² at point differences. The resulting table meets the sequence and square conditions but has d=3 and r=6. It admits no squared field-norm realization in any degree.

### 能把数域判据中的 r<2d 放宽为 r≤2d 吗？

不能。在 ℤ³ 上，把两点之差代入 (x³+2y³+4z³)²，所得表满足规定的片段和平方条件，却有 d=3、r=6，不能由任何次数的数域范数平方实现。

[AHG-R02 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q136) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q136)

## Q137 · Does low rank still guarantee a squared field norm if the square condition on the origin column is dropped?

No. The difference form Q=x⁴+y⁴ on ℤ² passes the other checks with d=2 and r=3<4. Yet Q(1,1)=2 is not a rational square.

### 如果去掉原点列的平方条件，低秩是否仍能保证数域范数平方表示？

不能。取 ℤ² 上的差值式 Q=x⁴+y⁴，其余检查成立且 d=2、r=3<4。但 Q(1,1)=2 不是有理数的平方。

[AHG-R02 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q137) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q137)

## Q138 · Why do outer squares of normals to the cubic discriminant span only seven dimensions?

On the smooth patch with a double root u and a distinct third root, the normalized normal is (u³,u²,u,1). Its coordinate products give the seven powers from 1 to u⁶. Adding outer squares of its derivative raises the combined dimension to ten.

### 为什么三次多项式判别式的法向量外积只得到七维？

在恰有二重根 u 的光滑片上，归一化法向量为 (u³,u²,u,1)。其坐标乘积只产生 1 至 u⁶ 的七个幂。加入导数的外积后，合计维数达到十。

[AHG-R02 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q138) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q138)

## Q139 · Why does the cubic-field multiplication example use only 28 height readings at the origin?

With the global hypotheses and basis points given, set the first coordinate to 1. Total degree at most six in the other two coordinates requires 28 simplex interpolation nodes for this method. This excludes locating the basis and testing the axioms.

### 为何三次数域的例子只需 28 个原点高度读数就能恢复乘法表？

在全局条件已知、基点已定位时，将首坐标固定为 1，在另外两个坐标取总次数不超过 6 的单纯形插值节点，共 28 个。齐次化后可求乘法。这个上界不含验证公理或寻找基点的成本。

[AHG-R02 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q139) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q139)

## Q140 · Must the original points form the full ring of integers of the recovered field?

No. The set S=ℤ+2iℤ meets the hypotheses and recovers K=ℚ(i), yet omits the algebraic integer i.

### 由范数平方恢复数域后，原点集必定是全整数环吗？

不必。取 K=ℚ(i) 和 S=ℤ+2iℤ。这个点集满足相应条件并能恢复 K，却不包含代数整数 i。

[AHG-R02 · p. 12](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R02/Height-Rank-Proof.pdf#page=12) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q140) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q140)

## Q141 · Can the fourth-order discrepancy bound how far eigenvalues of Lᵤ lie from polynomial roots?

Under hyperbolicity and positive definite Bₑ, let cⱼ be the eigenvalues of Lᵤ and λᵢ the roots of H(te−u). The sum over j of squared distances from cⱼ to the nearest root is at most 𝒟ₑ(u,u).

### 能否用四阶差值估计 Lᵤ 的特征值偏离多项式根的程度？

在双曲且 Bₑ 正定时，设 cⱼ 为 Lᵤ 的特征值，λᵢ 为 H(te−u) 的根。各 cⱼ 到最近根的距离平方之和不超过 𝒟ₑ(u,u)。

[AHG-R03 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q141) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q141)

## Q142 · Without assuming hyperbolicity, how can Hessians at all regular points detect independent blocks?

In characteristic zero, assume H(e)≠0 and Bₑ nondegenerate. Take the operators self-adjoint for every logarithmic form Bᵧ=−Hess log H(y) where H(y)≠0. They form a finite étale algebra whose primitive idempotents over a splitting field project onto the finest blocks.

### 不假设双曲性时，怎样用所有正则点的 Hessian 找出独立分块？

在特征零、H(e)≠0 且 Bₑ 非退化时，取对每个 Bᵧ=−Hess log H(y) 都自伴的算子，其中 H(y)≠0。所得代数有限且可分，在分裂域上其本原幂等元给出最细分块的投影。

[AHG-R03 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q142) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q142)

## Q143 · How do two trace forms on the kernel distinguish block degree from block dimension?

For rational hyperbolic data with Bₑ positive definite, compare each field component with its field trace pairing. Bₑ has weight equal to the block degree and Gₑ has weight equal to the dimension over that field. Equal weights alone cannot distinguish fields.

### 核上的两种迹怎样分别给出块次数和块维数？

在有理双曲且 Bₑ 正定的模型中，对每个域分量以域迹配对为基准。Bₑ 的权重是块次数，Gₑ 的权重是块在该域上的维数。相同权重不能区分不同数域。

[AHG-R03 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q143) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q143)

## Q144 · How does the six-variable quartic example identify ℚ(√2) in a two-dimensional kernel?

At e=(1,0,1,0,0,0), the discrepancy matrix has rank 4. The kernel has basis e and α=(0,1,0,1,0,0). Third derivatives give α²=2e, identifying the kernel algebra with ℚ(√2).

### 六变量四次式的例子怎样从二维核里识别 ℚ(√2)？

在 e=(1,0,1,0,0,0) 处，差值矩阵秩为 4。核由 e 和 α=(0,1,0,1,0,0) 张成。三阶微分给出 α²=2e，故核代数同构于 ℚ(√2)。

[AHG-R03 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q144) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q144)

## Q145 · Does it suffice to test the fourth-order identity with all four directions equal?

No. The determinant on real symmetric 2×2 matrices satisfies the repeated-direction identity for all U at the identity matrix. Yet U=diag(1,−1) gives 𝒟(U,U)=1. The repeated-direction test misses mixed information.

### 检验四阶等式时，把四个方向都取成同一个向量够吗？

一般不够。二阶实对称矩阵的行列式在单位阵处对所有 U 满足同向等式，但 U=diag(1,−1) 给出 𝒟(U,U)=1。只检验同向值会漏掉混合方向的信息。

[AHG-R03 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q145) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q145)

## Q146 · Does a small fourth-order discrepancy ensure accurate spectral approximation when roots nearly coincide?

Suppose H(te−u) has at least two distinct roots with minimum separation γ. For δ=𝒟ₑ(u,u), the ordered spectrum and merged projected spectra are at most 2√δ‖v‖/γ apart in Euclidean norm. The bound can be weak for small γ.

### 双曲多项式的根彼此很近时，四阶差值很小就能保证谱近似精确吗？

若 H(te−u) 至少有两个不同根，记最小异根间距为 γ，δ=𝒟ₑ(u,u)。原谱与按最近根投影后合并的分块谱之间的误差上界为 2√δ‖v‖/γ。γ 很小时，仅有小 δ 不足以保证这个界很小。

[AHG-R03 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q146) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q146)

## Q147 · How can a fourth-order error in one direction control moments of every order?

For root power sums pₖ of a hyperbolic form, set B Eₘ=Hess pₘ₊₂/((m+1)(m+2)). The positive measure representation gives ‖Eₘ(x)Lᵤx−Eₘ₊₁(x)u‖≤√(𝒟ₑ(u,u)/3)‖x‖^(m+1) for m≥0 in the positive definite B-norm.

### 如何让一个方向上的四阶误差同时约束各阶矩？

对双曲式的根幂和 pₖ，令 B Eₘ=Hess pₘ₊₂/((m+1)(m+2))。利用正测度矩表示，在 B 正定时对 m≥0 有 ‖Eₘ(x)Lᵤx−Eₘ₊₁(x)u‖≤√(𝒟ₑ(u,u)/3)‖x‖^(m+1)，范数取自 B。

[AHG-R03 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q147) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q147)

## Q148 · Can the gap between two spectral groups of Lᵤ bound the product approximation error?

For hyperbolic data, let x,y belong to subspaces separated by a spectral gap g>0 with r²=‖x‖²+‖y‖²<1. The absolute logarithm of |H(e+x+y)H(e)/(H(e+x)H(e+y))| is at most (2/g)√(𝒟ₑ(u,u)/3)((1+r)/(1−r)³−1)‖x‖‖y‖.

### 怎样用 Lᵤ 的两个谱群之间的间隙估计乘积分解误差？

在双曲模型中，设两谱群间隙为 g>0，x、y 分属对应子空间，r²=‖x‖²+‖y‖²<1。比值 H(e+x+y)H(e)/(H(e+x)H(e+y))的对数绝对误差至多为 (2/g)√(𝒟ₑ(u,u)/3)((1+r)/(1−r)³−1)‖x‖‖y‖。

[AHG-R03 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q148) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q148)

## Q149 · When do third-order data suffice to detect a full split into one-dimensional blocks?

For a hyperbolic form of degree equal to its ambient dimension n with Bₑ positive definite, pairwise commutation of all Lᵤ is equivalent to the normalized H being a product of n independent linear coordinates. This need not hold in arbitrary degree.

### 双曲齐次式在哪种情形下仅用三阶数据就能判别完全线性分块？

若双曲齐次式的次数等于空间维数 n，且 Bₑ 正定，则各 Lᵤ 两两交换当且仅当可在一组线性坐标下把归一化的 H 写成 n 个坐标的乘积。任意次数时不保证成立。

[AHG-R03 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q149) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q149)

## Q150 · Does a purely radial fourth-order kernel imply that the hyperbolicity cone is indecomposable?

For a minimal-degree defining hyperbolic form with H(e)>0 and Bₑ positive definite, the cone is indecomposable exactly when the kernel is ℝe. Without minimality, xy(x+y) has a radial kernel at (1,1) yet defines the decomposable positive quadrant.

### 四阶差值的核只有径向时，双曲锥一定不可分解吗？

当 H 是定义该锥的最低次数双曲式，H(e)>0 且 Bₑ 正定时，核为 ℝe 等价于锥不可分解。去掉最低次数要求后，xy(x+y) 在 (1,1) 处核仅一维，定义的正象限却可分解。

[AHG-R03 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R03/Fourth-Order-Splitting.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q150) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q150)

## Q151 · Can the Pfaffian of the commutator form still detect cyclic vectors in characteristic two?

Yes. For the first basis vector e and matrices killing e, set Ψ(S,T)=tr(X[S,T]). The identity Pf(Ψ)=±det(e,Xe,…,X^{d−1}e) holds over the integers as a polynomial identity. Over any field, nonvanishing is equivalent to e being cyclic for X.

### 在特征二中，交换子交替型的 Pfaffian 仍能检测循环向量吗？

可以。令 e 为首基向量，在 Se=Te=0 的矩阵上取 Ψ(S,T)=tr(X[S,T])。则 Pf(Ψ)=±det(e,Xe,…,X^{d−1}e) 是整数多项式恒等式。在任意域上，非零恰说明 e 是 X 的循环向量。

[AHG-R04 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q151) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q151)

## Q152 · How can centralizer lengths at adjacent precisions determine the lifting dimension wⱼ?

Let zₛ be the length of the centralizer of the generic multiplication matrix modulo πˢ, with z₀=0. In rank d one has wⱼ=zⱼ−z_{j−1}−d. The d removed directions are the multiplication operators.

### 怎样由两次相邻精度的中心化子长度计算提升维数 wⱼ？

令 zₛ 为通用乘法矩阵模 πˢ 的中心化子长度，z₀=0。对秩 d 的代数有 wⱼ=zⱼ−z_{j−1}−d，减掉的 d 个方向来自全部乘法矩阵。

[AHG-R04 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q152) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q152)

## Q153 · Can the Smith exponents of the trace and alternating forms simply be combined to obtain those of the commutator matrix?

In general, no. In the generically separable case, the kernel length of the combined matrix modulo πˢ plus the length of the image of the connecting map ∂ₛ equals the sum of the two kernel lengths. This correction eventually vanishes but may matter at finite precision.

### 迹型和交替型的 Smith 指数能直接合并成整张交换子矩阵的指数吗？

一般不能。泛可分时，模 πˢ 的合并矩阵核长还要加上连接映射 ∂ₛ 的像长，才等于两个核长之和。这个修正在充分高精度时归零，有限精度下可能有贡献。

[AHG-R04 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q153) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q153)

## Q154 · If θ generates the generic fibre, what is the length of the self-extension module of the power-basis quotient?

For a DVR R with fraction field K, assume K[θ]=A_K. Put S=R[θ] and L=A/S. Then ℓ_R Ext¹_S(L,L)=2ℓ_R(L), even if the generic fibre has nilpotents.

### 若 θ 生成泛纤维，幂基子整阶的商模有多大的自扩张模？

设 R 为离散赋值环，K 为分式域，K[θ]=A_K。取 S=R[θ]、L=A/S，则 ℓ_R Ext¹_S(L,L)=2ℓ_R(L)。这里允许泛纤维有幂零元。

[AHG-R04 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q154) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q154)

## Q155 · Can the Dedekind different be recovered from the annihilator of any positive power of the diagonal ideal?

Yes. For a finite free generically separable order let B=A⊗_R A, μ be multiplication and I=ker μ. For every r≥1 one has μ(Ann_B(Iʳ))=(A:A#), where A# is the trace dual.

### 能否用对角理想任一正幂的零化子恢复 Dedekind 差理想？

可以。对泛可分的有限自由整阶，令 B=A⊗_R A，μ 为乘法，I=ker μ。每个 r≥1 都有 μ(Ann_B(Iʳ))=(A:A#)，其中 A# 是迹对偶。

[AHG-R04 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q155) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q155)

## Q156 · Which two corrections are needed after extending the different of a nonnormal order to its normalization?

Let O be the normalization, 𝔣=(A:O) the conductor and 𝔱=𝔇_A A# the trace ideal of the canonical module. Since 𝔇_A O=𝔇_O 𝔣(𝔱O), subtract the valuations of both 𝔣 and 𝔱O branch by branch. No Gorenstein hypothesis is required.

### 把非正规整阶的差理想扩到正规化后，应扣除哪两种修正？

令 O 为正规化，𝔣=(A:O) 为导子，𝔱=𝔇_A A# 为典范模的迹理想。则 𝔇_A O=𝔇_O 𝔣(𝔱O)。逐支应扣掉导子与迹理想的赋值，无需假设 A 为 Gorenstein 环。

[AHG-R04 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q156) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q156)

## Q157 · How do Newton polygon slopes of the generic commutator give lower ramification group orders?

For a finite Galois extension of local fields of degree d and ramification index e, work on endomorphisms of its integers modulo multiplication operators. Negate the characteristic polynomial's slopes for the base valuation and repeat by horizontal length. For j≥0, |Gⱼ|=1+#{β∣eβ≥j+1}/d.

### 怎样从通用交换子的 Newton 多边形读出下编号分歧群的阶？

对次数 d、分歧指数 e 的有限 Galois 局部域扩张，先将整数环的线性自同态模除以乘法算子子模，再取通用交换子的特征多项式。用基域赋值，将斜率取负并按水平长度重复为 β。对 j≥0，|Gⱼ|=1+#{β∣eβ≥j+1}/d。

[AHG-R04 · p. 15](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=15) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q157) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q157)

## Q158 · For ϖ⁶=2, when do the diagonal lengths stabilize in the ℤ₂-order spanned by 1, ϖ⁷, ϖ⁸, ϖ¹⁵, ϖ¹⁰ and ϖ¹¹?

The first two lengths are 28 and 39, then every layer from the third onward has length 41. The order's discriminant exponent is 23. The normalized ring has different exponent 11, with wild contribution 6.

### 当 ϖ⁶=2 时，由 1、ϖ⁷、ϖ⁸、ϖ¹⁵、ϖ¹⁰、ϖ¹¹ 张成的 ℤ₂ 整阶在哪一层稳定？

前两层的长度为 28、39，从第三层起恒为 41。该整阶的判别式指数为 23，正规化的差指数为 11，其中野分歧贡献 6。

[AHG-R04 · p. 19](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=19) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q158) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q158)

## Q159 · Do the additive module structures of all diagonal principal parts determine wild ramification of the normalization?

No. For ℤ₂[i] and ℤ₂[t]/(t(t−2)), the modules I/Iⁿ⁺¹ are both isomorphic to (ℤ₂/2ⁿℤ₂)² for every n≥1. Their normalizations have wild contributions 1 and 0 respectively.

### 知道全部对角主部的加法模结构，就能确定正规化的野分歧吗？

不能。对 ℤ₂[i] 和 ℤ₂[t]/(t(t−2))，每个 n≥1 都有 I/Iⁿ⁺¹≅(ℤ₂/2ⁿℤ₂)²，但正规化的野分歧贡献分别是 1 和 0。

[AHG-R04 · p. 21](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=21) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q159) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q159)

## Q160 · Given the different exponent D, what fixed diagonal order suffices to recover every lower ramification group order?

For the rings of integers O/R of a finite Galois extension of local fields take n=2D+1, B=O⊗_R O, I the multiplication kernel and ϖ a uniformizer of O. Set L(r)=ℓ_O(B/(Iⁿ⁺¹+ϖʳB)) using the left factor. At r=n(j+1)−D, |Gⱼ|=L(r)−L(r−1).

### 若已知差指数 D，固定多高的对角阶数就足以读取所有下编号分歧群阶？

对有限 Galois 局部域扩张的整数环 O/R，取 n=2D+1、B=O⊗_R O、I 为乘法核，ϖ 为 O 的素元。令 L(r)=ℓ_O(B/(Iⁿ⁺¹+ϖʳB))，按左槽计长。在 r=n(j+1)−D 处，|Gⱼ|=L(r)−L(r−1)。

[AHG-R04 · p. 22](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R04/Diagonal-Splitting.pdf#page=22) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q160) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q160)

## Q161 · When can a word expression marked zero be removed from every composition?

When the zero set Z is an additive subgroup excluding the empty word 1, the expression p must satisfy upv∈Z for every pair of context words u,v. Such expressions form the largest two-sided ideal in Z.

### 一个词被判为零，何时才能在任何复合式中把它删去？

当判零集合 Z 是加法子群且不含空词 1 时，表达式 p 必须对所有左右背景词 u、v 都满足 upv∈Z。这样的 p 构成 Z 中最大的双边理想。

[AHG-R05 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q161) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q161)

## Q162 · Does a separating multiplicative pairing guarantee a convergent analytic height?

No. On ℚ[t], λ(tⁿ)=n! separates multiplication, yet the formal logarithmic series along t has radius zero. For a real model a uniform exponential bound on readings of basis monomials suffices for local absolute convergence.

### 乘法配对能分离元素，就一定得到收敛的解析高度吗？

不保证。在 ℚ[t] 上取 λ(tⁿ)=n!，配对分离，但沿 t 的形式对数级数收敛半径为零。在实数情形，若基单项式的读数有统一指数增长上界，则能保证局部绝对收敛。

[AHG-R05 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q162) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q162)

## Q163 · Why does one-direction rank two for x²+y²+z² fail to imply a finite-dimensional algebra?

For f=½ log(x²+y²+z²) at (1,0,0), the one-direction moments have a quadratic denominator. Yet S₁(1,t,1)=−t²/(t²+2)² has nonzero residues, excluding a rational mixed primitive. Two independent directions give infinite rank.

### 为什么三元二次式 x²+y²+z² 的单方向秩为二仍不足以判断代数有限维？

取 f=½ log(x²+y²+z²)，基点为 (1,0,0)。单方向矩有二次分母，但直线上的 S₁(1,t,1)=−t²/(t²+2)² 有非零留数，排除了混合原函数的有理性。两独立方向给出无限秩。

[AHG-R05 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q163) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q163)

## Q164 · How can counting distinct sums recover rank without first choosing independent columns?

For a finite vector list U over a characteristic-zero field K, let N_S count distinct combinations with coefficients in a finite S⊂K. The infimum of log N_S/log |S| for |S|>1 gives K-rank. Restricting to integers from 0 to L and taking the limit gives ℚ-rank.

### 不先挑选线性无关列，怎样通过统计不同的和来计算秩？

对特征零域 K 上的有限向量表 U，令 N_S 统计系数逐个取自有限集 S⊂K 的不同线性组合。对 |S|>1 取 log N_S/log |S| 的下确界即得 K 秩。只让系数取 0 至 L 的整数并取极限，得到的是 ℚ 秩。

[AHG-R05 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q164) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q164)

## Q165 · For a marked prime p, how do two copies of the algebra give lengths of local quotients?

Set R=Aₚ and s=dim(A/p). Use A/p in the first slot and A in the second, and take the normalized word-length limit L_{p,2}(n) as defined there. With nonpositive indices set to zero, s backward differences give length_R(R/pⁿR).

### 已标明素理想 p 时，怎样从两份代数的对角层读出局部商的长度？

设 R=Aₚ，s=dim(A/p)。在第一槽取 A/p、第二槽取 A，按文中定义先取字长趋于无穷的归一化秩 L_{p,2}(n)。以非正下标值为零，作 s 次后向差分即得 length_R(R/pⁿR)。

[AHG-R05 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q165) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q165)

## Q166 · Without component equations, how does repeated diagonal growth give top-dimensional multiplicity moments?

Fix the generating space W and copy count r. Put d=dim A and s=(r−1)d. For rank Hᵣ at word length n² modulo the n-th power of the diagonal ideal, d!s! Hᵣ(n²,n)/n^((r+1)d) approaches ∑ᵢ δᵢℓᵢʳ with error O(1/n). Only top-dimensional components enter, with degree δᵢ and generic length ℓᵢ.

### 没有给出分量方程时，怎样从多重对角的增长读出顶维重数幂矩？

固定生成空间 W 和拷贝数 r，置 d=dim A、s=(r−1)d。按总字长 n²、槽差理想截断阶 n 计算秩 Hᵣ，则 d!s! Hᵣ(n²,n)/n^((r+1)d) 以 O(1/n) 误差趋于 ∑ᵢ δᵢℓᵢʳ。这里仅计顶维分量，δᵢ 为次数，ℓᵢ 为泛点长度。

[AHG-R05 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q166) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q166)

## Q167 · Can the first two degree-weighted moments detect generic reducedness on all top-dimensional components?

Yes. M₂−M₁=∑ᵢ δᵢℓᵢ(ℓᵢ−1) with positive integer degrees and lengths. The difference vanishes precisely when every top-dimensional generic length is 1. This does not rule out lower-dimensional nonreduced structure.

### 仅用前两个次数加权重数矩能判断所有顶维分量是否泛点约化吗？

可以。M₂−M₁=∑ᵢ δᵢℓᵢ(ℓᵢ−1)，次数和泛点长度均为正整数。差为零恰好表示每个顶维泛点的长度都是 1。这个判据不排除低维的非约化结构。

[AHG-R05 · p. 12](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=12) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q167) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q167)

## Q168 · How many scalar readings are needed to recover a normalized ternary cubic in a fixed frame?

For the full class of known-degree cubics with P(e)=1, nine readings h(y)=DₑP(y)/(3P(y)) suffice and are necessary in the fixed-direction scalar model. Use the integer simplex grid with a nonzero rational step outside a finite exceptional set. The lower bound does not cover observations of entire kernels.

### 恢复固定标架中的归一化三元三次式，最少需要多少个标量读数？

在 P(e)=1 且次数已知的完整模型类中，固定方向读数 h(y)=DₑP(y)/(3P(y)) 需要九个。取整数单纯形网格和避开有限个例外的非零有理步长即可。若一次观察整张核，九个的下界不适用。

[AHG-R05 · p. 13](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=13) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q168) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q168)

## Q169 · How do indices of additive groups generated by powers detect algebraic degree and integrality?

Let Lₙ be the integer span of 1,a,…,aⁿ. If the primitive integral minimal polynomial has degree D and positive leading coefficient b, the index of Lₙ₋₁ in Lₙ is infinite for n<D and equals b thereafter. A plateau of 1 characterizes integrality. For transcendental a all indices are infinite.

### 怎样从整数幂生成的加法群指数同时判断代数次数和整性？

令 Lₙ 为 1,a,…,aⁿ 的整数张成。若 a 的本原整系数极小多项式次数为 D、正首项系数为 b，则 Lₙ₋₁ 在 Lₙ 中的指数 在 n<D 时为无穷，从 n=D 起恒为 b。平台为 1 等价于整性。超越时所有指数都为无穷。

[AHG-R05 · p. 14](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=14) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q169) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q169)

## Q170 · Do complete real zero tests and multiplication data single out the original rational model?

In general no. For the real model P(x,y)=xy with e=(1,1), set z_D=(√D,−√D). Then P(te+uz_D)=t²−Du². Taking D=1 and D=2 gives ℚ×ℚ and ℚ(√2), respectively, with identical real observations and multiplicity moments.

### 完整的实数判零与乘法数据能唯一选出原来的有理模型吗？

一般不能。对实模型 P(x,y)=xy、e=(1,1)，取 z_D=(√D,−√D) 得 P(te+uz_D)=t²−Du²。D=1 与 D=2 分别给出 ℚ×ℚ 和 ℚ(√2)，实观测及所有重数矩却相同。

[AHG-R05 · p. 15](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R05/Zero-Geometry.pdf#page=15) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q170) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q170)

## Q171 · How can multiplication be recovered at the identity from the squared norm Q of a number field?

With the complete squared-norm table and identity normalized to 1, take B=−D²log Q(1)/2 and C=D³log Q(1)/4. They give Tr(xy) and Tr(xyz). Nondegeneracy of B makes u=xy the unique solution of B(u,z)=C(x,y,z) for every z.

### 由数域的范数平方 Q，怎样在单位元处恢复乘法？

已知完整范数平方表并将单位元归一为 1 后，取 B=−D²log Q(1)/2、C=D³log Q(1)/4。它们分别给出 Tr(xy)、Tr(xyz)。因 B 非退化，方程 B(u,z)=C(x,y,z) 对所有 z 唯一确定 u=xy。

[AHG-R06 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q171) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q171)

## Q172 · Which positive definite forms attain the minimum determinant under the norm-height constraint?

On an order in a degree d field require g[x]≥d|N(x)|^{2/d}. All minimizers are g_z[x]=∑ᵥ dᵥ exp(2zᵥ/dᵥ)|xᵥ|², with real zᵥ satisfying ∑ᵥzᵥ=0 and dᵥ equal to 1 at real places and 2 at complex places.

### 范数高度约束下，哪些正定型都能达到最小行列式？

在 d 次数域整阶上要求 g[x]≥d|N(x)|^{2/d}。全部极小元恰为 g_z[x]=∑ᵥ dᵥ exp(2zᵥ/dᵥ)|xᵥ|²，其中 zᵥ 为实数、∑ᵥzᵥ=0，实位和复位的 dᵥ 分别为 1 和 2。

[AHG-R06 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q172) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q172)

## Q173 · How can a metric and its trace dual together detect whether the metric is minimizing?

Let B be the trace pairing. A positive definite form g minimizes the determinant exactly when both g and Bg⁻¹B dominate d|N(x)|^{2/d} on the order. Their determinants multiply to (det B)², and duality sends the shape parameter z to −z.

### 怎样同时用一个度量及其迹对偶来判定它是否为极小元？

令 B 为迹配对。正定型 g 为极小元当且仅当 g 与 Bg⁻¹B 在整阶上都支配 d|N(x)|^{2/d}。两者的行列式乘积为 (det B)²，对偶把形状参数 z 变成 −z。

[AHG-R06 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q173) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q173)

## Q174 · Why does Gaussian summation on a normalized lattice send the Mellin variable s to 1−s?

For a full lattice A with metric covolume t>0, Poisson summation gives Θ_A(t,z)=t⁻¹Θ_{A∨}(1/t,−z), where A∨ is the trace dual. Substituting u=1/t in the small-scale Mellin integral turns tˢt⁻¹ into u^{1−s}.

### 归一化格的高斯求和为何使 Mellin 变量从 s 变为 1−s？

令满格 A 的度量余体积为 t>0。泊松求和给出 Θ_A(t,z)=t⁻¹Θ_{A∨}(1/t,−z)，其中 A∨ 是迹对偶格。在 Mellin 积分的小尺度部分换元 u=1/t，因子 tˢt⁻¹ 正好变成 u^{1−s}。

[AHG-R06 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q174) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q174)

## Q175 · Why can counting full R-overlattices of a number field order R be rewritten as counting submodules of R∨?

Trace duality sends M⊇R to I=M∨⊆R∨ with [M:R]=[R∨:I]. Taking the dual again gives the inverse map. This counts all finite-index R-submodules, with no invertibility condition.

### 为什么数域整阶 R 的所有满上格计数可改写为 R∨ 内的子模计数？

迹对偶令 M⊇R 对应 I=M∨⊆R∨，且 [M:R]=[R∨:I]。双对偶给出逆映射，故这里计入全部有限指数 R 子模，无需可逆性。

[AHG-R06 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q175) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q175)

## Q176 · How do the columns at zero and one of the Gaussian integer height table identify primary generators and give their real parts?

For H(z,w)=|z−w|⁴ keep each row paired and put n=√H(z,0), m=√H(z,1). Then 2Re z=n+1−m. The test 8∣m is equivalent to z≡1 mod (2+2i) and selects a unique generator of each nonzero integral ideal coprime to 2.

### 高斯整数高度表中以 0 和 1 为基点的两列怎样识别首要生成元并读出实部？

对 H(z,w)=|z−w|⁴，保留同行配对，令 n=√H(z,0)、m=√H(z,1)。有 2Re z=n+1−m，而 8∣m 等价于 z≡1 mod (2+2i)，从每个与 2 互素的非零整理想中选出唯一生成元。

[AHG-R06 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q176) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q176)

## Q177 · Why does the curve y²=x³−x have Frobenius trace zero at primes p≡3 mod 4?

For the quadratic character χ one has aₚ=−∑ₓχ(x³−x). Here χ(−1)=−1, so replacing x by −x negates the sum. Thus aₚ=0 and the local Euler factor has denominator 1+pT².

### 当 p≡3 mod 4 时，曲线 y²=x³−x 的 Frobenius 迹为什么为零？

对二次特征 χ 有 aₚ=−∑ₓχ(x³−x)。此时 χ(−1)=−1，换元 x↦−x 使和变号，故 aₚ=0，局部 Euler 因子的分母为 1+pT²。

[AHG-R06 · p. 12](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=12) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q177) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q177)

## Q178 · For y²=x³−h²x, how do the scale in the completion and the reflection sign depend on h?

For positive squarefree h the completion uses Nₕ=32h² for odd h and Nₕ=16h² for even h. In Λₕ(s)=εₕΛₕ(2−s), εₕ is +1 for h congruent to 1, 2 or 3 modulo 8 and −1 for 5, 6 or 7.

### 对曲线 y²=x³−h²x，完成因子中的尺度参数和反射符号怎样依赖 h？

设 h 为正的无平方因子整数。h 为奇数时 Nₕ=32h²，偶数时 Nₕ=16h²。在 Λₕ(s)=εₕΛₕ(2−s) 中，h 模 8 为 1、2、3 时 εₕ=+1，为 5、6、7 时 εₕ=−1。

[AHG-R06 · p. 14](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=14) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q178) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q178)

## Q179 · How many points do the bad fibres of the projective model Y²Z=X³−h²XZ² have over finite extensions?

When p∣2h there are pʲ+1 points over 𝔽_{pʲ}. In characteristic 2 each x has exactly one y. For odd p dividing h, t↦(t²,t³) parametrizes the affine points bijectively. Both cases add one point at infinity.

### 射影模型 Y²Z=X³−h²XZ² 的坏纤维在扩域上有多少个点？

当 p∣2h 时，在 𝔽_{pʲ} 上恰有 pʲ+1 个点。特征 2 时每个 x 对应唯一的 y，奇素数整除 h 时仿射部分由 t↦(t²,t³) 双射参数化，两种情形都另有一个无穷远点。

[AHG-R06 · p. 15](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=15) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q179) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q179)

## Q180 · Can testing truncation errors at finitely many integers prove reflection of the theta series at every scale?

The criterion requires infinitely many tests. For θ(t)=∑ₙ Aₙ exp(−cnt), c>0, |Aₙ|≤2n and ε=±1, truncate θ(j)−εj⁻²θ(1/j) at n≤⌈2j²log(j)/c⌉. Reflection at every scale is equivalent to the resulting absolute value being at most j^{−j} for all sufficiently large integers j.

### 在有限多个整数处检验截断误差，能否证明 θ 级数的全尺度反射？

该判据要求无限多个检验。设 θ(t)=∑ₙ Aₙ exp(−cnt)，c>0，|Aₙ|≤2n，ε=±1。把 θ(j)−εj⁻²θ(1/j) 截至 n≤⌈2j²log(j)/c⌉，其绝对值须对所有充分大的整数 j 都不超过 j^{−j}，这与全尺度反射等价。

[AHG-R06 · p. 19](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R06/Height-Zeta-Duality.pdf#page=19) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q180) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q180)

## Q181 · Can comparisons of unmarked closed diagrams alone determine the dimension of the hidden vector space?

No. Giving j loops the value Dʲ yields the same ordering for D=2 and D=3. Yet closing the alternating sum on three tensor factors gives D(D−1)(D−2), zero in the first case and nonzero in the second.

### 只比较无标记闭图的高低，能否确定隐藏向量空间的维数？

不能。给 j 个圈赋值 Dʲ，D=2 与 D=3 产生完全相同的大小次序。但三份张量上交替和的闭合值为 D(D−1)(D−2)，在前者为零，后者非零。

[AHG-R07 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q181) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q181)

## Q182 · How can equality tests identify an unknown permutation even when height need not increase with loop count?

Assume N≥3, closure height depends only on cycle count, and one and three loops have different heights. Compose with each outer permutation and record whether the closure matches one loop. The resulting binary row of at most N! tests identifies the permutation uniquely.

### 即使圈数越多高度未必越大，如何通过等高测试识别未知换线？

设 N≥3，闭合值只依赖圈数，且一圈与三圈不同高。依次外接各个置换，逐次记录闭合值是否与一圈等高。至多 N! 次测试得到的二值行能唯一标识原置换。

[AHG-R07 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q182) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q182)

## Q183 · How can a negative matrix unit be realized using only nonnegative counts of permutations?

For N≥d+2 mark ports 0, 1 through d, and ∗. A list of N permutations realizes J−(eᵢ−e₀)(eⱼ−e∗)ᵀ with J the all-ones matrix. Subtract column 0 from columns 1 through d and restrict to rows 1 through d to read off −Eᵢⱼ.

### 换线次数只能为非负整数，怎样实现负的矩阵单位？

设 N≥d+2，标记端口 0、1 至 d 和 ∗。用 N 次实际换线得到计数矩阵 J−(eᵢ−e₀)(eⱼ−e∗)ᵀ，J 为全一矩阵。把第 1 至 d 列分别减去第 0 列，再取第 1 至 d 行，就读出 −Eᵢⱼ。

[AHG-R07 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q183) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q183)

## Q184 · How does growth in equivalence classes of open-diagram lists detect finite port dimension?

Assume disjoint union is cancellative and compare in every closure context using the input once. Let b_S(n) count classes of lists of at most n diagrams from a finite set S, allowing repetition. Its growth degree equals the rational rank of S. Finite dimension is equivalent to a uniform bound on these degrees for all finite S.

### 怎样从开图列表的等价类增长判断端口表示是否有限维？

在并列可消去且按所有单次闭合背景比较的系统中，令 b_S(n) 计有限图集 S 中至多 n 项、允许重复的列表类数。其增长次数等于 S 的有理张成维数。全空间有限维当且仅当这些次数对全部有限 S 有统一上界。

[AHG-R07 · p. 9](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=9) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q184) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q184)

## Q185 · Why is the phase denominator n² while the finite Fourier transform is normalized by n⁻ᵈ?

For a full lattice I of rank d and its trace dual I#, dual bases on n⁻¹I/nI and n⁻¹I#/nI# give pairing a·b/n² modulo 1. Each group has order n^{2d}, so preserving the sum of squares requires the inverse square root n⁻ᵈ.

### 为什么满格的有限傅里叶变换用 n² 作相位分母，却以 n⁻ᵈ 归一化？

对秩 d 满格 I 及迹对偶 I#，在 n⁻¹I/nI 和 n⁻¹I#/nI# 上取对偶基，配对为 a·b/n² mod 1。两个群的阶均为 n^{2d}，保持平方和要求乘以其阶的平方根的倒数 n⁻ᵈ。

[AHG-R07 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q185) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q185)

## Q186 · How can frequencies in a squared-norm height table count local invertible ideals of index pⁿ?

For H(x,y)=N(x−y)² reduce each row of the order's table modulo p^{2n+1} and remove duplicates. Let αₙ be the proportion of distinct rows whose entry at zero has valuation exactly 2n, defining α₀ similarly at n=0. The count is pⁿαₙ/α₀.

### 如何从范数平方高度表的有限频率计算指数为 pⁿ 的局部可逆理想数？

取 H(x,y)=N(x−y)²，将整阶的行逐项模 p^{2n+1} 后去重。令 αₙ 为不同的行中零列赋值恰为 2n 的比例，α₀ 按 n=0 同样定义。所求数目为 pⁿαₙ/α₀。

[AHG-R07 · p. 14](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=14) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q186) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q186)

## Q187 · Why does the product of completed number field factors for Weil restriction of projective space reflect about (D+1)/2?

For ℙᵐ over a rank d order set D=md. Replacing each embedding label a by m−a pairs degree j with degree D−j equivariantly. The completed factors therefore combine under s↦D+1−s. Actual bad fibres require separate corrections.

### 射影空间限制标量所对应的数域层乘积为何关于 (D+1)/2 反射？

对秩 d 整阶上的 ℙᵐ，置 D=md。将每个嵌入上的标号 a 换成 m−a，便把总次数 j 的层与 D−j 的层等变对应。各完成因子的反射遂组合成 s↦D+1−s，实际坏纤维另有修正。

[AHG-R07 · p. 17](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=17) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q187) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q187)

## Q188 · How does a nonzero radical at p affect the finite-field point count of a Weil restriction?

Let X be the Weil restriction to ℤ of ℙᵐ over a rank d order R and q=pⁿ. If the semisimple quotient of R⊗𝔽_q is ∏ᵢ𝔽_{q^{fᵢ}}, put w=∑ᵢfᵢ. Then #X(𝔽_q)=q^{m(d−w)}∏ᵢ(1+q^{fᵢ}+⋯+q^{mfᵢ}), where the first factor counts lifts through the radical.

### 整阶在 p 处有非零根基时，限制标量的有限域点数如何修正？

设 X 为秩 d 整阶 R 上 ℙᵐ 到 ℤ 的限制标量，q=pⁿ。若 R⊗𝔽_q 的半单商为 ∏ᵢ𝔽_{q^{fᵢ}}，置 w=∑ᵢfᵢ。则 #X(𝔽_q)=q^{m(d−w)}∏ᵢ(1+q^{fᵢ}+⋯+q^{mfᵢ})，前因子计入根基中的提升。

[AHG-R07 · p. 18](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=18) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q188) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q188)

## Q189 · Why can a conductor power alone fail to restore pure reflection for a Weil restriction zeta function retaining all bad fibres?

Let the discriminant of a rank d order R have b>0 distinct prime divisors and D=md with m≥1. After completion using the discriminants and archimedean factors of the number field layers, the orders at 0 and D+1 are b−1 and −1. Multiplying by Aˢ for A>0 leaves both unchanged.

### 保留所有坏纤维后，为什么只乘导子幂无法恢复限制标量 ζ 函数的纯反射？

设秩 d 整阶 R 的判别式有 b>0 个不同素因子，D=md，m≥1。按各数域层的判别式和无穷位因子完成后，实际函数在 0 和 D+1 的阶分别为 b−1 和 −1。乘以 Aˢ（A>0）无法改变两端阶数。

[AHG-R07 · p. 19](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=19) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q189) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q189)

## Q190 · For a Weil restriction of projective space, does #X(𝔽ₚ) determine all extension-field counts and the conductor thickness?

With order rank d and projective dimension m≥1 fixed, the base count determines the multiplicities of residue degrees and hence all extension-field counts. It cannot recover conductor thickness. For d>1, the orders ℤ+pʳO_K have just one degree-one residue point at p for every r≥1.

### 对射影空间的限制标量，只知道 #X(𝔽ₚ) 能否推出所有扩域点数和导子厚度？

固定整阶的秩 d 和射影维数 m≥1，基域点数唯一决定各剩余次数的重数，从而决定所有扩域点数。它无法确定导子的厚度。例如 d>1 时，ℤ+pʳO_K 对每个 r≥1 在 p 处都只有一个一次剩余点。

[AHG-R07 · p. 20](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/AHG-R07/Wiring-Zeta.pdf#page=20) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q190) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q190)

## Q191 · What is the Hankel rank of Ramanujan’s additive τ convolution along prime powers?

Let B(n) be the nth Fourier coefficient of Δ². For a fixed prime p with B(p) ≠ 0, the infinite Hankel matrix of B(pʲ) has rank 4 at every shift. If B(p) = 0, the entire subsequence vanishes.

### 拉马努金 τ 函数的加法卷积在素数幂上形成的汉克尔矩阵秩是多少？

设 B(n) 为 Δ² 的第 n 个 Fourier 系数。对固定素数 p，若 B(p) ≠ 0，序列 B(pʲ) 从任一起点构成的无限汉克尔矩阵秩均为 4。若 B(p) = 0，整个子序列为零。

[PI-00 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q191) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q191)

## Q192 · How do seven coefficients of Δ² at powers of two yield 2⁹²?

With B(n) the coefficient of qⁿ in Δ², set bⱼ = B(2ʲ). The 4 by 4 matrix with entries bᵢ₊ⱼ for i,j = 0,…,3 has determinant 2⁹² B(2)⁴. Here B(2) = 1.

### 为什么用 Δ² 在 2 的幂次处的七个系数能算出 2⁹²？

取 bⱼ = B(2ʲ)，把 b₀ 至 b₆ 排成四阶汉克尔矩阵，元素为 bᵢ₊ⱼ。其行列式为 2⁹² B(2)⁴，而 B(2) = 1。

[PI-00 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q192) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q192)

## Q193 · What adjacent determinant identity follows from a one-dimensional Hecke recurrence?

In a one-dimensional Tₚ-stable space of weight k with trivial character and p away from the level, let bⱼ be the coefficient of q^(pʲ) and c = p^(k−1). Then bᵣbᵣ₊₂ − bᵣ₊₁² = −c^(r+1)b₀² for r ≥ 0.

### Hecke 递推在一维情形下给出什么相邻行列式恒等式？

对平凡特征、p 不整除级别的一维 Tₚ 稳定空间，令 bⱼ 为 q^(pʲ) 的系数，c = p^(k−1)。则 r ≥ 0 时 bᵣbᵣ₊₂ − bᵣ₊₁² = −c^(r+1)b₀²。

[PI-00 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q193) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q193)

## Q194 · Can Hecke traces alone determine the number of distinct eigenvalues?

In the stated d-dimensional stable space assume Tₚ has integral characteristic polynomial. Use c and uⱼ = Tr(T(pʲ)) through j = 2d−2. The monic recurrence recovers Gᵢⱼ = Tr(Tₚ^(i+j)) for 0 ≤ i,j < d. The rank of G counts distinct eigenvalues.

### 可以只用 Hecke 迹求出互异特征值的个数吗？

在文中的 d 维稳定空间上，假定 Tₚ 的特征多项式有整数系数，已知 c 和 uⱼ = Tr(T(pʲ)) 至 j = 2d−2。用首一递推多项式还原 Gᵢⱼ = Tr(Tₚ^(i+j))，0 ≤ i,j < d，则 rank G 就是互异特征值数。

[PI-00 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q194) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q194)

## Q195 · What is the two-point divisibility extremum Dₚ(N) at an inert prime of a cubic field?

For a binary cubic form corresponding to an order maximal at an inert p, vₚ(F(X,Y)) = 3 min(vₚ(X),vₚ(Y)). The minimum valuation on differences at depth N ≥ 1 is 3⌈N/3⌉.

### 三次域中素数惰性时，两点整除极值 Dₚ(N) 如何计算？

若二元三次型在 p 处对应极大整阶且 p 惰性，则 vₚ(F(X,Y)) = 3 min(vₚ(X),vₚ(Y))。深度 N ≥ 1 时，差值的最小赋值为 3⌈N/3⌉。

[PI-00 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q195) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q195)

## Q196 · Why does a completely split binary cubic have an extra divisibility layer at p = 2?

Under local maximality the form reduces to a unit times XY(X−Y) after an invertible change of coordinates. One factor is always even. Thus D₂(N) = 1, whereas Dₚ(N) = 0 at odd split primes.

### 完全分裂的二元三次型为何在 p = 2 时有额外一层整除性？

局部极大时可化为单位倍的 XY(X−Y)。模 2 时三个因子中至少一个为偶数，因此 D₂(N) = 1，而在奇素数完全分裂时 Dₚ(N) = 0。

[PI-00 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q196) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q196)

## Q197 · What uniform depth separates all five cubic splitting types with one reading of the two-point extremum?

With only p and one extremum for a locally maximal binary cubic, the least uniform depth is 7. For complete splitting, linear plus quadratic, the inert case, partial ramification and total ramification the values of Dₚ(7) are 0 (1 for p = 2), 3, 9, 2 and 7. At p = 2 each smaller depth has a collision.

### 只读一次两点整除极值，区分三次域的五种分解类型需要多深？

仅给 p 和局部极大二元三次型的一次极值时，最小统一深度为 7。完全分裂、一次与二次、惰性、部分分歧、全分歧的 Dₚ(7) 依次是 0（p = 2 时改为 1）、3、9、2、7。每个更浅的深度在 p = 2 都有碰撞。

[PI-00 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q197) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q197)

## Q198 · How shallow can several readings be while still separating all five cubic splitting types?

For the locally maximal binary cubics in the note, Dₚ(1) and Dₚ(4) suffice together. Maximum depth 4 is optimal because two different types at p = 2 agree in the first three layers.

### 允许多次读取时，区分五种三次分解类型的最大深度能降到多少？

对文中的局部极大二元三次型，联合读取 Dₚ(1) 与 Dₚ(4) 即可。最大深度 4 已最优，因为 p = 2 时有两种不同类型在前三层给出相同数据。

[PI-00 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q198) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q198)

## Q199 · How does the discriminant −23 cubic give prime coefficients of a weight-one modular form?

For F = X³ − XY² − Y³ set dₚ = Dₚ(4). The coefficient of qᵖ in η(z)η(23z) is A(p) = 2 − min(3,dₚ). In particular A(2) = −1 and A(23) = 1.

### 判别式 −23 的三次式怎样给出权一模形式的素数系数？

对 F = X³ − XY² − Y³，令 dₚ = Dₚ(4)。η(z)η(23z) 的系数满足 A(p) = 2 − min(3,dₚ)。例如 A(2) = −1，A(23) = 1。

[PI-00 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q199) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q199)

## Q200 · How can the full expansion of η(z)η(23z) recover τ(n) exactly?

Set U(q) = η(z)η(23z)/q and V(q) = Δ(q)/q. The identity U(q)²⁴ = V(q)V(q²³), with V(0) = 1, determines V recursively. The coefficient of qⁿ in qV is τ(n).

### 怎样从 η(z)η(23z) 的完整展开精确恢复 τ(n)？

设 U(q) = η(z)η(23z)/q，V(q) = Δ(q)/q。由 U(q)²⁴ = V(q)V(q²³) 和 V(0) = 1 可递归求出 V，再取 qV 的第 n 个系数。

[PI-00 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-00/Modular-Identities.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q200) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q200)

## Q201 · What is the level 23 series for 1/π with weight n alone?

Let A = η(τ)η(23τ) and Θ be the theta series of m² + mk + 6k². Take t = −(A/Θ)(1−2t)(1−3t) with t(0) = 0. Writing A²/t² = Σ Cₙtⁿ gives 1/π = (√23/36) Σₙ≥₁ nCₙ/6ⁿ.

### 23 级模形式给出的纯 n 权 1/π 级数是什么？

取 A = η(τ)η(23τ)，Θ 为 m² + mk + 6k² 的 theta 级数。令 t = −(A/Θ)(1−2t)(1−3t) 且 t(0) = 0。若 A²/t² = Σ Cₙtⁿ，则 1/π = (√23/36) Σₙ≥₁ nCₙ/6ⁿ。

[PI-01 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q201) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q201)

## Q202 · Are the integer coefficients of the level 23 cubic expansion all positive?

No. Starting at C₀ the first seven values are 1, 6, 19, 36, 13, −186 and −749. The main series still converges absolutely.

### 三次式的 23 级展开中，整数系数是否全为正？

不是。按 C₀ 开始，前七项为 1、6、19、36、13、−186、−749。主级数仍绝对收敛。

[PI-01 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q202) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q202)

## Q203 · Which single zero test at each prime determines the local coefficient of the cubic?

For F = X³ − XY² − Y³, let sₚ indicate whether two zeros modulo p have a difference that is not a zero. Also use the prime label and quadratic character χ(p) = (p/23). Then a(23) = 1, a(p) = 0 for χ = −1 and a(p) = 3sₚ−1 for χ = 1.

### 每个素数只做哪一次判零测试就能确定三次式的局部系数？

对 F = X³ − XY² − Y³，令 sₚ 表示模 p 下存在零点 u,v 且 F(u−v) ≠ 0。还需素数标签与二次特征 χ(p) = (p/23)。p = 23 时 a(p) = 1，χ = −1 时为 0，χ = 1 时为 3sₚ−1。

[PI-01 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q203) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q203)

## Q204 · Why does Θ/A give a global coordinate on the extended level 23 modular curve?

The two forms have matching transformation factors, so Θ/A is invariant under Γ₀(23)⁺. The denominator is nonzero in the upper half-plane and the two cusps are exchanged. A single simple pole on the compactified curve makes the map degree one.

### 为什么 Θ/A 可以作为 23 级扩充模曲线的全局坐标？

A 与 Θ 的变换因子相同，故其商在 Γ₀(23)⁺ 下不变。A 在上半平面无零点，两尖点被交换，商在紧化曲线上只有一个一阶极点，因而映射次数为 1。

[PI-01 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q204) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q204)

## Q205 · How does one cubic equation generate all six branch values for the level 23 expansion?

For each of the three complex roots u of u³−u−1 = 0 take 3+3u+u² and 1−u. These six distinct values are exactly the roots of the sextic P in the differential equation.

### 控制 23 级展开的六个分支值怎样由同一三次方程生成？

让 u 遍历 u³−u−1 = 0 的三个复根。对每个根取 3+3u+u² 和 1−u，所得六个互异值恰好是微分方程中六次多项式 P 的根。

[PI-01 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q205) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q205)

## Q206 · How does the degree-five modular equation select w(τ₀) = −2?

For τ₀ = (1+i√(5/23))/2, a transformation fixing τ₀ forces w(τ₀) to solve Φ(X,X) = 0. Along the negative real q-axis, A < 0 and Θ > 0 on the relevant segment. Only the negative root −2 qualifies.

### 如何从五次模方程选出特殊值 w(τ₀) = −2？

令 τ₀ = (1+i√(5/23))/2。固定 τ₀ 的变换使 w(τ₀) 满足 Φ(X,X) = 0。沿负实 q 轴有 A < 0、Θ > 0，因此只能取唯一负根 −2。

[PI-01 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q206) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q206)

## Q207 · Why must t dw/dt equal 5 to eliminate the constant term in the weight?

At the special point set δ = t dw/dt and G = A²/t². The terms to cancel in tG′/G are −2 and 2δ/5, so cancellation occurs precisely at δ = 5.

### 为什么消去权重中的常数项恰好要求 t dw/dt = 5？

在指定特殊点令 δ = t dw/dt，G = A²/t²。对数导数 tG′/G 中要抵消的两项是 −2 和 2δ/5，故恰在 δ = 5 时相消。

[PI-01 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q207) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q207)

## Q208 · Why use (1−2t)(1−3t) in the quadratic change of variable?

Within the specified family, nonnegative integers u,v and a pure n weight require (u−v)²+4(u+v) = 21. The only unordered solutions are {2,3} and {0,3}. The latter gives a divergent series.

### 二次换元为何选 (1−2t)(1−3t)？

在文中的参数族内，要求非负整数 u,v 且只留下 n 权重，得到 (u−v)²+4(u+v) = 21。无序解只有 {2,3} 与 {0,3}，后一组的级数发散。

[PI-01 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q208) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q208)

## Q209 · What convergence factor does the real cubic root give for the level 23 series?

Let ρ be the real root of u³−u−1 = 0 and set L = 4+ρ. The limsup of the nth roots of the absolute terms in the main series is (L+√(L²−24))/12, about 0.61758430.

### 三次实根给出的 23 级级数收敛因子是多少？

设 ρ 为 u³−u−1 = 0 的实根，L = 4+ρ。主公式各项绝对值的 n 次根上极限为 (L+√(L²−24))/12，约 0.61758430。

[PI-01 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q209) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q209)

## Q210 · Can this series for π be inverted to recover the prime count π(x)?

The coefficients and the specified polynomial recover A. Set hₙ = −[qⁿ]D log(A/q) with D = q d/dq. Count n from 2 through x satisfying hₙ = n+1, adding 23 to the set of primes if x ≥ 23. The value of π alone is insufficient.

### 能从这条圆周率公式反推素数计数 π(x) 吗？

需给出系数序列和指定多项式才能反演 A。设 hₙ = −[qⁿ]D log(A/q)，D = q d/dq。统计 2 至 x 中满足 hₙ = n+1 的整数，并在 x ≥ 23 时补计 23。单独知道 π 的数值不够。

[PI-01 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-01/Pi23.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q210) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q210)

## Q211 · How does the probability generating function P of the first determination depth give a series for 1/π?

Set μ = P′(1), let Q be the least positive integer making every Qʲ Pr(J=j) integral, and set β = 32Q. Take H(u) = Σₖ≥₀ binom(2k,k)²uᵏ. With Cₙ the coefficient of tⁿ in H(P(βt)/32)², the series Σₙ≥₁ nCₙ/βⁿ equals 2μ/π.

### 给定首次判定深度的概率生成函数 P，怎样构造 1/π 级数？

令 μ = P′(1)，Q 为使 Qʲ Pr(J=j) 全为整数的最小正整数，β = 32Q。取 H(u) = Σₖ≥₀ binom(2k,k)²uᵏ，令 Cₙ 为 H(P(βt)/32)² 的 tⁿ 系数，则 1/π = (1/(2μ)) Σₙ≥₁ nCₙ/βⁿ。

[PI-02 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q211) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q211)

## Q212 · How can two p-adic valuations be compared without knowing the polynomial coefficients?

On the additive integer lattice, vₚF(x) ≤ vₚF(y) exactly when for every k ≥ 1 some integer vector z satisfies F(x) ∣ F(y+pᵏz). Use vₚ(0) = +∞. This criterion ranges over all depths.

### 不知道多项式系数，怎样比较两个函数值的 p 进赋值？

在带加法的整数格上，vₚF(x) ≤ vₚF(y) 当且仅当每个 k ≥ 1 都存在整数向量 z，使 F(x) 整除 F(y+pᵏz)。零值赋值取正无穷。该检验涉及全部层。

[PI-02 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q212) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q212)

## Q213 · How do the unresolved proportions Sⱼ determine the mean first determination depth?

Under normalized Haar measure, Sⱼ = Pr(J > j) and S₀ = 1. Thus Pr(J=j) = Sⱼ₋₁−Sⱼ and μ = Σⱼ≥₀ Sⱼ. In this polynomial model the tail generating function is rational with radius greater than one, so μ is a positive rational number.

### 如何由各层未确定比例 Sⱼ 求首次判定深度的均值？

在归一化 Haar 测度下，Sⱼ = Pr(J > j)，S₀ = 1。因此 Pr(J=j) = Sⱼ₋₁−Sⱼ，μ = Σⱼ≥₀ Sⱼ。文中多项式模型的尾概率生成函数有理且收敛半径大于 1，故均值为正有理数。

[PI-02 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q213) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q213)

## Q214 · Can repetition along a single direction distinguish t² from t(t−8)?

Yes at p = 2. The unresolved proportions agree through the first three levels. From modulus 16 onward, t(t−8) has one additional unresolved class. The two mean depths are 2 and 17/8, respectively.

### 只沿一个方向做整数重复，能区分 t² 和 t(t−8) 吗？

在 p = 2 时可以。两条未确定比例序列在前三层相同，从模 16 起 t(t−8) 多出一个未确定类。两者的平均判定深度分别为 2 和 17/8。

[PI-02 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q214) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q214)

## Q215 · Where does the constant 32 in the unified π formula come from?

Squared central binomial coefficients introduce a scale of 16. The normalized function K(u) = H(u/16) has complementary symmetry at 1/2. Evaluating K at P(βt)/2 gives H(P(βt)/32).

### 统一圆周率公式中的常数 32 从哪里来？

中心二项式平方的尺度为 16，归一化函数 K(u) = H(u/16) 的互补对称点为 1/2。把 P(βt)/2 代入 K，就得到 H(P(βt)/32)。

[PI-02 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q215) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q215)

## Q216 · From which side do the truncated first-determination estimates approach π?

For the stated case with d₁ > 0, let S_N sum the first N terms nCₙ/βⁿ. Then π_N = 2μ/S_N decreases to π from above. With P(s) = 2, s > 1 and ρ = 1/s, the error is asymptotic to ρ^(N+1) log N / (μ(1−ρ)).

### 截断首次判定级数得到的 π 近似值从哪一侧收敛？

在文中 d₁ > 0 的情形，记 S_N 为前 N 项 nCₙ/βⁿ 之和，则 π_N = 2μ/S_N 从上方递减至 π。令 s > 1 满足 P(s) = 2，ρ = 1/s，则 π_N−π ∼ ρ^(N+1) log N / (μ(1−ρ))。

[PI-02 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q216) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q216)

## Q217 · When does one exact convergence factor determine the full depth distribution?

Assume a known bound h on both degrees of reduced P. Sum m ≥ 2h−1 independent depths. For known m the exact algebraic rate ρₘ fixes P uniquely via P(1/ρₘ) = 2^(1/m). A rounded decimal does not suffice.

### 一次精确的收敛因子在什么条件下能恢复整个判定分布？

若既约 P 的分子与分母次数都不超过已知的 h，取 m ≥ 2h−1 次独立深度之和。已知 m 和精确代数因子 ρₘ 后，由 P(1/ρₘ) = 2^(1/m) 可唯一确定 P。有限位小数不够。

[PI-02 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q217) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q217)

## Q218 · How do unresolved proportions combine for a product of polynomials in disjoint variables?

At the same prime and depth j, nonzero F and G in disjoint variables satisfy Sⱼ(FG) = Sⱼ(F)+Sⱼ(G)−Sⱼ(F)Sⱼ(G). Raising F to a positive integer power in the same variables preserves its original divisibility relation.

### 两个独立变量多项式相乘时，未确定比例如何合并？

对同一素数和同一深度 j，非零多项式 F、G 的变量分开时，Sⱼ(FG) = Sⱼ(F)+Sⱼ(G)−Sⱼ(F)Sⱼ(G)。同一变量上的 Fᵐ 则保持原整除关系。

[PI-02 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q218) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q218)

## Q219 · Does a quadratic degree bound give a uniform congruence depth for distinguishing roots?

No. For every L ≥ 1, X² and X(X−2ᴸ) have equal unresolved proportions at p = 2 through depth L. They first differ at L+1. The latter reduced generating function has maximum degree L+2.

### 把原多项式限制为二次式，能否统一限制区分根所需的同余深度？

不能。对任意 L ≥ 1，X² 和 X(X−2ᴸ) 在 p = 2 的前 L 层有相同的未确定比例，直到第 L+1 层才分开。后者既约生成函数的最高次数为 L+2。

[PI-02 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q219) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q219)

## Q220 · Do determination-depth distributions at every prime identify the original polynomial?

No. X and X−1 have the same proportions at every depth and prime, yet only X vanishes at the origin. Counting the proportions discards residue-class labels.

### 已知所有素数处的判定深度分布，能否唯一找回原多项式？

不能。X 和 X−1 在每个素数上的各层比例相同，但只有 X 在原点为零。统计各层比例时丢失了同余类的标签。

[PI-02 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-02/Pi-General.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q220) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q220)

## Q221 · Does one-way preservation of divisibility between two polynomials imply preservation in both directions?

Yes. For nonconstant integer polynomials on the same coordinate lattice, if F(x) ∣ F(y) implies G(x) ∣ G(y) for all x,y, their tables coincide. Removing content and dividing each multiplicity vector by its gcd leaves the same polynomial up to sign.

### 两个多项式之间只要求单向保持整除，能推出双向保持吗？

能。对同一带坐标整数格上的非常数整系数多项式，若对所有 x,y 都有 F(x) ∣ F(y) ⇒ G(x) ∣ G(y)，则两张整除表相同。去除内容并将各自的因子重数除以其最大公约数后，两式至多相差整体符号。

[PI-03 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q221) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q221)

## Q222 · Do identical first determination depths under all integer affine substitutions imply identical divisibility tables?

No. XY and X²Y have identical first depths for valuation constancy at every prime. At x = (p,1) and y = (1,p), the first gives p at both points, while the second would require p² to divide p.

### 所有整数仿射代换后的首次判定深度相同，整除表就相同吗？

不一定。XY 和 X²Y 在任一素数下判定赋值恒定的首次深度相同。但从 x = (p,1) 到 y = (1,p)，前者的值均为 p，后者要求 p² 整除 p，故判断不同。

[PI-03 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q222) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q222)

## Q223 · How can one prime compare the multiplicities of different factors in two polynomials?

Choose a prime avoiding contents and exceptions where each factor has a smooth point off the others. Lifting factor i to exact order k gives valuations k mᵢ and k nᵢ. If F-equalities of valuations imply G-equalities, testing positive mᵢ,mⱼ at orders mⱼ,mᵢ gives mⱼ nᵢ = mᵢ nⱼ.

### 怎样用同一个素数比较两个多项式中不同因子的重数？

选一个避开内容和例外、各因子有分离光滑点的素数。沿第 i 个因子提升到恰好第 k 层，两个赋值为 k mᵢ 和 k nᵢ。若 F 的局部等值在 G 下保持，对正重数 mᵢ,mⱼ 交叉取层数 mⱼ,mᵢ，得 mⱼ nᵢ = mᵢ nⱼ。

[PI-03 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q223) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q223)

## Q224 · How can local row densities identify the squarefree part of a polynomial?

Take all rational polynomials H such that, for all but finitely many primes p and every lattice point x, uₚ(x) < 1 implies H(x) ≡ 0 (mod p). The resulting ideal is generated by the product of the distinct irreducible factors of F. Without a degree bound, finitely many queries need not suffice.

### 如何由局部成立比例找出多项式的无平方因子部分？

取所有有理系数多项式 H，使得对除有限个例外以外的每个素数 p 和所有整数点 x，uₚ(x) < 1 都推出 H(x) ≡ 0 (mod p)。所得理想由 F 的互异不可约因子之积生成。没有次数界时不保证有限查询即可完成。

[PI-03 · p. 4](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=4) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q224) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q224)

## Q225 · How can single-row and two-row natural densities decide whether F(x) divides F(y)?

Evaluate both rows at the same z. Let u(y) be the density of F(y) ∣ F(z) and u({x,y}) the density of both rows holding together. The desired divisibility holds exactly when u(y) = u({x,y}). Independent samples cannot replace this shared test.

### 只用单行和双行的自然密度怎样判断 F(x) 是否整除 F(y)？

在同一个测试点 z 上读取两行。记 u(y) 为 F(y) ∣ F(z) 的密度，u({x,y}) 为两行同时成立的密度。所求整除成立当且仅当 u(y) = u({x,y})。两次独立抽样不能代替共同测试。

[PI-03 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q225) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q225)

## Q226 · When does preservation of divisibility by right multiplication imply a multiplicative identity?

Suppose a bilinear lattice product has a rational left identity e. If for a Zariski dense set of integral y and all lattice points x,z, F(x) ∣ F(z) implies F(x∗y) ∣ F(z∗y), the nonconstant polynomial F is homogeneous, F(e) ≠ 0 and F(x∗y)F(e) = F(x)F(y).

### 只要求右乘保持整除，什么时候能推出多项式的乘法公式？

设整数格上的双线性乘法有有理左单位元 e。若对 Zariski 稠密的一族整数点 y 及所有整数点 x,z，F(x) ∣ F(z) 推出 F(x∗y) ∣ F(z∗y)，则非常数 F 齐次，F(e) ≠ 0，且 F(x∗y)F(e) = F(x)F(y)。

[PI-03 · p. 6](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=6) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q226) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q226)

## Q227 · How do second and third derivatives at the identity recover the symmetric part of multiplication?

For a compatible product with two-sided identity e, set N = F*/F*(e). Let B and T be the negative second and the third differential of log N at e. Then B((u∗v+v∗u)/2,w) = T(u,v,w)/2. Nondegenerate B determines the symmetric part uniquely. In the degenerate case it is recovered modulo ker B.

### 怎样从单位元处的二阶和三阶微分恢复乘法的对称部分？

对有双侧单位元 e 的相容乘法，令 N = F*/F*(e)，B 和 T 分别为 log N 在 e 处的负二阶微分和三阶微分。则 B((u∗v+v∗u)/2,w) = T(u,v,w)/2。B 非退化时唯一解出对称部分，退化时可在模 ker B 的商空间上恢复。

[PI-03 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q227) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q227)

## Q228 · With coordinates and a two-sided identity fixed, how can uniqueness of a compatible lattice product be tested?

Require F*(e) ≠ 0 and that over the algebraic closure F*/F*(e) is a product of positive integral powers of d independent linear forms, each taking value 1 at e. The lattice image must be closed under coordinatewise multiplication, testable on basis pairs. These conditions are necessary and sufficient. The unique product is commutative and associative.

### 固定坐标和双侧单位元后，怎样判定相容格乘法是否唯一？

要求 F*(e) ≠ 0，且在代数闭包上 F*/F*(e) 为 d 个线性无关齐次线性式的正整数幂之积，各式在 e 取值 1，格的像对逐坐标乘法封闭。这些条件充要，封闭性只须检查基向量对。唯一的乘法必交换且结合。

[PI-03 · p. 8](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=8) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q228) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q228)

## Q229 · How does the convergence factor recover the probability of a divisibility event paired with a certain event?

For 0 < u ≤ 1 the factor ρ = (1+u)²/(1+6u+u²) decreases strictly with range [1/2,1). Set t = √(2−1/ρ). Then u = (1−t)/(1+t). A root row is marked separately by ρ = 1 and excluded from the series.

### 把一个整除事件与恒真事件配对后，怎样由收敛因子反解其成立比例？

对 0 < u ≤ 1，ρ = (1+u)²/(1+6u+u²) 严格递减，值域为 [1/2,1)。令 t = √(2−1/ρ)，则 u = (1−t)/(1+t)。零点行单独记作 ρ = 1，不代入级数。

[PI-03 · p. 14](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=14) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q229) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q229)

## Q230 · For F = (X−1)²(X²+1)³, how can the multiplicity ratio be read at p = 5?

The first equality occurs at order 3 for the linear factor and 2 for the quadratic. For instance 126−1 = 5³, 7²+1 = 2·5² and u₅(126) = u₅(7) = 11/125. This gives the ratio 2∶3. The table cannot exclude common multiples such as 4∶6.

### 对 F = (X−1)²(X²+1)³，如何在 p = 5 读出重数比？

一次因子第 3 层与二次因子第 2 层首次等值。例如 126−1 = 5³，7²+1 = 2·5²，且 u₅(126) = u₅(7) = 11/125。这给出重数比 2∶3，整除表无法排除 4∶6 等共同倍数。

[PI-03 · p. 15](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-03/Pi-Reconstruction.pdf#page=15) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q230) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q230)

## Q231 · Which acceleration settings guarantee a four-term truncation error below 10⁻¹⁹³ for 1/π?

Use r = 3, level j = 4 and an empty event list, keeping n = 0 through 3. Rational upper bounds control the n = 4 term separately and then the remaining tail. This bound covers series truncation in that setting only and excludes floating-point rounding.

### 哪一种加速设置能保证只取四项就使 1/π 的截断误差小于 10⁻¹⁹³？

取 r = 3，迭代至 j = 4，事件列表为空，保留 n = 0 至 3。文中用有理上界单列 n = 4 项，再控制其余尾项。该界只针对此设置下的级数截断，不含浮点舍入。

[PI-04 · p. 1](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=1) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q231) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q231)

## Q232 · Do nonnegativity, duality and a final valuation of 2 guarantee nondecreasing valuations?

No. The counting block with prescribed ratio (1,1,3) has step function ⌊5x⌋−⌊3x⌋ on 0 ≤ x < 1, with a drop at 1/3. For p = 101 the valuation is 1 at n = 33 and drops to 0 at n = 34.

### 整除层数非负、有对偶性且终值为 2，能保证层数非降吗？

不能。取指定次数比为 (1,1,3) 的排列计数块，阶梯函数在 0 ≤ x < 1 上为 ⌊5x⌋−⌊3x⌋，在 1/3 处下降。取 p = 101 时，第 33 项赋值为 1，第 34 项降为 0。

[PI-04 · p. 2](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=2) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q232) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q232)

## Q233 · How can one large prime select the four hypergeometric parameter pairs in balanced permutation counts?

In this factorial-ratio model let h, the sum of the category counts minus one per block, equal 2. With maximum block size M₀ and a prime p > M₀², nondecreasing vₚ(Hₙ) for 0 ≤ n < p selects precisely (1/r,1−1/r) for r = 2,3,4,6. The first index with p ∣ Hₙ is ⌈p/r⌉.

### 均衡排列计数中，怎样用一个大素数筛出四组超几何参数？

在文中的阶乘比模型中，设各块的类别数减一后总和 h = 2，最大块规模为 M₀。取素数 p > M₀²，要求 vₚ(Hₙ) 在 0 ≤ n < p 非降，恰好得到 (1/r,1−1/r)，其中 r = 2,3,4,6。首次被 p 整除的下标为 ⌈p/r⌉。

[PI-04 · p. 3](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=3) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q233) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q233)

## Q234 · What derivative identity for 1/π follows from complementary solutions at the symmetry point?

For a = 1/r with r ∈ {2,3,4,6}, let Fᵣ be the Gauss hypergeometric function with parameters a,1−a and 1. The complementary solutions give (Fᵣ²)′(1/2) = 4 sin(π/r)/π. The substitution z = 4x(1−x) has zero derivative there, so the folded formula uses a one-sided limit.

### 互补解在对称点如何给出含 1/π 的导数恒等式？

取 a = 1/r，r ∈ {2,3,4,6}，令 Fᵣ 为上参数 a,1−a、下参数 1 的高斯超几何函数。互补解的常数关系在 x = 1/2 给出 (Fᵣ²)′(1/2) = 4 sin(π/r)/π。换元 z = 4x(1−x) 在此处导数为零，折叠后须取单侧极限。

[PI-04 · p. 5](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=5) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q234) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q234)

## Q235 · Which parameters give compatible solution spaces after the zeros are exchanged in the two-zero, one-pole family?

Normalize X = cu/(1+u)^(m+1) to have maximum 1 on the positive axis, and take Y = X(1/(du)). Requiring the two pulled-back solution spaces to differ by a common scalar function leaves (r,m,d) = (3,2,1/4), (4,3,1/9) or (6,2,1/16). The classification is confined to this family.

### 在规定的两零点、单极点换元中，哪些参数使交换零点后的解空间相容？

对正轴最大值归一到 1 的 X = cu/(1+u)^(m+1) 和 Y = X(1/(du))，要求两个拉回解空间只差共同的标量函数。只有 (r,m,d) = (3,2,1/4)、(4,3,1/9)、(6,2,1/16) 三组。分类限于这类换元。

[PI-04 · p. 7](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=7) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q235) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q235)

## Q236 · What are the initial evaluation points and subsequent orders of contraction for the three compatible transformations?

For r = 3,4,6 the starting values x₀ are 2/27, 1/2401 and 8/1331. Solve X(u) = xⱼ on 0 < u < 1/m and set xⱼ₊₁ = Y(u). The points decrease to zero with xⱼ₊₁ ∼ dᵐ c^(1−m) xⱼᵐ, where m is 2,3,2 respectively.

### 三种相容变换的初始求值点和后续收缩阶分别是什么？

r = 3,4,6 的初值 x₀ 依次为 2/27、1/2401、8/1331。每步在 0 < u < 1/m 解 X(u) = xⱼ，再取 xⱼ₊₁ = Y(u)。求值点递减至零，xⱼ₊₁ ∼ dᵐ c^(1−m) xⱼᵐ，三者的 m 依次为 2,3,2。

[PI-04 · p. 10](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=10) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q236) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q236)

## Q237 · At a fixed evaluation point, does adding a further event speed convergence?

No. For 0 < u ≤ 1, independent pairing gives λ = ((1−u)/(1+u))² and multiplies U(z) by (1−λ)/(1−λz). For 0 < z < 1 the factor is below one for a noncertain event, so the root ρ of U(ρ) = x increases. A certain event leaves it unchanged.

### 在求值点固定时，多加入一条判定会加快级数收敛吗？

不会。对 0 < u ≤ 1，独立配对给出 λ = ((1−u)/(1+u))²，生成函数 U(z) 多乘 (1−λ)/(1−λz)。在 0 < z < 1 上，非恒真事件使该因子小于 1，故 U(ρ) = x 的根 ρ 增大。恒真事件使它不变。

[PI-04 · p. 11](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=11) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q237) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q237)

## Q238 · Why is the convergence factor different from 1/614688 in the integer series with denominator 614688ⁿ?

For r = 4, j = 0 and one event of probability 1/2, U(z) = 8z/(9−z). The exact root convergence factor is ρ = 9/19209. Clearing denominators gives M = 288 and M/ρ = 614688. The growth of the integer coefficients also contributes.

### 含 614688ⁿ 分母的整数级数，为什么收敛因子不是 1/614688？

取 r = 4、j = 0 和单个比例 1/2，U(z) = 8z/(9−z)。精确根收敛因子为 ρ = 9/19209。清分母尺度 M = 288 使 M/ρ = 614688，整数系数本身的增长也要计入。

[PI-04 · p. 12](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=12) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q238) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q238)

## Q239 · Why does each square-root iteration exactly double the algebraic degree of xⱼ?

On the r = 3 branch with v₀ = 1/2 each step adds at most one square root. The normalized 2-adic valuation is ν(xⱼ) = 2−2^(−j), so the powers from 1 through xⱼ^(2ʲ−1) have distinct fractional parts of their valuations. They are linearly independent over the rationals. Both degree bounds equal 2ʲ.

### 平方根迭代为何使参数 xⱼ 的代数次数每轮恰好翻倍？

在 r = 3、v₀ = 1/2 的分支上，每步至多添一个平方根。归一化 2 进赋值满足 ν(xⱼ) = 2−2^(−j)，所以从 1 到 xⱼ^(2ʲ−1) 的各次幂赋值小数部分互异，因而在有理数域上线性无关。上下界同为 2ʲ。

[PI-04 · p. 13](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=13) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q239) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q239)

## Q240 · How many event probabilities can one exact accelerated convergence factor recover, and can it identify their labels?

At a known level j on the r = 3 branch, assume at most 2ʲ noncertain events, each of positive rational probability. The exact algebraic ρ determines the multiset of these probabilities. It loses label order. Counting certain events requires the total count. The guarantee of 2ʲ is not proved optimal.

### 一次精确的加速收敛因子能恢复多少条事件比例，能找回各自的标签吗？

在 r = 3 的已知第 j 层，若非恒真事件至多 2ʲ 条且比例为正有理数，精确代数读数 ρ 唯一确定这些比例的多重集。标签顺序丢失，恒真事件数需由已知总数补出。2ʲ 是可保证的条数，最优性未证。

[PI-04 · p. 14](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/archive/PI-04/PiDuality.pdf#page=14) · [JSON](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions/Q240) · [Cite](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q240)

## GitHub supplement · 三阶等值与标记加法

[Bilingual guide · 双语导读](archive/Recognition-and-Lift.md) · [JSON Lines](questions.jsonl)

<a id="q241"></a>

## Q241 · Can a ternary equality table identify an order?

For rank at least two, the criterion on pp. 2–3 requires jointly separating equivalence partitions, a unique zero label, transitivity of the prescribed translation group and finite separation width at least two. The movable-operator orbit, infinite cyclic quotient and trace-zero calibration use the same candidate unit. These conditions are necessary and sufficient for an ordinary-trace order. The full table determines marked addition and the order up to isomorphism.

### 仅凭三阶等值表能否识别整序？

秩至少为二时，原稿第 2–3 页给出普通迹整序的充要判据。须有联合分离的等价分划、唯一零标签、指定平移群的传递性、有限且至少为二的分离宽度，以及同一候选单位上的移动轨道、无限循环商和迹零校准。由此唯一确定标记加法，并在同构意义下恢复整序。

[AHG-R11 · pp. 2–8](archive/AHG-Recognition.pdf#page=2) · [TeX](archive/AHG-Recognition.tex) · [Python](archive/AHG-Recognition.py) · [JSONL](questions.jsonl#L241)

<a id="q242"></a>

## Q242 · How many extra integral functionals separate tensor powers with ordinary trace?

For a unital order A in a product of number fields, allow arbitrary multiplicative backgrounds for each reading. The minimum number of extra integral functionals separating residues at every prime power on the n-fold integral tensor power is c_n=c_1^n. Take c_1 as the maximum socle dimension over the corresponding residue field among nonfield local factors of A/pA for all primes. The empty maximum is zero.

### 普通迹下，张量幂最少需要补充多少个整线性泛函？

对数域直积中的含幺整序 A，允许每条读数乘任意背景。使 n 重整数张量幂在全部素数幂下可分离的最少新增泛函数量为 c_n=c_1^n。c_1 是各 A/pA 的非域局部因子的底层在其剩余域上的最大维数，空集取零。

[AHG-R11 · pp. 11–12](archive/AHG-Recognition.pdf#page=11) · [TeX](archive/AHG-Recognition.tex) · [Python](archive/AHG-Recognition.py) · [JSONL](questions.jsonl#L242)

<a id="q243"></a>

## Q243 · Can identical trace matrices yield exponentially different recovery costs?

Yes. Take θ^d=2, d≥3, p prime and m≥1. The orders A=ℤ[p^(2m)θ] and B=ℤ+p^(dm)ℤ[θ] have identical trace matrices in the specified bases. All arities agree modulo p^s for s=v_p(2d)+2dm. Yet c_n(A)=1 and c_n(B)=(d−1)^n. At d=4, p=2, m=1 they agree modulo 2048 and ternary tests modulo 4096 distinguish them.

### 相同迹矩阵能否对应指数分离的恢复成本？

可以。θ^d=2，d≥3，p 为素数，m≥1。A=ℤ[p^(2m)θ] 和 B=ℤ+p^(dm)ℤ[θ] 按指定基具有相同迹矩阵。所有阶的迹模 p^s 相同，其中 s=v_p(2d)+2dm，但 c_n(A)=1，c_n(B)=(d−1)^n。四维例模 2048 相同，模 4096 的三阶判零可分辨。

[AHG-R11 · pp. 17–18](archive/AHG-Recognition.pdf#page=17) · [TeX](archive/AHG-Recognition.tex) · [Python](archive/AHG-Recognition.py) · [JSONL](questions.jsonl#L243)

<a id="q244"></a>

## Q244 · What depth of ternary divisibility tests detects zero products modulo p?

In an established ordinary-trace order put t_z=min_{u,w} v_p Tr(uwz). Then xy∈pA iff v_p Tr(xyz)>t_z for every effective background z. Depth s_p+1 suffices, where s_p is the largest p-adic Smith valuation of the trace matrix. Finite samples must also cover the required normalized directions.

### 三阶判零需要多深才能识别模 p 零乘积？

对确认的普通迹整序，令 t_z=min_{u,w} v_p Tr(uwz)。则 xy∈pA 当且仅当每个有效背景 z 都满足 v_p Tr(xyz)>t_z。设 s_p 为迹矩阵最大 Smith 因子的 p 进赋值，深度 s_p+1 足够。有限样本还须覆盖所需的归一化方向。

[AHG-R11 · pp. 13–15](archive/AHG-Recognition.pdf#page=13) · [TeX](archive/AHG-Recognition.tex) · [Python](archive/AHG-Recognition.py) · [JSONL](questions.jsonl#L244)

<a id="q245"></a>

## Q245 · Do signed repetition and all prime-power divisibility tests determine marked addition?

For an ordinary-trace order of rank at least two and fixed arity r≥2, the data determine absolute readings and rank. Independent sign flips on rational lines remain. Two choices induce the same addition precisely when they differ by a global sign.

### 有符号重复和全部素数幂判零能否确定标记加法？

在秩至少二、固定阶数 r≥2 的普通迹整序中，它们确定绝对值表及秩。各有理方向仍能独立翻号。两种定向给出同一加法当且仅当相差一个整体符号。

[AHG-R12 · pp. 7–9](archive/AHG-Lift.pdf#page=7) · [TeX](archive/AHG-Lift.tex) · [Python](archive/AHG-Lift.py) · [JSONL](questions.jsonl#L245)

<a id="q246"></a>

## Q246 · Which fixed moduli restore addition on the original labels?

Under Q245, also compare readings modulo M≥2 with identical backgrounds. Let D=exp(A^∨/A) be the exponent of the ordinary-trace dual quotient. Marked addition is unique iff M does not divide 2D. For ℤ[√2], D=4. Moduli 3 and 16 suffice, while 8 does not.

### 哪个固定模数能恢复原标签上的加法？

在 Q245 的资料上增加固定模数 M≥2 的同背景等值比较。设 D=exp(A^∨/A) 为普通迹对偶格商的指数。标记加法唯一当且仅当 M 不整除 2D。对 ℤ[√2]，D=4，模 3、16 足够，模 8 不足。

[AHG-R12 · pp. 11–13](archive/AHG-Lift.pdf#page=11) · [TeX](archive/AHG-Lift.tex) · [Python](archive/AHG-Lift.py) · [JSONL](questions.jsonl#L246)

## GitHub supplement · Trace heights and the fourth tensor power · 迹高度与四次张量幂

[Bilingual guide · 双语导读](archive/AHG-Identities.md) · [JSON Lines](questions.jsonl)

<a id="q247"></a>

## Q247 · What can a single rational function of height increments recover?

Let O be a finite product of maximal rings of integers of finite extensions of Q_p. Sample x uniformly in O/p^N O. Let w_j(x) be the base-p logarithm of the image size of y↦(z↦Tr(xyz) mod p^j). Put Δ_N=w_N−w_{N−1} and R_N(t)=E[Δ_N(t/p)^{w_N}]/E[(t/p)^{w_N}]. The exact rational function determines the joint probability distribution of the two adjacent layers. Pairwise coprime denominators and second differences of numerator coefficients recover visible triples (L_i,f_i,h_i), where L_i=max(Ne_i−d_i,0)>0 and h_i=min(e_i,L_i).

### 一个高度增量有理函数可以恢复什么？

令 O 为有限个 Q_p 扩域的最大整环直积，均匀取 x∈O/p^N O。w_j(x) 为 y↦(z↦Tr(xyz) mod p^j) 的像大小的 p 底对数。设 Δ_N=w_N−w_{N−1}，R_N(t)=E[Δ_N(t/p)^{w_N}]/E[(t/p)^{w_N}]。精确有理函数 R_N 唯一确定相邻两层的联合概率分布。利用分母两两互素及分子系数的二阶差分恢复可见三元组 (L_i,f_i,h_i)，其中 L_i=max(Ne_i−d_i,0)>0，h_i=min(e_i,L_i)。

[AHG-R13 · pp. 2–4](archive/AHG-Identities.pdf#page=2) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [JSONL](questions.jsonl#L247)

<a id="q248"></a>

## Q248 · When do height increments recover all local parameters?

In the Q247 model with known total rank b=∑e_i f_i, R_N(+∞)=b iff N≥1+max_i⌈d_i/e_i⌉. At that depth e_i=h_i and d_i=Nh_i−L_i recover the multiset of (e_i,f_i,d_i). For the maximal order of a number field K, log|Disc(K)|=∑_p log(p)∑_{N≥1}(b−R_{p,N}(+∞)). This sum is a layered expression of the classical discriminant, equivalent to the Smith valuation calculation in AHG-R11 p. 15. The parameter multiset does not determine the local fields up to isomorphism.

### 何时能从高度增量恢复全部局部参数？

在 Q247 模型且已知总秩 b=∑e_i f_i 时，R_N(+∞)=b 当且仅当 N≥1+max_i⌈d_i/e_i⌉。此时 e_i=h_i、d_i=Nh_i−L_i，得到 (e_i,f_i,d_i) 多重集。对数域 K 的最大整环，log|Disc(K)|=∑_p log(p)∑_{N≥1}(b−R_{p,N}(+∞))。该求和式是经典判别式的分层表达，与 AHG-R11 第15页的 Smith 赋值计算等价。参数多重集不确定局部域的同构类。

[AHG-R13 · p. 4](archive/AHG-Identities.pdf#page=4) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [JSONL](questions.jsonl#L248)

<a id="q249"></a>

## Q249 · Can separate histograms at finitely many depths replace paired observations?

In general, no. For p=2, b=5 and N=2, the multisets A={(4,1,4),(1,1,0)} and B={(3,1,2),(2,1,2)} have identical marginal histograms at both layers. Among 1024 inputs per model, (w_2,w_1)=(2,1) occurs 32 times and zero times respectively. If total rank may grow with the depth set, distinct models can agree on separate histograms at any prescribed finite set of depths. This does not preclude recovery at sufficient depth when rank is fixed.

### 独立统计有限多个深度能否替代跨层联合读数？

一般不能。p=2、b=5、N=2 时，参数多重集 A={(4,1,4),(1,1,0)} 与 B={(3,1,2),(2,1,2)} 的两张边缘频数完全相同，而在各 1024 个输入中，(w_2,w_1)=(2,1) 的次数分别为 32、0。允许总秩随深度集合增长时，任意预选有限多个深度也有同时具有相同边缘频数的不同模型。这不排除固定秩下充分深度的反演。

[AHG-R13 · p. 5](archive/AHG-Identities.pdf#page=5) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [JSONL](questions.jsonl#L249)

<a id="q250"></a>

## Q250 · When can uniform inversion from one histogram fail as depth increases?

For every prime p≥7, fix total rank b=7p−1 in the product-of-maximal-local-orders model of Q247. Given only the complete histogram at depth N, the depths guaranteeing unique recovery of the (e,f,d) parameter multiset for every such model are exactly {2p+1}∪{N≥3p+1}. For p=7, b=48, depth 15 suffices, each depth 16–21 has a counterexample, and every depth from 22 suffices. This is a single-layer assertion. Retaining the previous data preserves already obtained information.

### 何时单层频数的统一反演保证会随深度失效？

对任意素数 p≥7，在 Q247 的局部最大整环直积模型中固定 b=7p−1。只保留深度 N 的完整频数时，对该秩所有模型保证唯一恢复 (e,f,d) 参数多重集的深度集合恰为 {2p+1}∪{N≥3p+1}。例如 p=7、b=48 时，第15层足够，第16至21层各有反例，第22层起均足够。结论只适用于当前层单独给出，保留历史数据时不会丢失已知信息。

[AHG-R13 · pp. 6–7](archive/AHG-Identities.pdf#page=6) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [JSONL](questions.jsonl#L250)

<a id="q251"></a>

## Q251 · What is the minimum index of a normalized integral unimodular sublattice in the fourth tensor power?

Let L be a free integral lattice of rank b≥1, G its nonsingular symmetric integral Gram matrix, d its largest Smith invariant and D=|det G|. Among full-rank sublattices M of L^{⊗4} for which dividing the restricted form by a common positive integer gives an integral unimodular form, the minimum index is I_4(G)=(d^b/D)^{2b³}, attained with normalization scalar d⁴. Smith invariants and determinants give the lower bound, achieved using local orthogonal blocks, cyclic groups of four blocks and the Chinese remainder theorem. M need not be closed under multiplication.

### 四次张量幂的最小归一化整幺模子格指数是多少？

设 L 是秩 b≥1 的自由整数格，G 是非退化整对称配对矩阵，d 为最大 Smith 因子，D=|det G|。在 L^{⊗4} 的满秩子格 M 中要求受限配对除以某个共同正整数后整且幺模，最小指数 I_4(G)=(d^b/D)^{2b³}，可取归一化标量 d⁴。证明以 Smith 因子及行列式给出下界，用局部正交块、四元循环及中国剩余定理实现下界。M 无须对乘法封闭。

[AHG-R13 · pp. 8–9](archive/AHG-Identities.pdf#page=8) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [JSONL](questions.jsonl#L251)

<a id="q252"></a>

## Q252 · Why is four the least universally sufficient tensor power?

Under Q251, G=diag(1,3) excludes tensor powers one and two, and G=diag(1,1,3) excludes power three. The finite discriminant pairings at 3 obstruct the required self-dual subgroup. The construction for power four holds for every nonsingular symmetric integral form. For G=diag(1,3) the fourth-power example uses scale 81 and index 3¹⁶=43046721, with normalized determinant 1. Finite computations test examples; the universal assertion rests on the manuscript proof.

### 为什么四次是最小的统一张量次数？

在 Q251 的条件下，取 G=diag(1,3) 可排除一次与二次张量幂，取 G=diag(1,1,3) 可排除三次。模三的有限判别式配对不存在所需的自对偶子群，而四次的构造对全部非退化整对称配对成立。G=diag(1,3) 的四次算例采用共同标量81、指数3¹⁶=43046721，归一化后行列式为1。有限计算核验算例，普适结论依赖原稿证明。

[AHG-R13 · pp. 9–10](archive/AHG-Identities.pdf#page=9) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [JSONL](questions.jsonl#L252)
