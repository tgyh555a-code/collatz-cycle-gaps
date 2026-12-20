# Collatz 周期中最大与最小奇项之比

**供审阅的研究草稿 · AI 辅助推导与编程 · 未经独立同行评议**

For a positive odd Collatz cycle of least period $N$, let $m$ and $X$ be its minimum and maximum odd entries. The [short proof](CORE.md) argues that a stated Diophantine approximation bound for $\log_2 3$ implies there are at most finitely many such cycles with $X\le4m$. The argument does not give an explicit cutoff or resolve the Collatz conjecture.

## 结论的范围

按 $2^{a_i}x_{i+1}=3x_i+1$ 记录相邻奇项，$a_i\ge1$。只数最短周期里的奇项，不能把同一圈重复许多次来增加 $N$。草稿的核心命题是

$$
\exists\,N_0\quad \forall\ \text{非平凡正整数奇周期},\quad N\ge N_0\ \Longrightarrow\ X>4m.
$$

每个固定 $N$ 只有有限种可能的周期，所以若推导成立，满足 $X\le4m$ 的周期至多有限多个。文中没有给出可供核查剩余区间的 $N_0$。峰谷比更大的周期与无界轨道仍未排除。

## 建议先审查短证明

1. [英文短证明](CORE.md)只讨论 $X\le4m$。将奇项乘以 1 或 2，排入 $[2m,4m)$，沿时间走一步对应于排序名次的固定旋转。该版只需 $|\log_2 3-p/n|\ge c_0 n^{-2.09}$，其中 $c_0>0$ 与 $p,n$ 无关。
2. 两个跨越排序末端的位置是关键。若相邻间距曾减小，配对倒推会迫使旋转步长的模逆元 $t$ 满足 $|2t-N|=O(\log N)$，这与上面的逼近条件冲突。请特别检查短证明第 2、3 节的跨圈倍数和归纳端点。
3. 间距因此不下降，且相等处总共只有 $O(\log N)$ 个。于是不同间距至少有 $N-O(\log N)$ 种。但按三进制整除计数，至多有 $O(N^{0.997}\log N)$ 种。两者对充分大的 $N$ 冲突。

## 两项扩展

[中文长证明](FourGaps.md)采用 $[4m,8m)$ 和记号 $V\in\{1,2,4\}$，外部逼近指数取 $2.001$。若 $N$ 充分大且 $X/m\le4.3$，则排序中必有一个倍数 1 的位置与一个倍数 4 的位置相距至多两名。**没有证明 $X/m>4.3$。** 这说明越过 4 时哪些位置可能破坏短证明中的符号保持。

[极值差附录](FourExcess.md)进一步讨论 $X>4m+10^6$ 及小差值的稀疏性，同样要求周期充分长。固定差值除以 $m$ 后可以趋于零。

## 复算和验证范围

在仓库根目录运行 Python 3，使用标准库，保留断言。测试环境为 Python 3.14.5。

~~~sh
python -B verify_four.py
~~~

[程序](verify_four.py)和[对数区间计算](log_bounds.py)检查计数指数、局部排列和加法差不超过一百万的状态传播。旋转下标抽查到 $N=220$，逆向剩余类计数复核到 $3^9$。状态从第 1 层的 187499 个减少至第 111 层的 2 个，第 112 层为空。没有扫描正整数轨道起点。

[Lean 文件](FourChecks.lean)验证中文长证明和附录所用的 12 个局部引理，包括在给定配对和零段假设下推出短返回。它没有形式化这些假设的全部来源，也没有形式化主定理。可在已构建的 mathlib v4.19.0 工作区运行以下命令，替换文件路径。

~~~sh
lake env lean /path/to/collatz-cycle-gaps/FourChecks.lean
~~~

在 Windows 上也可从本目录运行[联合脚本](Verify-Four.ps1)，须安装 Python、Elan、Lean 4.19.0 并提供已构建的 mathlib 目录。请传入绝对路径。

~~~powershell
.\Verify-Four.ps1 -Mathlib 'D:\path\to\mathlib'
~~~

[本地复算记录](Four-check.txt)仅对应上述程序和局部引理。完整的数学推导仍须人工审阅。

## References

- **External input.** The [curve-period project documentation](https://github.com/openai/math/blob/main/lean/docs/382.md) and [Andrew Sutherland's verification report](https://klein.mit.edu/~drew/leopoldt/) concern the external irrationality theorem. [TianChi Huang, section 4](https://arxiv.org/pdf/2612.29229#page=5) gives its application to ratios of prime logarithms. In the same field, $\log 3/\log 2$ is irrational by unique factorization. Irrationality exponent two implies each weaker estimate used here after absorbing finitely many small denominators. We have not rebuilt that external proof. None of these sources certifies the Collatz argument in this repository.
- **Related manuscripts.** [Odd heights of positive Collatz cycles](https://rstation.ai/problems/collatz/papers/210/v1) studies the fraction of odd states above twice the minimum. [The order of odd Collatz states within a factor of two](https://rstation.ai/problems/collatz/papers/222) treats ordered odd segments in one dyadic interval. [Collatz cycles of small discrepancy span](https://rstation.ai/problems/collatz/papers/259/v1) studies the range of deviations of cumulative halving counts. No priority claim is made here.
