# The Griess moment in a product of two current-free factors

Status: the charge-48 commutator parameter is explicit for every actual tensor product of two current-free charge-24 VOAs. A primary confined to one factor and the relative conformal vector both give nonintegral forced grade profiles, obstructing arithmetic completion of their prescribed total-Virasoro commutator families. Mixed choices, together with the reviewed tensor contraction-rank theorem, give actual normalizations with even scalar profiles. A separate factor-state construction also supplies a pole-one normalization and arithmetic completion for every such tensor product. Independent review passed.

Let \(U,W\) be strongly rational holomorphic VOAs of central charge 24 with \(U_1=W_1=0\), and let \(V=U\otimes W\). No uniqueness assertion for either factor is needed; \((V^\natural)^{\otimes2}\) is an actual example. Both factor characters are \(J=j-744\), and

\[
Z_V=J^2,\qquad d:=\dim V_2=393768,\qquad
\dim V_3=42987520.
\tag{1}
\]

All pairings below are normalized invariant complex bilinear forms. We use the reviewed [charge-48 modular reduction](mixed-charge48.md), [grade-three commutator](commutator-grade-three.md), and [charge-24 pole-one construction](mixed-pole-one.md).

## The quadratic trace in one factor

Let \(p\in P_2(U)\) be an ordinary primary, and put \(N=\langle p,p\rangle\). Then

\[
\boxed{\operatorname{Tr}_{U_2}o(p)^2=4620N.}
\tag{2}
\]

This is an exact modular consequence, including when \(N=0\). To prove it, first note that the primary one-point function \(Z_U(p)\) is a holomorphic weight-two modular form and hence vanishes. The bracket-two state \(p[1]p\) has ordinary leading component \(p_1p\), whose projection onto the conformal line is \((N/6)\omega_U\). Its primary component also has zero one-point trace. Since the bracket conformal vector is \(\widetilde\omega_U=\omega_U-\mathbf1\),

\[
A_p:=Z_U(p[1]p)=\frac N6 D_qJ.
\tag{3}
\]

The quadratic Zhu recursion, in the normalization used in the mixed bracket note, gives

\[
T_p:=\operatorname{Tr}_Uo(p)^2q^{L_0-1},\qquad
T_p-\frac N{72}E_2D_qJ\in M_4^!.
\]

The modular correction has pole at most one, so it belongs to \(E_4\mathbb C[j]_{\le1}\). The vacuum action and \(U_1=0\) require \(T_p=O(q)\). Cancelling its pole and constant coefficient determines the correction exactly:

\[
\boxed{T_p=\frac N{72}\left(E_2D_qJ+E_4(j-1008)\right).}
\tag{4}
\]

Indeed,

\[
\begin{aligned}
E_2D_qJ&=-q^{-1}+24+196956q+O(q^2),\\
E_4(j-1008)&=q^{-1}-24+135684q+O(q^2).
\end{aligned}
\]

