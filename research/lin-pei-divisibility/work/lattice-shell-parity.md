# Finite shell parity for the lattice constant

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note converts the polynomial constant appearing in the residual order-four criteria into a finite test on actual lattice shells. No orbit size or shell divisibility beyond opposite-vector pairing is assumed.

## Result

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\) odd. Use

\[
\theta_L(q)=\sum_{m\ge0}N_mq^m,\qquad
N_m=\#\{v\in L:B(v,v)=2m\},\qquad
Z_L=P_L(j).
\]

Put \(M_m=N_m/2\) for positive \(m\), and put \(M_m=0\) for \(m\le0\). These are integers by pairing opposite vectors. Define

\[
\phi(q)=\prod_{a\ge1}(1-q^a),\qquad
p_k=[q^k]\phi(q)^{-3n},\qquad p_k=0\ (k<0),
\]

and the finite weights

\[
\begin{aligned}
A_k&=p_k+(2n+2)\sum_{a\ge1}p_{k-a^2}
       -2n\sum_{a\ge1}p_{k-2a^2},\\
B_k&=\sum_{a\ge0}p_{k-a(a+1)},\\
C_k&=\sum_{a\ge0}p_{k-2a(a+1)}.
\end{aligned}
\tag{1}
\]

Then

\[
\boxed{
\frac{P_L(0)}2\equiv
\sum_{k\ge0}A_kM_{n-8k}
+4\sum_{k\ge0}B_kM_{n-8k-2}
+(4-2n)\sum_{k\ge0}C_kM_{n-8k-4}
\pmod8.
}
\tag{2}
\]

Every displayed sum is finite. In particular shells with even indices and with indices congruent to \(n-6\pmod8\) make no contribution. The weights require only \(p_k\) through \(k=\lfloor(n-1)/8\rfloor\).

For actual even unimodular lattices, the established lattice constant theorem gives \(24\mid P_L(0)\). Thus the right side of (2) can have only the residues zero and four modulo eight, and

\[
\boxed{48\mid P_L(0)\quad\Longleftrightarrow\quad
\text{the right side of (2) is zero modulo eight}.}
\tag{3}
\]

This supplies a finite actual-shell test for every residual family whose orbifold criterion is \(48\mid P_L(0)\). It does not prove that a compatible order-four action forces the test to vanish.

## Lagrange coefficient

Let \(D=q\,d/dq\), \(\Delta=q\phi^{24}\), and set

\[
t=j^{-1}=q\frac{\phi^{24}}{E_4^3},\qquad
u(q)=E_4^3\phi^{-24},\qquad q=t\,u(q),
\qquad A(q)=\theta_L E_4^{-3n}.
\]

The character identity becomes

\[
P_L(t^{-1})=t^{-n}A(q(t)),
\qquad P_L(0)=[t^n]A(q(t)).
\]

Formal Lagrange inversion gives

\[
\begin{aligned}
nP_L(0)
&=[q^n](DA)u^n\\
&=[q^n]\left(D\theta_L
-3n\theta_L\frac{DE_4}{E_4}\right)\phi^{-24n}.
\end{aligned}
\tag{4}
\]

All series here have integral coefficients. Since \(DE_4\in240q\mathbb Z[[q]]\), the exact integer identity also gives

\[
P_L(0)=\frac1n[q^n](D\theta_L)\phi^{-24n}
-3[q^n]\theta_L\frac{DE_4}{E_4}\phi^{-24n},
\]

\[
\boxed{P_L(0)\equiv
\frac1n[q^n](D\theta_L)\phi^{-24n}\pmod{720}.}
\tag{5}
\]

The quotient in (5) is an ordinary integer: this follows directly from the preceding exact identity. Thus (5) does not ask to invert \(n\) modulo 720.

For the modulo-sixteen reduction, odd \(n\) is invertible. Put

\[
c_j=[q^j]\phi(q)^{-24n}.
\]

Equation (4) gives

\[
P_L(0)\equiv n^{-1}\sum_{m=1}^n mN_mc_{n-m}\pmod{16}.
\tag{6}
\]

The next section shows that odd-indexed \(c_j\) are zero modulo eight. Since every \(N_m\) is even, the even \(m\) terms of (6) vanish modulo sixteen. Division by two is then valid and gives the preliminary finite test

\[
\frac{P_L(0)}2\equiv n^{-1}
\sum_{\substack{1\le m\le n\\m\text{ odd}}}
mM_mc_{n-m}\pmod8.
\tag{7}
\]

## Explicit Euler weight

Define

\[
\vartheta(q)=\frac{\phi(q)^2}{\phi(q^2)}
=\sum_{a\in\mathbb Z}(-1)^a q^{a^2}
=1+2T(q),\qquad
T(q)=\sum_{a\ge1}(-1)^a q^{a^2}.
\]

Three successive applications of this identity give

\[
\phi(q)^{-24n}=
\phi(q^8)^{-3n}
\vartheta(q)^{-12n}\vartheta(q^2)^{-6n}
\vartheta(q^4)^{-3n}.
\tag{8}
\]

