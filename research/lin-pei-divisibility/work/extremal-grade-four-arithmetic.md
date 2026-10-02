# The next-grade obstruction for the intrinsic rank-two state

Status: conditional on an actual extremal charge-48 VOA in the fixed class. The intrinsic mixed state that has an integral rank-two action on grade three at primary norm \(8/3\) has a nonintegral quadratic trace on grade four. More generally, integral characteristic polynomials on both grades require the primary norm to lie in \(24\mathbb Z\). This is necessary only and applies to the specified state family, not to every mixed realization. Independent whole-note review passed.

Use the notation of [the commutator-spectrum theorem](extremal-commutator-spectrum.md). In particular,

\[
P=P_3,\quad D=42987519,\quad
Q_a=o(a),\quad N=B(a,a),\quad
K=-\frac{104725}{4}.
\]

Define the bracket-odd mixed state and its zero mode by

\[
k'(a)=\frac1{18}L[-2]a-\frac1{24}a,
\qquad X_a=o(k'(a)).
\tag{1}
\]

The bracket coordinate formula already proved there gives the global identity

\[
X_a=\frac1{18}\bigl(o(L(-2)a)-6Q_a\bigr).
\tag{2}
\]

It is skew on every grade. It vanishes on grades zero, one, and two, and its grade-three characteristic polynomial is

\[
\chi_{X_a|V_3}(x)=x^{D-1}\left(x^2+\frac{3N}{8}\right).
\tag{3}
\]

No positivity or integral form is assumed.

## The canonical commutator has the same zero mode

The spectrum note constructs another mixed state \(k(a)=(25h(a)-a)/24\), where \(h(a)\) has bracket weight five and

\[
o(h(a))=\frac1{2\kappa}\sum_{i<j}
B(\psi(u_i,u_j),a)[Q_{u_i},Q_{u_j}],
\qquad \kappa=\frac{104725}{8}.
\tag{4}
\]

The displayed zero-mode contraction is independent of the orthonormal basis. No equality of chosen state representatives is needed here.

In fact, \(o(k(a))=X_a\) on every grade, not just grade three. To see this, sum the global ordinary-mode identity from [the associativity theorem](extremal-primary-associativity.md#the-zero-mode-commutator),

\[
[Q_b,Q_c]=o(F(b,c))+\frac8{75}o(L(-2)\psi(b,c))
-\frac{14}{25}Q_{\psi(b,c)},
\]

along \(\beta^*a\). The reviewed identities \(F\beta^*=0\) and \(\beta\beta^*=\kappa I\) yield

\[
o(h(a))=\frac4{75}o(L(-2)a)-\frac7{25}Q_a
=\frac4{75}o(L[-2]a).
\tag{5}
\]

Substituting (5) in the definition of \(k(a)\) proves the claim. Thus the obstruction below also applies to that canonical commutator construction.

## The actual grade-four block

The algebraic Virasoro decomposition is

\[
V_4=U_0\mathbin\perp U_1\mathbin\perp U_2,
\quad
U_0=\operatorname{span}\{x,y\},
\quad U_1=L(-1)P,
\quad U_2=P_4,
\tag{6}
\]

where \(x=L(-4)\mathbf1\), \(y=L(-2)^2\mathbf1\). Its relevant forms are

\[
B|_{U_0}=\begin{pmatrix}240&144\\144&1344\end{pmatrix},
\qquad B(L(-1)b,L(-1)c)=6B(b,c).
\]

Put \(S_a(b)=S(a,b)=\Pi_{P_4}(a_1b)\), and let \(S_a^*:P_4\to P\) be its bilinear adjoint. Set

\[
A_a=\Pi_{P_4}Q_a|_{P_4},\qquad
v_0=-\frac{25x+2y}{131}.
\]

The ordinary primary commutator and the reviewed decomposition of \(a_1b\) give

\[
\begin{aligned}
Q_ax=Q_ay&=8L(-1)a,\\
Q_aL(-1)b&=2L(-1)\psi(a,b)+2S(a,b)+B(a,b)v_0,\\
Q_ap&=-\frac13L(-1)S_a^*p+A_ap\qquad(p\in P_4).
\end{aligned}
\tag{7}
\]

The last formula also follows directly from skewness and the factor six in the form on \(U_1\). The operator \(A_a\) is skew; no individual matrix entries or characteristic polynomial for it are assumed.

Ordinary normal ordering gives, on every grade,

\[
o(L(-2)a)
=\sum_{m\le-2}L(m)a_{2-m}
+\sum_{m\ge-1}a_{2-m}L(m).
\tag{8}
\]

Substituting the three types of vector in (6) into (8), and then using (2), yields the following complete block ratios relative to \(Q_a\):

| Block | Ratio for \(X_a\) |
| --- | --- |
| \(U_0\leftrightarrow U_1\) | \(49/24\) |
| \(U_1\to U_1\) | \(2/9\) |
| \(U_1\leftrightarrow U_2\) | \(2/9\) |
| \(U_2\to U_2\) | \(1/18\) |

All other blocks vanish. In particular,

\[
\begin{aligned}
X_ax=X_ay&=\frac{49}{3}L(-1)a,\\
X_aL(-1)b
&=\frac49L(-1)\psi(a,b)+\frac49S(a,b)
+\frac{49}{24}B(a,b)v_0,\\
X_ap&=-\frac2{27}L(-1)S_a^*p+\frac1{18}A_ap.
\end{aligned}
\tag{9}
\]

For explicit checks on (8), \(o(L(-2)a)x=o(L(-2)a)y=342L(-1)a\). On a primary \(p\in P_4\), it equals \(L(-1)a_3p+7Q_ap\), with \(a_3p=-S_a^*p\). On \(L(-1)b\), it equals

\[
20L(-1)\psi(a,b)+20S(a,b)
+B(a,b)\left(20w_4-\frac{15}{2}x-\frac12y\right),
\]

where \(w_4=-69x/2096-y/131\). These expressions give (9) directly.

## The forced quadratic trace

Only two reviewed scalar contractions are needed beyond (7). The primary moment gives

\[
\operatorname{Tr}_{V_4}Q_a^2=-158525172N,
\]

and the [symmetric-product Gram identity](extremal-symmetric-product.md#the-trace-consistency-and-quartic-limit) gives

\[
\operatorname{Tr}_P S_a^*S_a
=\left(\frac32K+\frac{75}{2096}(D-1)\right)N
=\frac{196359375}{131}N.
\tag{10}
\]

For example, (10) follows by contracting \(B(S(a,u_i),S(a,u_i))\) over an orthonormal basis, using the contracted trace of \(\Phi\). It does not require a norm-only value for the individual self-OPE \(S(a,a)\).

The contributions to \(\operatorname{Tr}_{V_4}Q_a^2/N\) are consequently

| Contribution | Value |
| --- | --- |
| Both \(U_0\leftrightarrow U_1\) cross terms | \(-432/131\) |
| \(U_1\) diagonal | \(4K=-104725\) |
| Both \(U_1\leftrightarrow U_2\) cross terms | \(-261812500/131\) |
| \(U_2\) diagonal | \(-156421875\) |

The first follows from (7), the second from the primary quadratic trace, and the third is \(-4\operatorname{Tr}S_a^*S_a/(3N)\). Subtraction from the known total gives the fourth, without evaluating \(A_a\) itself.

Apply the squared block ratios from (9). The exact result is

\[
\begin{aligned}
\frac1N\operatorname{Tr}_{V_4}X_a^2
={}&\left(\frac{49}{24}\right)^2\left(-\frac{432}{131}\right)
+\left(\frac29\right)^2\left(-104725-\frac{261812500}{131}\right)\\
&+\left(\frac1{18}\right)^2(-156421875)
=-\frac{1759991}{3}.
\end{aligned}
\tag{11}
\]

The displayed division by \(N\) abbreviates a polynomial identity in \(a\); the result also holds when \(N=0\).

## The arithmetic obstruction

At \(N=8/3\), equation (3) is the integral polynomial \(x^{D-1}(x^2+1)\), but (11) becomes

\[
\operatorname{Tr}_{V_4}X_a^2=-\frac{14079928}{9}\notin\mathbb Z.
\tag{12}
\]

Thus the grade-three arithmetic seed fails characteristic-polynomial integrality on grade four.

More generally, let \(R=\mathbb Z\) or \(\mathbb Z_{(p)}\). If \(X_a\) has characteristic polynomials in \(R[x]\) on both grades three and four, then (3) and the second characteristic coefficient of the skew operator in (11) give

\[
A:=\frac{3N}{8}\in R,
\qquad
B_2:=-\frac12\operatorname{Tr}_{V_4}X_a^2
=\frac{1759991N}{6}\in R.
\]

The exact integer identity

\[
\boxed{\frac N{24}=5B_2-3911091A}
\tag{13}
\]

therefore proves \(N\in24R\), without first assuming the complex norm rational. This is necessary only. At \(N=24\), for example, the grade-three characteristic polynomial and grade-four quadratic trace pass these necessary arithmetic checks, but no claim is made about the remaining grade-four characteristic coefficients.

Other mixed states can change the action on grade four while retaining the grade-three block. The full finite-grade realization theorem does not by itself make those changes compatible with modular multipliers. Equations (11)–(13) expose the next obstruction for the explicit intrinsic family; they neither prove nonexistence of the extremal VOA nor supply the missing universal arithmetic.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_grade_four_arithmetic_check.py`. The exact check verifies the low-grade block constants, skew-adjoint pairing, trace decomposition, and integer obstruction. It does not reconstruct the unknown primary-four matrices or assert their characteristic-polynomial integrality.

## Review

Independent whole-note review passed. The reviewer independently recomputed the global zero-mode identity, normal-order blocks, skew-adjoint pairings, trace contractions, and the \(p\)-local norm condition, and ran the exact check script successfully. No corrections were required.
