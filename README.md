# Arithmetic Height Geometry · 算术高度几何

**Michael Li · Package v1.2.0 · Python ≥ 3.10 · SymPy 1.14.0**

Read ten theorem statements, proofs and scope notes in Chinese and English. Run exact finite examples, compute six reciprocal-pi series and search the [public research archive](https://arithmetic-height-geometry.tendersundae16.chatgpt.site).

本包收录十条定理的中英文陈述、证明与适用范围。安装后，可离线复算有限示例及六组圆周率级数。需要检索公开资料时，可调用只读网络接口。

[English preprint (PDF) · 英文预印本](preprint/main.pdf) · [LaTeX](preprint/main.tex) · [Manuscripts · 22 篇原稿](archive/) · [MCP Registry · 官方目录](https://registry.modelcontextprotocol.io/v0.1/servers?search=arithmetic-height) · [Recorded example · 调用实录](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/discovery/AHG-MCP-demo.mp4)

## Trace heights, lossless recovery and the fourth tensor power · 迹高度、无损恢复与四次张量幂

[AHG-R13 · 双语导读 · Bilingual guide](archive/AHG-Identities.md) · [PDF](archive/AHG-Identities.pdf) · [TeX](archive/AHG-Identities.tex) · [Python](archive/AHG-Identities.py) · [Q247–Q252](questions.md#q247)

An exact rational function recovers the joint distribution of two adjacent trace-height layers in products of maximal local orders. The paper identifies a nonmonotone set of uniformly recovering single-layer depths and gives a sharp minimum-index formula for normalized unimodular sublattices in the fourth tensor power of integral symmetric forms.

在局部最大整环直积中，一个精确的有理函数恢复相邻两层迹高度的联合分布。文中给出单层统一反演深度的非单调集合，并证明整对称配对四次张量幂的归一化幺模子格最小指数公式。完整假设、证明和算例见原稿。软件包及线上接口保持不变。

## Trace equality and tensor recovery · 迹等值与张量恢复

[AHG-R11 and AHG-R12 · 双语导读 · Bilingual guide](archive/Recognition-and-Lift.md) · [AHG-R11 PDF](archive/AHG-Recognition.pdf) · [AHG-R12 PDF](archive/AHG-Lift.pdf) · [Q241–Q246](questions.md#q241)

When can a complete ternary equality table determine an order? How many extra functionals separate its tensor powers? Which modular comparisons restore addition on the original labels? The two manuscripts give criteria, proofs and examples with standalone Python checks.

两篇研究稿给出普通迹整序的识别判据、张量恢复成本的精确乘法律，以及固定模数恢复加法的充要条件。新增双语问答及源文件仅在 GitHub 仓库增补，原软件版本及线上接口保持不变。

## Optimal orderings of two-state matrix products · 二状态矩阵乘积的最优顺序

[AHG-R10 · Bilingual guide · 双语导读](archive/Two-State-Orders/) · [English PDF](archive/Two-State-Orders/Two-State-Orders-EN.pdf) · [中文 PDF](archive/Two-State-Orders/Two-State-Orders-ZH.pdf) · [Code and checks · 复算程序](archive/Two-State-Orders/code/)

For a two-state chain with identity off transitions and a nonzero all-off value, exact queries activating at most three labels recover all minimum-width orders in compact form. The worst-case query complexity is quadratic, even for finding one such order.

在关闭转移为单位阵、全关值非零的二状态链上，每次至多开启三位即可恢复全部最小宽度顺序的紧凑描述。即使仅找一条最优顺序，最坏查询次数也为二次量级。

## One theta series and the recovery of multiplication · 单变量反射与乘法恢复

[AHG-R09 · Bilingual guide · 双语导读](archive/One-Theta.md) · [Chinese PDF · 中文研究稿](archive/One-Theta.pdf) · [TeX](archive/One-Theta.tex) · [Python checks · 复算程序](archive/One-Theta-Checks.py)

The note constructs a Dirichlet series whose nonzero indices determine the ring under the stated hypotheses. The script recovers 44 rank-two multiplication tables. 文中给出从特制级数的非零下标恢复环的条件，并用一对局部同构的环说明普通理想计数的局限。

## Moments, divisibility and reciprocal π · 幂和、整除与圆周率

[Formula guide and exact example · 公式导读与精确算例](archive/Moments-and-Pi.md) · [Recovery threshold · 恢复阶数](archive/Moment-Recovery.pdf) · [Quintic series · 五次级数](archive/Pi-Quintic.pdf) · [Integer levels · 任意整数层](archive/Pi-Pairing.pdf)

Six distinct interior readings require six power sums in the single-layer model. On a cyclic group of order six, the first two sums on each of four divisor layers recover the same multiset. The guide gives the calculation, the conditions for preserving gcds, and two standalone verification scripts.

六个互异的区间内部读数，单独观测需要六阶幂和。在六阶循环群上，同时读取四个约数层的前两阶就能恢复同一多重集。导读给出计算步骤、最大公因式无损的条件及两份独立复算脚本。

## Start here · 使用入口

| Resource · 资料 | In this repository · 本地文件 | Online · 线上入口 |
|---|---|---|
| Ten theorems · 十条定理 | [Bilingual TeX · 双语原文](src/ahg/chapters/) · [JSON](src/ahg/theorems.json) | [English preprint · 英文预印本](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/downloads/AHG-Michael-Li-EN.pdf) · [AHG-10 research archive · 研究包](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/downloads/AHG-10-Research.zip) |
| 252 bilingual questions · 252 道双语问答 | [Markdown](questions.md) · [JSON Lines](questions.jsonl) | [Q001–Q240 · Browse · 浏览](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions) · [Search API · 检索接口](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1/questions) |
| Papers · 论文 | [Main monograph · 主稿](archive/Arithmetic-Height-Geometry.pdf) · [Sequel · 续篇](archive/Height-Reconstruction.pdf) · [π](archive/Pi-General.pdf) | [Papers · 论文目录](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/papers) · [Paper archive · 论文包 v1.1.0](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/downloads/AHG-Papers-v1.1.0.zip) |
| Program access · 调用方式 | [Python](src/ahg/) · [MCP metadata · 服务描述](server.json) | [OpenAPI](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/openapi.json) · [MCP endpoint · 服务端点](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/mcp) |

**Research draft · 研究草稿** — Michael Li, 2026. AI-assisted. This draft has not undergone peer review. ChatGPT 参与了论证、写作与程序测试，研究稿未经同行评审。

## Install and test · 安装与测试

Run these commands from the repository root with Python 3.10 or later. The distribution is `arithmetic-height-geometry`. Import it as `ahg`.

在仓库根目录使用 Python 3.10 或更高版本执行以下命令。安装阶段需要取得 SymPy 及构建依赖。安装后可离线阅读定理和复算示例。

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install .
python -m ahg 03 08
python -m unittest discover -s tests -v
```

On Windows PowerShell, replace the second line with `.\.venv\Scripts\Activate.ps1`. 在 Windows PowerShell 中请用这条命令替换第二行。

## Offline proofs and examples · 离线查阅与复算

```python
import ahg

print(ahg.__version__)
print(ahg.theorem("AHG-03", "zh")["title"])
print(ahg.theorem(3, "en")["statement_tex"])
proof = ahg.theorem("03", "zh")["proof_tex"]
print(ahg.example(8))
# {'hankel': 6, 'ideal': 4, 'cutoff': 2}
```

`ahg.theorem(3)` returns both languages. Each language includes `title`, `statement_tex`, `proof_tex` and `scope_tex`. The installed package includes the original bilingual chapter sources under `ahg/chapters/`. These records correspond to the AHG-10 research edition 1.0.0. The Python package has its own version number. Run `python -m ahg` for all ten examples.

省略语言参数可同时读取中英文。每条记录含标题、陈述、证明、范围及对应的源文件路径。收录的 AHG-10 研究稿版本为 1.0.0，程序包独立编号。运行 `python -m ahg` 可复算十个示例。

## Six reciprocal-pi series · 六组圆周率级数

```python
import ahg

print(ahg.coefficients("cubic", 5))
# (1, 24, 1560, 104640, 7197528, 505068864)
print(ahg.pi_estimate("cubic", 70, digits=24))
# 3.14159265358983859857842
```

The six model keys are `X`, `XY`, `cubic`, `X(X-1)`, `X^2+1` and `X(X-8)`. The `cubic` model denotes X³ − XY² − Y³. Coefficients through order n are integers. The Decimal estimate rounds the finite approximation to `digits` significant digits. Increase n to reduce series truncation error. The six distributions are supplied inputs.

`ahg.height_pi` 使用六组已知分布，不能自动推断任意多项式的分布。`coefficients` 包括第 0 至 n 阶系数。`digits` 指返回值的有效数字位数，级数截断误差取决于 n。

## Trace a question to its source · 从问题追溯原文

The repository includes a v1.2.0 snapshot of Q001–Q240 and the GitHub supplements Q241–Q252. For these twelve records use repository links and the local JSONL file. The hosted API and software release are unchanged. Each line of [questions.jsonl](questions.jsonl) holds a question, its answer, source ID and citation. The source link points to the relevant proof or paper page. You can search locally without a network connection.

仓库中的问答快照独立于已安装的 Python 包。下例从项目根目录读取文件，检索含“第二秩”的问题，输出双语题目、答案和对应原文链接。引用时请核对原文中的条件。

```python
import json
from pathlib import Path

with Path("questions.jsonl").open(encoding="utf-8") as data:
    for line in data:
        item = json.loads(line)
        if "第二秩" in item["question"]["zh"]:
            print(item["id"], item["source"]["original"])
            for lang in ("zh", "en"):
                print(item["question"][lang], item["answer"][lang])
```

For an MCP client that supports Streamable HTTP, use the remote URL in [server.json](server.json). 支持 Streamable HTTP 的 MCP 客户端可使用该文件中给出的远程服务地址。

## Read-only research API · 只读检索接口

```python
from ahg import APIError, Client

client = Client(timeout=15)
try:
    hits = client.questions("高度", limit=3)
    print(hits["count"])
    for row in hits["records"]:
        print(row)
    if hits["records"]:
        detail = client.question(hits["records"][0]["id"])
    page = client.paper("PI-02", page=1)
    live = client.theorem("AHG-03")
except APIError as exc:
    print(exc.status, str(exc))
```

Only explicit client calls send requests. They transmit the supplied search text, IDs and page or result limits to the public archive. Use public search terms. Methods return Python dictionaries and raise `APIError` on transport, HTTP or JSON failures. The default socket timeout is 15 seconds. The response size limit is 8 MiB. The online archive may change independently of the bundled records.

只有主动调用 `Client` 的检索方法才会联网，查询词、编号及页码或数量参数将发往公开站点。请仅输入适合公开检索的内容。返回值为字典，失败时抛出 `APIError`。默认连接与读取超时为 15 秒，响应上限为 8 MiB。线上资料可能与离线快照不同。

| Method · 方法 | GET path · 路径 |
| --- | --- |
| `questions(q, limit=10)` | `/api/v1/questions?q=…&limit=…` |
| `question(record_id)` | `/api/v1/questions/{id}` |
| `paper(record_id, page=1)` | `/api/v1/papers/{id}?page=…` |
| `theorem(record_id)` | `/api/v1/theorems/{id}` |

## Theorems and proofs · 定理与证明

Each ID opens a bilingual TeX chapter. The last column links to the matching computation and tests. 每条定理的编号链接到中英文原稿，末列提供对应算法和测试。

| ID | 定理 | Theorem | Code · 代码 |
|---|---|---|---|
| [AHG-01](src/ahg/chapters/01.tex) | 带标记的单一谱高度恢复读数与乘法 | Recovering readings and multiplication from one tagged height | [t01](src/ahg/t01.py) · [tests](tests/test_01.py) |
| [AHG-02](src/ahg/chapters/02.tex) | 整数整除阈值、模素数选点与对数微分秩 | Divisibility, finite-field packings and logarithmic ranks | [t02](src/ahg/t02.py) · [tests](tests/test_02.py) |
| [AHG-03](src/ahg/chapters/03.tex) | 平方高度表的秩间隙与数域恢复 | A rank gap for squared heights and recovery of a number field | [t03](src/ahg/t03.py) · [tests](tests/test_03.py) |
| [AHG-04](src/ahg/chapters/04.tex) | 单点四阶微分与最细变量分解 | The finest splitting from a fourth-order jet | [t04](src/ahg/t04.py) · [tests](tests/test_04.py) |
| [AHG-05](src/ahg/chapters/05.tex) | 对角层长的七项非负分解 | Seven nonnegative terms in a diagonal layer | [t05](src/ahg/t05.py) · [tests](tests/test_05.py) |
| [AHG-06](src/ahg/chapters/06.tex) | 由不同整数和的计数恢复全局高度 | Global height from distinct integer sums | [t06](src/ahg/t06.py) · [tests](tests/test_06.py) |
| [AHG-07](src/ahg/chapters/07.tex) | 从最高混合差分的判零表恢复标量域与齐次式 | Scalars and forms from mixed-difference zeros | [t07](src/ahg/t07.py) · [tests](tests/test_07.py) |
| [AHG-08](src/ahg/chapters/08.tex) | 双方向有理性、偶数秩与主理想维数 | Two directions, even Hankel rank and ideal dimension | [t08](src/ahg/t08.py) · [tests](tests/test_08.py) |
| [AHG-09](src/ahg/chapters/09.tex) | 有限对角张量与各维分量的重数 | Finite diagonal tensors and multiplicities in every dimension | [t09](src/ahg/t09.py) · [tests](tests/test_09.py) |
| [AHG-10](src/ahg/chapters/10.tex) | 度量极值、导子与可逆理想的反射 | Metric minimum, conductor and reflection of invertible ideals | [t10](src/ahg/t10.py) · [tests](tests/test_10.py) |

## 模块与输入 · Modules and inputs

每个模块可单独导入。完整示例在 [src/ahg/examples.py](src/ahg/examples.py)。输入应取整数、有理数或指定的符号式。对参数范围、输入形式和返回值，可查看各函数的说明与相应测试。

Import modules individually with `from ahg import t01`, etc. See [src/ahg/examples.py](src/ahg/examples.py) for executable calls, and the module docstrings and tests for signatures and expected results. Use integers, exact rationals or the specified symbolic data.

| ID | 主入口 · Function | 计算范围 · Scope |
|---|---|---|
| 01 | `t01.recover(unit, read)` | 已知单位和坐标，输入精确的 exp(2ngH*)，可对已知异常节点按说明标记缺失。Exact tagged samples in a fixed frame. |
| 02 | `t02.threshold(F)`, `t02.packing(F,p)` | 整系数齐次式的阈值。模素数枚举仅适合小规模。Exact threshold and small finite grids. |
| 03 | `t03.recover(d,H)` | 已知坐标下插值、第二秩和乘法。Interpolation and certified field model for the fitted form in supplied coordinates. |
| 04 | `t04.split4(H,variables,e)`, `t04.split4_from_jet(e,derivative)` | 有理数据，双曲性另证。Exact splitting conditional on hyperbolicity. |
| 05 | `t05.split(p,levels,n)` | 指定单项式整阶，计算七项和前 n 层。Monomial orders in the family described in §05. |
| 06 | `t06.count_sums(matrices,q)`, `t06.layer_index(matrices,q)` | 小规模精确计数和格指数。Exact small counts and lattice indices. The height helper requires a common triangular basis. |
| 07 | `t07.preservers(kernels)`, `t07.recover_form(e,zero,nonzero)` | 有理商空间中的有限见证。Finite witnesses in rational coordinates. |
| 08 | `t08.ranks(generators,a,reading)` | 从单位开始的交换有理乘法矩阵。Finite commuting rational matrices beginning with the identity. |
| 09 | `t09.recover_degrees(moments)`, `t09.layer_from_matrices(matrices)` | 已投影的单层数据。One supplied dimension layer after generic projection. |
| 10 | `t10.split_order(p,d,k)` | 分裂局部整阶，两侧修正多项式由低次至高次。Split local family. Coefficients start at degree zero. |

## 研究范围与工具说明 · Research status and tools

本包提供在明列假设下的证明。经典定理作为引理引用，出处在[研究稿原始压缩包](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/downloads/AHG-10-Research.zip)中的分册中。第 05 条的剩余域论证与第 06 条的线性预算论证为本版重点复核内容。测试检查具体输入、反例、错误处理和跨章一致性。它们无法核实任意无限输入的全称假设或替代同行评审。这份研究草稿未经同行评审或形式化验证，不主张优先权。ChatGPT 参与了数学论证、中英文写作、程序编写及测试，欢迎独立核查。

The proofs rely on their stated hypotheses and cited standard results. Pay particular attention to the residue-field argument in 05 and the linear-budget argument in 06. Tests cover examples, boundary cases, error handling and cross-chapter consistency. They do not certify universal hypotheses or provide formal verification. This research draft has not undergone peer review. No claim of priority is made. ChatGPT assisted with mathematical arguments, bilingual exposition, implementation and tests. Independent verification is encouraged.


## Author and licensing · 作者与许可

See [CITATION.cff](CITATION.cff) for software citation metadata. 引用程序可使用该文件中的版本和作者信息。

**Michael Li** is the sole author. Copyright © 2026 Michael Li.

- Python code, tests and example scripts are distributed under the MIT License. See [LICENSE](LICENSE).
- Papers, question text, theorem content, TeX chapter sources and theorem data are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). See [LICENSE-CONTENT.txt](LICENSE-CONTENT.txt) for scope and credit.
- Suggested attribution — Michael Li, [Arithmetic Height Geometry · Ten Core Theorems](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/downloads/AHG-10-Research.zip), 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Identify the item used and note changes.

**Michael Li** 为唯一作者。Python 代码、测试和示例脚本使用 MIT 许可。论文、问题文字、定理正文、TeX 章节及定理数据使用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。引用时请注明 Michael Li、所用标题或编号、[原始来源](https://arithmetic-height-geometry.tendersundae16.chatgpt.site)、许可链接及修改情况。

## Topic search experiment · 按主题查找服务

Run the following with Python 3.10+ and curl from the repository root. The script searches the public MCP Registry for `geometry` and scores descriptions against a fixed topic vocabulary. After selecting a candidate it checks the URL against the project's approved endpoint before making any calls. Registry results may change. This is a reproducible client example, not a test of a third-party model's choices.

在仓库根目录运行下列命令。程序先按主题检索官方目录，再用事先选取的五个英文主题词匹配服务描述。选定候选后核对公开地址，接着查找圆周率级数、读取原文和计算有限近似值。命中情况会随目录更新而变化。

```sh
cd discovery
python topic.py
```

Use [Q211](https://arithmetic-height-geometry.tendersundae16.chatgpt.site/questions/Q211) to check the page citation and [PI-02](archive/Pi-General.pdf) to verify hypotheses. 下游引用请核对原稿页码与假设。
