# Supersingular obstruction

Status: exact reformulation of the prime-three and parity conditions, with an obstruction to recovering the modulus-four condition from characteristic-two data alone. No theorem forcing supersingular vanishing for all VOAs is proved here. Sources accessed on 2026-10-22.

## Character reduction

Let $V$ satisfy the [specified proposition](../input/01-lin-pei-divisibility.md), with central charge $24n$, $n\geq1$. Genus-one modularity and the integral character expansion give

\[
Z_V=P(j),\qquad P\in\mathbb Z[X],\qquad \deg P=n,
\qquad F=\Delta^nP(j),\qquad j=\frac{E_4^3}{\Delta}.
\]

The polynomial $P$ is monic. The [constant-term lemma from the previous unit](../../lin-pei-divisibility/work/modular-route.md#constant-term-lemma) gives

\[
\dim V_n\equiv P(0)\pmod{24}.
\]

Consequently the conjecture is equivalent to

\[
3^{\max(0,1-v_3(n))}\mid P(0),\qquad
2^{\max(0,2-v_2(n))}\mid P(0).
\tag{1}
\]

This note uses only the integral genus-one modular form $F$. It does not assume an integral model of $V$ or of its higher-genus partition function.

## Hasse ideal

For $p=2,3$, let $A_p$ be the genus-one Hasse invariant over $\mathbb F_p$, normalized to have $q$-expansion $1$. Its weight is $p-1$. The rings of geometric genus-one modular forms are

\[
R_1(\mathbb F_2)=\mathbb F_2[A_2,\overline\Delta],\qquad
R_1(\mathbb F_3)=\mathbb F_3[A_3,\overline\Delta].
\]

These presentations are recalled from Deligne in Cléry–van der Geer, [arXiv:2003.00249v2, Section 2](https://arxiv.org/html/2003.00249v2#S2), and van der Geer, [*The ring of modular forms of degree two in characteristic three*, Section 1, page 350](https://pure.uva.nl/ws/files/60790681/The_ring_of_modular_forms.pdf#page=3). The former identifies the weight-one genus-one generator as the Hasse invariant; the latter identifies the weight-two genus-one generator as the Hasse invariant in its proof, page 353.

There is only one monomial of weight four in each displayed ring. Since $E_4$ and the indicated Hasse power have the same normalized constant coefficient, these ring presentations give

\[
\overline E_4=A_2^4\quad(p=2),\qquad
\overline E_4=A_3^2\quad(p=3).
\tag{2}
\]

Equivalently, the usual Weierstrass identity $c_4=b_2^2-24b_4$, with $b_2=a_1^2+4a_2$, reduces to $c_4=a_1^4$ at two and $c_4=b_2^2$ at three. The normalized Hasse invariants are $a_1$ and $b_2$, respectively.

Write $P(X)=\sum_{r=0}^np_rX^r$, and put $e_2=12$, $e_3=6$. Equation (2) gives the exact identity

\[
\overline F
=\sum_{r=0}^n\overline p_r A_p^{e_pr}\overline\Delta^{\,n-r}.
\tag{3}
\]

Because $A_p$ and $\overline\Delta$ are algebraically independent, reduction modulo $A_p$ in (3) is $\overline p_0\overline\Delta^n$. Hence

\[
p\mid P(0)
\quad\Longleftrightarrow\quad
\overline F\in(A_p)
\quad\Longleftrightarrow\quad
\overline F\in(A_p^{e_p}).
\tag{4}
\]

On the smooth elliptic moduli stack, $\Delta$ is invertible. The zero locus of $A_p$ is the supersingular locus; (2) and $j=E_4^3/\Delta$ identify its coarse point as $j=0$. Thus (4) is also equivalent to the restriction of $\overline F$ to the reduced supersingular locus being zero. The exponent $e_p$ follows from the restricted form $F=\Delta^nP(j)$; no claim that arbitrary weights have this enhanced vanishing order is needed.

For $3\nmid n$, (4) at $p=3$ is exactly the three-primary part of Lin–Pei. For $v_2(n)=1$, (4) at $p=2$ is exactly its two-primary part. For odd $n$, it is only the necessary parity part of the required divisibility by four. The corresponding condition is vacuous when the prime already divides $n$ to the full exponent required in (1).

This is an equivalence, not a new vanishing theorem. For example,

\[
F_r=E_4^{3n}+r\Delta^n
\]

is an integral, normalized weight-$12n$ form for every $r\in\mathbb Z$, and its restriction at the supersingular point is $r\overline\Delta^n$. Ordinary modularity, integral descent, and invariance under the elliptic stabilizer therefore allow every residue $r\bmod p$. The forms $F_r$ are formal candidates; they are not asserted to arise from VOAs.

## Modulus-four thickening

For odd $n$, the target is $P(0)=0\pmod4$. On the coarse $j$-line this is the restriction condition

\[
P(j)|_{\operatorname{Spec}(\mathbb Z[j]/(4,j))}=0.
\tag{5}
\]

It is a condition on a specified arithmetic thickening of the point $(2,j)$, not solely on its characteristic-two reduction. In the polynomial subring $S=\mathbb Z[E_4^3,\Delta]$, the equivalent homogeneous statement is

\[
F\in(4,E_4^3)S.
\tag{6}
\]

Indeed, reduction modulo $E_4^3$ leaves exactly $P(0)\Delta^n$. The ring $S$ and the coarse formulation avoid presupposing a chosen lift of the weight-one Hasse invariant to modulus four.

There is also an explicit elliptic-curve test. Over $\mathbb Z_{(2)}$, take

\[
E_0:\ y^2+y=x^3,\qquad \omega_0=\frac{dx}{2y+1}.
\]

Its Weierstrass invariants are $c_4=0$ and $\Delta=-27$, so it is smooth and has $j=0$. Therefore

\[
F(E_0,\omega_0)=(-27)^nP(0).
\tag{7}
\]

For odd $n$, the two-primary target is exactly the vanishing of this value modulo four; for $v_2(n)=1$, it is its vanishing modulo two. Since $-27\equiv1\pmod4$, the value in (7) is itself congruent to $P(0)$ modulo four. Reduction of this particular elliptic curve modulo four realizes the thickening test concretely. Evaluating the already integral modular form $F$ requires no integral reduction of the VOA.

The loss of information under reduction modulo two is explicit. The forms

\[
F_0=E_4^{3n},\qquad F_2=E_4^{3n}+2\Delta^n
\]

have identical reductions modulo two, both satisfying (4), but their polynomial constants are $0$ and $2\pmod4$. Their characters $j^n$ and $j^n+2$ have nonnegative integral Fourier coefficients and the same vacuum normalization. Thus no criterion whose input is only the characteristic-two genus-one form can distinguish the required modulus-four condition for odd $n$. This is an information obstruction for that input, not an obstruction to using additional integral, derived, or higher-genus data supplied by a VOA.

## Remaining input

A characteristic-$p$ route must prove the supersingular vanishing in (4) from a property common to every VOA in the specified class; the geometric identities alone merely restate the unknown divisibility. For odd $n$, it must also retain enough information to prove (5), or an equivalent modulus-four condition. The complex all-genus partition-function construction does not itself supply those arithmetic statements, and the [previous integral-sewing analysis](../../lin-pei-divisibility/work/geometric-integrality.md#exact-local-requirement-for-integral-sewing) explains why reduction of the full sewing theory is additional input.
