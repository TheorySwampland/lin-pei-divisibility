# Counterexample to the stronger permutation congruence

Status: exact counterexample; the generating function, product congruence, exact arithmetic, and scope distinction have passed independent review. This note resolves the stronger comparison conjecture posed at the end of [the general permutation note](permutation-general.md). It does not disprove preservation of Lin–Pei divisibility for a seed that already satisfies that divisibility, and it supplies no actual counterexample VOA.

## Statement

The proposed universal congruence

\[
N\bigl(\operatorname{CT}F_H(P(j))-O_H(P(0))\bigr)\equiv0\pmod{12}
\]

is false. A counterexample is

\[
H=S_9,\qquad P(j)=j+1.
\]

Here

\[
\operatorname{CT}F_{S_9}(j+1)
=6220112958898154797499624,
\qquad O_{S_9}(1)=30,
\]

and therefore

\[
9\bigl(\operatorname{CT}F_{S_9}(j+1)-30\bigr)\equiv6\pmod{12}.
\]

The proof below needs only a congruence modulo 4, not the large integer computation.

## Generating function

Write \(\phi(p)=\prod_{r\geq1}(1-p^r)\), \(J=j-744\), and \(S_N(f)=F_{S_N}(f)\). The DMVV formula and the Monster denominator identity give

\[
\sum_{N\geq0}S_N(J)(q)p^N
=\frac1{p\bigl(j(p)-j(q)\bigr)}.
\]

The denominator identity is explicitly stated in the supplied primary source, [Lin, arXiv:2207.14076v3](https://arxiv.org/abs/2207.14076v3), source equation `Denom0` in [monster.tex](../input/arxiv/2207.14076v3/source/monster.tex). Adding a constant \(744+a\) to \(J\) changes only the zero-energy factors in the DMVV product. Consequently, for every integer \(a\),

\[
\sum_{N\geq0}S_N(j+a)(q)p^N
=\frac{\phi(p)^{-744-a}}{p\bigl(j(p)-j(q)\bigr)}.
\]

Every coefficient is an integral polynomial in \(j(q)\). Let \(\epsilon:\mathbb Z[j]\to\mathbb Z\) denote evaluation at \(j=0\). Since \(p j(p)=E_4(p)^3/\phi(p)^{24}\), coefficientwise evaluation yields

\[
\sum_{N\geq0}\epsilon\bigl(S_N(j+a)\bigr)p^N
=\frac{\phi(p)^{-720-a}}{E_4(p)^3}.
\]

The constant seed has

\[
\sum_{N\geq0}O_{S_N}(a)p^N=\phi(p)^{-a}.
\]

In particular, \(O_{S_N}(1)\) is the ordinary partition number. The established arithmetic identity \(\operatorname{CT}R(j)\equiv R(0)\pmod{24}\) for \(R\in\mathbb Z[j]\) makes coefficientwise evaluation sufficient for deciding the proposed congruence.

## Congruence proof

Set

\[
R(p)=\frac{\phi(p)^{-720}}{E_4(p)^3}.
\]

As \(E_4\equiv1\pmod4\), its denominator is 1 modulo 4. For each factor, repeated squaring gives

\[
(1-X)^{16}\equiv(1-X^8)^2\pmod4.
\]

Indeed, \((1-X)^4\equiv(1-X^2)^2\pmod4\), and repeated squaring reduces the variable in the stated manner. Raising to the power \(-45\) is valid in \(\mathbb Z[[X]]\), since both sides have constant coefficient 1. Multiplying over the factors therefore gives

\[
\phi(p)^{-720}\equiv\phi(p^8)^{-90}
\equiv1+2p^8\pmod{4,p^{16}}.
\]

Thus, for \(a=1\),

\[
\begin{aligned}
\epsilon(S_9(j+1))-O_{S_9}(1)
&=[p^9]\,(R(p)-1)\phi(p)^{-1}\\
&\equiv2[p]\phi(p)^{-1}\\
&=2\pmod4.
\end{aligned}
\]

Multiplication by 9 leaves residue 2 modulo 4. The same product is automatically divisible by 3 because of the factor 9, so it is 6 modulo 12. Replacing \(\epsilon\) by constant coefficient changes nothing modulo 12. This proves the counterexample.

The calculation also shows that every odd integer \(a\) gives a counterexample with \(H=S_9\) and \(P(j)=j+a\), because \([p]\phi(p)^{-a}=a\). No claim of minimality among all permutation groups and all seed polynomials is needed.

## Exact verification

There is a second useful generating function for the actual constant coefficients:

\[
\sum_{N\geq0}\operatorname{CT}S_N(j+a)\,p^N
=\frac{\phi(p)^{-720-a}}{E_4(p)^2E_6(p)}.
\]

For completeness, constant-term extraction from the kernel gives

\[
\operatorname{CT}_q\frac1{p(j(p)-j(q))}
=-\frac1{p^2j'(p)}
=\frac{\phi(p)^{24}}{E_4(p)^2E_6(p)}.
\]

Here is a purely formal proof that fixes the expansion order and sign. Write \(j(t)=t^{-1}+a_0+\sum_{n\geq1}a_nt^n\) and factor

\[
p\bigl(j(p)-j(q)\bigr)=(1-p/q)A(p,q),
\]

where

\[
A(p,q)=1-pq\sum_{n\geq1}a_n
\sum_{r=0}^{n-1}p^{n-1-r}q^r
\in1+pq\mathbb Z[[p,q]].
\]

Its inverse has only nonnegative powers of \(p,q\). Expanding \((1-p/q)^{-1}\) first in \(p\), constant-term extraction therefore substitutes \(q=p\) in \(A^{-1}\), giving \(A(p,p)^{-1}=-1/(p^2j'(p))\). The second equality uses \(p j'(p)=-E_4(p)^2E_6(p)/\Delta(p)\). Lin's source also states the constant-term derivative formula in the discussion following equation `SchEG`.

The exact script

```sh
uv run research/lin-pei-divisibility/work/permutation_congruence_check.py
```

compares this quotient with the independent Laurent-series Hecke/DMVV recurrence from [construction_check.py](construction_check.py). The coefficients agree through \(N=12\). It also verifies the evaluation-at-zero quotient and the explicit modulo-4 and modulo-3 reductions. At \(N=9\), evaluation at zero is \(-8362981615428848833000\); its difference from the actual constant coefficient is divisible by 24, as required.

The residues of the proposed comparison for \(a=1\), in degrees \(N=0,\ldots,12\), are

\[
0,0,0,0,0,0,0,0,0,6,8,2,0.
\]

The earlier finite evidence checked symmetric groups only through degree 5. Those calculations remain correct, but their extrapolation to the stronger universal statement fails.

## Research consequence

The seed \(j+1\) itself violates Lin–Pei divisibility at label \(m=1\). The degree-nine output itself satisfies the original target, since its constant coefficient is divisible by 4. Therefore this example does not contradict closure for satisfying seeds. That closure is now proved for every finite permutation group by the separate [integral Jacobi argument](permutation-closure.md), which uses the seed divisor essentially and does not rely on the rejected comparison.

The failure identifies a precise problem with comparing a general seed to its value at \(j=0\). Even when the difference for \(j\) satisfies a weighted coefficient divisibility condition, adding one to the seed multiplies the generating function by \(\phi(p)^{-1}\). Its degree-one term moves a nonzero residue at degree 8 to degree 9, where the prefactor \(N\) no longer removes it. Thus one cannot obtain arbitrary-group closure by first proving the rejected comparison congruence and then applying the constant-color lemma.