For an integral series \(T\), \((1+2T)^4\equiv1\pmod8\), and this also controls negative powers. Since \(n\) is odd, the first theta factor in (8) is one modulo eight, the second has exponent congruent to two modulo four, and the third has exponent congruent to \(n\) modulo four. Expanding the last two factors gives

\[
\phi(q)^{-24n}\equiv\phi(q^8)^{-3n}
\left(1+4\bigl(T(q^2)+T(q^2)^2\bigr)
+2nT(q^4)+2(n-1)T(q^4)^2\right)\pmod8.
\tag{9}
\]

Put \(S(q)=\sum_{a\ge1}q^{a^2}\) and \(S_{\rm odd}(q)=\sum_{a\ge1,\ a\text{ odd}}q^{a^2}\). Splitting even and odd square indices rewrites the factor in parentheses as

\[
1+4S_{\rm odd}(q^2)
+(4-2n)S_{\rm odd}(q^4)
+(2n+2)S(q^8)-2nS(q^{16})
\pmod8.
\tag{10}
\]

All its exponents are even. Using \((2a+1)^2=1+4a(a+1)\), equations (9)–(10) give precisely

\[
\boxed{
\begin{aligned}
c_{8k}&\equiv A_k,\\
c_{8k+2}&\equiv4B_k,\\
c_{8k+4}&\equiv(4-2n)C_k,\\
c_{8k+6}&\equiv0,
\end{aligned}
\qquad c_{2k+1}\equiv0\pmod8.
}
\tag{11}
\]

For \(m=n-8k\), the factor \(n^{-1}m\) in (7) is one modulo eight. For \(m=n-8k-2\), its product with four is four modulo eight. For \(m=n-8k-4\), its product with \(4-2n\) remains \(4-2n\) modulo eight. Substitution of (11) into (7) proves (2).

## Small parameter

For \(n\le7\), only \(k=0\) occurs in (2), and \(A_0=B_0=C_0=1\). The resulting filters are

| \(n\) | Rank | \(P_L(0)\pmod{16}\) |
| ---: | ---: | --- |
| 1 | 24 | \(N_1\) |
| 3 | 72 | \(N_3+4N_1\) |
| 5 | 120 | \(N_5+4N_3+2N_1\) |
| 7 | 168 | \(N_7+4N_5+6N_3\) |

The coefficient of each \(N_m\) may be reduced modulo eight because \(N_m\) is even. For example the rank-120 expression is equally \(N_5+12N_3+10N_1\pmod{16}\).

There is also a direct consistency check at modulus 48 from the stronger exact formula (5). For a rootless lattice, \(N_1=0\). At rank 72, it gives

\[
P_L(0)\equiv N_3\pmod{48}.
\]

At rank 120, using the first three coefficients of \(\phi^{-120}\), it gives

\[
P_L(0)\equiv N_5+12N_3+16N_2\pmod{48}.
\]

These agree with the corresponding modulo-sixteen filters: \(16N_2\) vanishes modulo sixteen, and \(12N_3\equiv4N_3\pmod{16}\).

For the [actual rank-120 seed](seed-theta-obstruction.md#exact-theta-calculation) \(A_{120}[11]\), its verified shell counts satisfy \(N_1\equiv N_3\equiv N_5\equiv8\pmod{16}\). The finite filter gives \(P_L(0)\equiv8+4\cdot8+2\cdot8\equiv8\pmod{16}\), reproducing its failed forty-eight-divisibility. This remains a seed-arithmetic statement; the separate action analysis excludes the proposed counterexample on that seed.

## Conditional eight-divisible shell

Suppose additionally that \(8\mid N_m\) for every odd \(m\) with \(1\le m\le n\). This is an extra hypothesis, not a consequence assumed from the presence of an order-four action. Reduction of (8) modulo two gives

\[
c_j\equiv
\begin{cases}
p_{j/8}\pmod2,&8\mid j,\\
0\pmod2,&8\nmid j.
\end{cases}
\]

Dividing (6) by eight, after the already justified removal of even \(m\), yields

\[
\boxed{
\frac{P_L(0)}8\equiv
\sum_{\substack{1\le m\le n\\m\equiv n\ (8)}}
\frac{N_m}{8}\,p_{(n-m)/8}\pmod2.
}
\tag{12}
\]

The criterion is then the vanishing of this parity. In particular, under this extra hypothesis and for \(n=1,3,5,7\), it reduces to \(N_n/8\) being even. Contributions from shorter odd shells vanish in those four cases.

## Review and check

The focused `shell_review` agent independently derived the Lagrange identity, the Euler-weight formula, the small-parameter filters, and the conditional parity statement. Its whole-note audit also passed the exact integer quotient modulo 720, the simplified weights in (2), and the rootless consistency formulas. It checked all Euler coefficients through degree 255 for each odd \(n\le31\) by direct product multiplication. A separate exact recurrence check compared 3060 coefficients for odd \(n\le101\). The proof does not depend on either finite check.

The companion [exact check](lattice_shell_parity_check.py) reproduces the weight comparison and verifies the exact Lagrange identity on an integral modular-form basis. Run it with `uv run research/lin-pei-divisibility/work/lattice_shell_parity_check.py`. No universal shell-eight assumption or new VOA realization statement is used.
