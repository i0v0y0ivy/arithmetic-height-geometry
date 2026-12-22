# Trace equality, tensor powers and modular comparison · 迹等值、张量幂与模比较

Michael Li · Arithmetic Height Geometry · 2026-12-22

[Q241–Q246](../questions.md#q241) · [Machine-readable questions · 双语数据](../questions.jsonl) · [All manuscripts · 原稿目录](README.md)

| Manuscript · 研究稿 | Proof · 证明 | Source · 源码 | Reproduce · 复算 |
|---|---|---|---|
| AHG-R11 · 从三阶等值到整序、恢复成本与高度 | [PDF](AHG-Recognition.pdf) | [TeX](AHG-Recognition.tex) | [Python](AHG-Recognition.py) |
| AHG-R12 · 一个等值关系能恢复多少算术结构 | [PDF](AHG-Lift.pdf) | [TeX](AHG-Lift.tex) | [Python](AHG-Lift.py) |

## Recognition · 识别整序

**AHG-R11, pp. 2–8.** The input compares the outputs for two labels in the same two background slots. Under the recognition conditions on pp. 2–3, the partitions recover addition on the labels and an order in a product of number fields up to isomorphism. Its unit can have several possible labels. In the weighted example on p. 8 the final trace calibration rules out all four candidates.

固定两个背景，只记录两次三阶读数是否相等。先用保持各分划的置换认出平移，再用有限宽度与一个无限循环商得到整数格。可移动算子的复合给出乘法，最后用交换子生成的加法子群校准普通迹。完整表上的存在性判据涉及全称条件。有限演示只验证所给样例。

## Tensor powers · 张量幂

**AHG-R11, pp. 11–17.** Start with ordinary trace and allow every integral functional to act against arbitrary multiplicative backgrounds. The minimum number of extra functionals separating all prime-power residues is $c_n=c_1^n$. Field factors have perfect trace pairing. On a nonfield local factor, trace misses its socle. The largest such residue-field dimension gives $c_1$, with empty maximum zero.

四维例取 $θ^4=2$，$A=ℤ[4θ]$，$B=ℤ+16ℤ[θ]$。按原稿指定基比较，普通迹矩阵完全相同。三阶下标 $(1,1,2)$ 的迹值分别为 2048 和 32768。因此模 2048 时两者均为零，模 4096 时仅后者为零。

| Tensor copies · 张量份数 | A | B |
|---|---:|---:|
| 1 | 1 | 3 |
| 2 | 1 | 9 |
| 3 | 1 | 27 |

The table counts functionals. The script computes common kernels on the tensor basis independently for these entries. 这里的成本按新增泛函数量计算。脚本在实际张量基上独立计算共同核维数。

## Recovering signs · 恢复符号

**AHG-R12, pp. 7–13 and 17.** Given signed integer repetition and complete divisibility tests of a fixed arity at least two, rational lines can be flipped independently. In rank at least two, comparison modulo a fixed $M≥2$ in identical backgrounds recovers unique marked addition exactly when $M$ does not divide $2D$, where $D$ is the exponent of the ordinary-trace dual quotient.

在 $ℤ[√2]$ 中，迹矩阵为 $diag(2,4)$，故 $D=4$。比较 4 和 −4 时，模 3 可以分开，模 8 无法分开。原稿证明了对所有方向成立的必要性与充分性。

## Reproducible example · 可调用示例

From the repository root with Python 3.10 or later, run both scripts using the standard library. 从仓库根目录运行下列命令。

```sh
python3 archive/AHG-Recognition.py
python3 archive/AHG-Lift.py
```

```python
import json
import runpy
from pathlib import Path

rows = [json.loads(s) for s in Path("questions.jsonl").read_text(encoding="utf-8").splitlines()]
question = next(r for r in rows if r["id"] == "Q243")
print(question["answer"]["en"], question["source"]["original"])
bottom = runpy.run_path("archive/AHG-Recognition.py")["direct_bottom"]
for model in ("A", "B"):
    print(model, [bottom(4, 2, 1, model, n) for n in (1, 2, 3)])
# A [1, 1, 1]
# B [3, 9, 27]
```

The six supplementary records link directly to GitHub. The source API and remote read fields are null. Cite Michael Li, the manuscript ID, page range and commit used. 本次新增问答可通过 JSONL 离线读取，引用时请注明作者、原稿编号、页码和提交版本。

AI-assisted research drafts, pending independent peer review. 研究稿经 AI 辅助，尚未经同行评审。 [CC BY 4.0 · Text](../LICENSE-CONTENT.txt) · [MIT · Code](../LICENSE-MIT.txt)
