# 稀疏等比网格上的重复二状态实验与 Blackwell 支配

[English](README.md) · **简体中文**

本仓库保存这项二状态比较问题的中英文研究稿和精确复核程序。

## 主定理

设两个有限二状态实验的似然比都落在同一个等比网格

$$
r^{j-\ell},\qquad j=0,\ldots,d,\qquad r>1,
$$

并且两种实验在两个端点网格点都有正概率。令 $P(x)$、$`Q(x)`$ 为状态 0 下的概率生成多项式，于是

$$
P(1)=Q(1)=1,\qquad P(r)=Q(r)=r^\ell.
$$

定义

$$
F(x)=\frac{P(x)-Q(x)}{(x-1)(x-r)}.
$$

稿件给出了只使用单次概率表的有限判据。除 $P=Q$ 外，存在某个样本量使 $P^{\otimes n}$ Blackwell 支配 $Q^{\otimes n}$，等价于从某个样本量开始所有重复都支配，也等价于以下条件同时成立：

- 对所有 $x>0$，都有 $F(x)>0$
- $F$ 的每个负系数 $f_j$ 下方都有正系数 $f_i$，并且 $j-i$ 属于由两实验支撑并集生成的加法半群
- 每个负系数 $f_j$ 上方都有正系数 $f_h$，并且 $h-j$ 属于反射后的加法半群

固定样本量 $n$ 时，支配等价于

$$
H_n(x)=\frac{P(x)^n-Q(x)^n}{(x-1)(x-r)}
$$

逐系数非负。证明结合了二状态 Blackwell 支配的凸序刻画、端点系数的精确比较和内部阈值的统一指数估计，覆盖端点相同、内部缺位不同的情形。

## 精确例子

第一个例子取 $r=2$，两端概率相同，$`F`$ 在正半轴严格为正，但所有样本量都失败。第二个例子在 $n=2$ 成功，在 $n=3$ 失败，并且所有 $n\ge4$ 都成功。verify_examples.py 只使用 Python 标准库检查文中多项式恒等式和系数符号。

    python -B verify_examples.py

## 文件

- [英文稿](sparse-blackwell-en.tex) 和 [英文 PDF](sparse-blackwell-en.pdf)
- [中文稿](sparse-blackwell-zh.tex) 和 [中文 PDF](sparse-blackwell-zh.pdf)
- [精确例子复核](verify_examples.py)

稿件区分了主定理、精确例子，以及与 Mu、Pomatto、Strack、Tamuz，Farooq、Fritz、Haapasalo、Tomamichel 和 Handelman 既有结果的关系。更广泛的优先权尚未确认。

定理适用于有限精确概率表。更多课题与成果见[数学研究目录](https://github.com/puzi12138/math-research/blob/main/README.zh-CN.md)。
