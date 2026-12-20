# Why an odd peak-to-minimum ratio of at most four forces a contradiction for long cycles

**Working proof for review.** This version needs neither the three possible multipliers of the [extended argument](FourGaps.md) nor a uniform distribution estimate.

Let $2^{a_i}x_{i+1}=3x_i+1$ describe a cycle of positive odd integers, with $a_i\ge1$, least period $N$, minimum $m$ and maximum $X$. Put $\alpha=\log_2 3$. The only external hypothesis in this version is that there exists $c_0>0$ with

$$
|\alpha-p/n|\ge c_0 n^{-2.09}\qquad(p\in\mathbb Z,\ n\ge1). \tag{A}
$$

Under (A), **only finitely many cycles have $X\le4m$**. For the input implying (A), see the [source discussion](README.md#references). The proof gives no usable cutoff here.

## 1. A permutation of the sorted values

Suppose $X\le4m$ along a sequence with $N\to\infty$. Distinct odd entries give $m\ge 2(N-1)/3$. With $B=\sum a_i$, multiplication around the cycle yields

$$
0<G=B-N\alpha=\sum_i\log_2(1+1/(3x_i))\le N/(2m).
$$

Thus $G=O(1)$ and (A) at $B/N$ gives $m=O(N^{2.09})$.

Multiply each odd entry by $V=2$ if it is below $2m$, and by $V=1$ otherwise. Since $2m,4m$ are even, the resulting distinct integers sort as $2m=M_0<\cdots<M_{N-1}<4m$. The next rank $j'$ satisfies

$$
d_j M_{j'}=3M_j+V_j,\qquad d_j V_{j'}=2^{a_i}V_j.
$$

The quotient $d_j$ is a power of two strictly between 1 and 8. The numerators strictly increase. Those below $8m$ take divisor 2 and land above $3m$. The rest take divisor 4 and land below $3m$, since $3M_j+V_j\le12m-1$. The rank permutation is a rotation by the number $b$ of fours. Multiplying the equations gives $b=B-N$. The single cycle forces $\gcd(b,N)=1$. Write $\rho=b/N=\alpha-1+G/N$.

Starting at rank zero, after $i<N$ steps we are at $j=ib\bmod N$, with divisor product $2^{i+\lfloor i\rho\rfloor}$. Taking logs gives $M_j=2m\,2^{j/N+\eta_j}$ with $|\eta_j|\le G$, since both the partial correction sum and $iG/N$ lie in $[0,G]$. Extend by $M_{j+N}=2M_j$ and $V_{j+N}=2V_j$. For $0\le j<N$ the positive integer gaps $g_j=M_{j+1}-M_j$ therefore satisfy

$$
g_j=O(m/N+mG)=O(N^{1.09}).
$$

This includes the last gap, with $\eta_N=0$.

## 2. Two possible changes of sign

Let $D_j=g_{j+1}-g_j$, $H_j=D_j+D_{j+1}$ and $f_j=V_{j+1}-V_j$. Take differences on the extended sequence using $2M_{j+b}=3M_j+V_j$. Only then reduce the leading rank modulo $N$, so $j'=j+b\bmod N$. The three equations for a base rank are

$$
\begin{aligned}
 d_jg_{j'}&=3g_j+f_j,\\
 d_jD_{j'}&=3D_j+F_j,\qquad F_j=V_j-2V_{j+1}+V_{j+2},\\
 d_jH_{j'}&=3H_j+V_j-V_{j+1}-V_{j+2}+V_{j+3}.
\end{aligned}
$$

For $j\le N-3$, $|F_j|\le2$, so a nonzero $D_j$ keeps its strict sign. For $j\le N-4$ the last equation likewise gives $H_{j'}=0\Rightarrow H_j=0$.

At $A=N-2$ and $C=N-1$ both divisors equal 4 for large $N$. Since $V_0=2$, we have $1\le F_A\le4$ and $-5\le F_C\le-2$. A negative value can leave the negative integers only at $A$, by $-1\to0$. A positive one can leave the positive integers only at $C$, by $1\to0$. In each case this follows by requiring $3D_j+F_j$ to be a multiple of 4.

## 3. A negative gap increment would give an impossible return

Let $t\in[1,N-1]$ satisfy $tb\equiv1\pmod N$, $J(k)=A+kb\bmod N$ and $Y_k=D_{J(k)}$. In particular $J(t)=C$.

Zeros can occur only just after either exceptional rank in time. Indeed an ordinary step ending in zero starts in zero, forcing $F_j=0$, hence three identical multipliers and $f_j=0$. A run of $a$ such steps forces $3^a$ to divide its final positive gap because every divisor is a power of two. Thus $a=O(\log N)$. Whenever $Y_k=0$ for $1\le k\le N$, we have $k=O(\log N)$ if $k\le t$, or $k-t=O(\log N)$ otherwise.

Suppose some $D_j<0$. Since $\sum_{j=0}^{N-1}D_j=g_0>0$, both sign exits must occur. Then $Y_0=Y_N=-1$, $Y_t=1$ and $Y_1=Y_{t+1}=0$. Put $s=\min(t,N-t)$. We claim

$$
Y_{N-r}+Y_{t-r}=0\qquad(0\le r<s).
$$

The base case holds. For $0<r<s$, the rank $J(-r)$ cannot be $N-2,N-1,N-3$, as that would give $r$ congruent to $0,N-t,t$, respectively. Thus $J(-r)\le N-4$ and its rank neighbor is $J(t-r)$. At the next time the two ranks are also ordinary neighbors without wrap, including the pair $A,C$ when $r=1$. The preceding induction identity therefore says $H_{J(-r+1)}=0$. Pulling it back proves the claim.

Taking $r=s-1$ gives $Y_{N-t+1}=0$ if $t\le N-t$, or $Y_{2t-N+1}=0$ otherwise. The zero bound implies $q=|2t-N|=O(\log N)$. We have $q>0$ since $N>2$ and $\gcd(t,N)=1$. But $qb\equiv\pm2\pmod N$, so (A) gives the contradiction

$$
c_0 q^{-1.09}\le\|q\alpha\|_{\mathbb R/\mathbb Z}
\le (2+qG)/N=O((1+\log N)/N).
$$

Consequently $g_j$ is nondecreasing in rank. The zero bound limits the **total** number of zero increments to $O(\log N)$, so there are at least $N-O(\log N)$ distinct gaps.

## 4. Too few gap values

Take $h=\lceil 1.10\log_3 N\rceil$. Then every gap is below $3^h$ for large $N$. Equal time records of $(d_j,f_j)$ for $h$ steps give final gaps congruent modulo $3^h$, hence equal. Every rank is a final rank since the rotation is a permutation.

Discard at most $2h$ starting ranks whose windows visit $N-1$ or $N-b-1$. This keeps each rank and its right neighbor on the same divisor branch. There are at most $h+1$ divisor records, obtained by cutting the starting phase at $-i\rho\bmod 1$ for $0\le i\le h$.

Since $\rho>1/2$, each 2 is followed by a 4. Pair them, leaving a possible terminal 2 unpaired. The number of fours is $\rho h+O(1)$ by counting wraps. As $\rho\to\alpha-1$, the numbers of pairs and singles are respectively at most $0.4151h$ and $0.1701h$ for sufficiently large $N$.

At a 2 step, $2V_{j'}=2^{a_i}V_j$ implies $V_{j'}\ge V_j$. For both neighbors the multiplier pair belongs to $\{(1,1),(1,2),(2,2)\}$. Coordinatewise differences have just seven possibilities. Singles give three. By the [rational bounds](verify_four.py), the count of distinct gaps is at most

$$
2h+(h+1)3^{0.1701h}7^{0.4151h}
=O(hN^{0.997})=o(N).
$$

This contradicts Section 3. Finally, for fixed $N$, the product identity gives $2^B=\prod_i(3+1/x_i)\le 4^N$. Finitely many positive exponent words remain. Each determines at most one cycle because its closure has nonzero coefficient $2^B-3^N$. This proves the finiteness implication of (A).