Their sum has coefficient \(332640=72\cdot4620\) at \(q\), proving (2). Polarization also gives \(\operatorname{Tr}_{U_2}o(p)o(p')=4620\langle p,p'\rangle\) for primary \(p,p'\). The same argument applies to \(W\).

## Two actual choices with obstructed grade arithmetic

For a nonisotropic primary \(u\in P_2(V)\), the total-Virasoro construction uses

\[
b_5=u[0]L_V[-2]^2\mathbf1,
\qquad b_7=u[0]L_V[-3]^2\mathbf1.
\tag{5}
\]

Write \(N_u=\langle u,u\rangle\), \(S(u)=\operatorname{Tr}_{V_2}o(u)^2\), and \(t=-16\cdot48N_u\). The additional grade-three moment \(\mu\) gives the parameter

\[
\boxed{m(u):=\frac\mu t=-\frac{S(u)}{24N_u}+\frac d{144}.}
\tag{6}
\]

In the family consisting of (5) and any primary states of weight seven whose zero modes annihilate both \(V_2\) and \(V_3\), every pole-one normalization necessarily has

\[
\beta_2=-5040+\frac{128(d+377928)}{m+3300},
\qquad
\beta_3=131232-\beta_2,
\tag{7}
\]

provided \(m\ne-3300\). This includes the allowed weight-seven off-diagonal entries. It does not assume that a complex normalization exists for the chosen states.

First choose \(u=p\otimes\mathbf1\), with \(p\in P_2(U)\) nonisotropic. On

\[
V_2=(U_2\otimes\mathbf1)\oplus(\mathbf1\otimes W_2),
\]

its zero mode acts only on the first summand. Equations (2) and (6) give

\[
S(u)=4620N_u,\qquad m=2542.
\]

Next take the relative conformal vector

\[
r=\omega_U\otimes\mathbf1-\mathbf1\otimes\omega_W.
\tag{8}
\]

It is primary for the total Virasoro algebra: the two \(L(2)\) vacuum terms cancel. Its norm is 24, and \(o(r)=L_0^U-L_0^W\) has eigenvalues \(+2,-2\) on the two summands of \(V_2\). Hence \(S(r)=4d\) and \(m(r)=0\).

The forced profiles are therefore

| Actual primary | \(m\) | \(\beta_2\) | \(\beta_3\) |
| --- | ---: | ---: | ---: |
| A nonisotropic primary in one factor | \(2542\) | \(1507248/127\) | \(15159216/127\) |
| The relative conformal vector | \(0\) | \(6845424/275\) | \(29243376/275\) |

Neither row has integral grade contributions. Consequently neither prescribed total-Virasoro family can satisfy the finite arithmetic criterion at pole one, even after adding arbitrarily many weight-seven primary states annihilating both grades. This is an actual obstruction to those choices of states, not an obstruction to every pole-one construction on \(V\).

For the relative vector, the extra block \(\Phi_r\) itself vanishes. On a primary in either tensor factor, \(r_0v\) is the appropriately signed derivative and \(r_1v=\pm2v\), so \(\Phi_r(v)=r_0v-\tfrac12L(-1)(r_1v)=0\); also \(\Phi_r(r)=0\). These vectors span \(P_2(V)\). Thus the nonintegral profile in the second row persists even when the extra grade-three operator block is absent.

## Every finite parameter is realized

There is an orthogonal decomposition

\[
P_2(V)=P_2(U)\oplus P_2(W)\oplus\mathbb Cr.
\]

For

\[
u=p_U\otimes\mathbf1+\mathbf1\otimes p_W+a r,
\qquad
D=\langle p_U,p_U\rangle+\langle p_W,p_W\rangle,
\qquad R=24a^2,
\]

the norm is \(N_u=D+R\). The cross quadratic traces vanish: the two factor primaries act on disjoint summands of \(V_2\), and their cross terms with \(o(r)\) have zero trace because every primary weight-two one-point function vanishes. Equations (2) and (8) therefore give

\[
S(u)=4620D+\frac d6R,
\qquad
\boxed{m(u)=2542\frac{D}{D+R}.}
\tag{9}
\]

Every \(m\in\mathbb C\) occurs with nonzero norm. Fix a primary \(p_0\in P_2(U)\) of norm one, choose any prescribed \(N\ne0\), and take

\[
u=\sqrt{\frac{mN}{2542}}\,p_0\otimes\mathbf1
+\sqrt{\frac{N}{24}\left(1-\frac m{2542}\right)}\,r.
\tag{10}
\]

Complex square roots are permitted; no Hermitian reality condition is being imposed. The vector in (10) has norm \(N\) and parameter \(m\).

This also realizes the exact modular obstruction \(m=-3300\). For example,

\[
u=\sqrt{-\frac{1650}{1271}}\,p_0\otimes\mathbf1
+\sqrt{\frac{2921}{30504}}\,r
\tag{11}
\]

has norm one. The [charge-48 obstruction](mixed-charge48.md#exact-obstruction-for-the-commutator-family) then excludes even a complex pole-one normalization within its total-Virasoro commutator family augmented by the specified common-kernel primary states of weight seven.

Conversely, the [tensor contraction-rank theorem](tensor-contraction-rank.md) supplies two independent actual weight-seven contractions from primaries annihilating both active grades. Therefore every \(m\ne-3300\) has a complex normalization using \(b_5,b_7\) and those two kernel primaries. As \(m\) varies, equation (7) realizes every value of \(\beta_2\) except \(-5040\). In particular,

\[
m=\frac{570452}{35}
\quad\Longrightarrow\quad
(\beta_2,\beta_3)=(0,131232).
\tag{12}
\]

The chosen \(u\), the four states, and their complex normalization are actual. Both scalar contributions are even, so the finite augmentation described below supplies the mixed criterion for this tuned total-Virasoro family as well. Integral characteristic polynomials are required only for the resulting finite combined operators; none are asserted for the original four states on all grades.

## A factor-state pole-one construction

There is nevertheless a different actual pole-one construction for every \(U\otimes W\). Use the reviewed three-state normalization in \(U\), tensor each state with \(\mathbf1_W\), and multiply its multiplier matrix \(C^U\) by two. Bracket weights are unchanged by tensoring with the vacuum. Its contraction and quadratic traces factor as

\[
A_{ij}^V=A_{ij}^U J,\qquad
T_{ij}^V=T_{ij}^U J.
\]

The charge-24 identities therefore give

\[
\sum_{i,j}2C_{ij}^UA_{ij}^V=4J^2,
\qquad
\boxed{B_V=2J B_U=\frac{E_2J^2+J D_qj}{3}.}
\tag{13}
\]

The multiplier pole remains one. In the charge-24 construction, the weight-five entry contributes 21 to its grade-two scalar and the weight-seven entries contribute \(-25\). At charge 48 the same grade is paired with the constant coefficients \(264\) and \(24\) of their respective multiplier forms, and the matrix has been doubled. Thus

\[
\boxed{\beta_2=2(264\cdot21-24\cdot25)=9888.}
\tag{14}
\]

The derivative term in (13) has zero constant coefficient, so

\[
\operatorname{CT}B_V=\frac{393768-72}{3}=131232,
\qquad
\boxed{\beta_3=121344.}
\tag{15}
\]

Both scalar contributions are even by these exact character computations. No divisibility conjecture is assumed.

Append finitely many odd bracket states whose combined zero modes span \(\mathfrak{so}(V_2)\oplus\mathfrak{so}(V_3)\), using [higher Zhu realization](higher-zhu-realization.md), and extend the matrix by zero rows and columns. Both grades have dimension at least five. The reviewed [square-span theorem](skew-square-span.md) therefore converts (14)–(15) into the finite integral-characteristic-polynomial decompositions. The vacuum and missing grade require only zero operators.

The same augmentation applies to the normalized four-state total-Virasoro family in (12), whose profile is \((0,131232)\).

**Theorem.** Every tensor product of two strongly rational holomorphic charge-24 VOAs with vanishing weight-one spaces admits a pole-one normalization satisfying the full mixed bracket criterion. The nonzero multiplier entries may remain confined to the three factor states from the charge-24 construction; additional states enter only the finite decompositions.

These factor states use the Virasoro operators of \(U\), whereas (5) uses the total Virasoro algebra of \(V\). Moreover, the factor weight-seven primary is required to annihilate \(U_2\), not \(U_3\). The factor-state theorem therefore does not contradict either obstruction above. The separate tuned total-Virasoro construction uses the additional rank theorem in [the companion note](tensor-contraction-rank.md). No extension to higher tensor powers is claimed here.

Pole one is minimal for both constructions in the mixed criterion. At pole zero, a nonzero multiplier requires both positive odd bracket weights to equal one, but \(V_{[1]}=V_1=0\).

## Verification

Run the exact check from the repository root:

```sh
uv run research/lin-pei-divisibility/work/tensor_griess_moment_check.py
```

It checks the weight-four moment, coefficient 4620, tensor moment ratio, all displayed rational profiles, the norm in (11), the tuning in (12), and the factor-state moment and grade contributions. Actual state existence, tensor factorization, and the finite decomposition theorem enter through the arguments and reviewed results cited above.

## Review

A focused independent whole-batch review passed the factor quadratic trace, tensor norm and trace decomposition, every parameter and scalar profile, the actual obstruction at \(m=-3300\), and both normalization and arithmetic-completion arguments. It also checked the companion contraction-rank proof and ran both exact scripts. The requested synchronization of the rank statements around (12) and in the final scope paragraph has been incorporated. An additional independent read and script run found no mathematical issue.
