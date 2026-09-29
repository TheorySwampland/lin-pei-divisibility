# The quartic trace and the first surviving primary functional

Status: conditional on an actual VOA in the fixed class with \(c=48\), \(V_1=0\), and \(V_2=\mathbb C\omega\). An exact repeated-zero-mode recursion isolates the weight-twelve primary functional that can enter the quartic trace of a weight-three primary. This is a reduction to specified OPE data, not a norm-only formula, an existence theorem, or a Lin–Pei obstruction. Independent review passed.

Use the normalized invariant complex bilinear form and the standard bracket convention \(Y[v,z]=Y(e^{zL(0)}v,e^z-1)\). Put \(P=P_3\), \(Q=o(a)\) for \(a\in P\), and

\[
\mathcal T_4(a;q)=\operatorname{Tr}_VQ^4q^{L(0)-2}.
\]

The [reviewed primary-moment calculation](extremal-primary-moment.md) fixes the quadratic trace, but does not by itself fix this fourth power. No positivity, integral characteristic polynomial, or Lie identity for the alternating primary product is assumed below.

## The exact collision recursion

For a bracket-homogeneous state \(v\), define

\[
Z_r(v)=\operatorname{Tr}_VQ^r o(v)q^{L(0)-2},\qquad
d_s=(-1)^s(a[0])^s a.
\tag{1}
\]

Here \(d_s\) has bracket weight \(3+2s\), and \(Z_0=Z_V\). Write \(D=q\,d/dq\) and

\[
G_{2k}=-\frac{B_{2k}}{(2k)!}E_{2k}.
\]

Thus \(G_2=-E_2/12\); these \(G\)'s differ from the analytic normalization in the source cited below. For \(m\ge1\), define

\[
h_m^0=
\begin{cases}G_{m+1},&m\text{ odd},\\0,&m\text{ even},\end{cases}
\qquad
h_m^s=
\begin{cases}
\displaystyle\frac2{m!}\sum_{n,k\ge1}n^m k^s q^{nk},&s\ge1,\ m-s\text{ odd},\\
0,&s\ge1,\ m-s\text{ even}.
\end{cases}
\tag{2}
\]

The nonzero second expression is equivalently

\[
h_m^s=
\begin{cases}
\displaystyle\frac{(m-s)!}{m!}D^sG_{m-s+1},&m>s,\\[4pt]
\displaystyle\frac{(s-m)!}{m!}D^mG_{s-m+1},&s>m.
\end{cases}
\tag{3}
\]

In particular every nonzero \(h_m^s\) has even weight \(s+m+1\ge2\). The required recursion is

\[
\boxed{\displaystyle
Z_{r+1}(v)=Z_r(a[-1]v)
-\sum_{s=0}^{r}\binom rs\sum_{m\ge1}
h_m^s Z_{r-s}(d_s[m]v).}
\tag{4}
\]

The sums are finite after acting on the displayed states. Equation (4) is the constant Laurent coefficient at a collision of two insertions in [Addabbo–Keller, *Modularity of Vertex Operator Algebra Correlators with Zero Modes*, v2, equation (3.2.2)](https://arxiv.org/html/2411.08008v2#S3.SS2). Set their repeated inserted zero mode and first vertex state equal to \(Q=o(a)\) and \(a\), respectively. Associativity identifies the left collision coefficient with \(Z_r(a[-1]v)\); their first term is \(Z_{r+1}(v)\).

There is no omitted bracket-zero contribution. For \(s=0\),

\[
\operatorname{Tr}Q^r o(a[0]v)q^{L(0)-2}
=\operatorname{Tr}Q^r[Q,o(v)]q^{L(0)-2}=0.
\]

For \(s\ge1\), \(o(d_s)=(-1)^s\operatorname{ad}_Q^sQ=0\), and hence \(o(d_s[0]v)=0\). These are exact zero-mode commutators, not a claim that \(d_s\) itself vanishes.

For clarity, the conversion from the source's \(2\pi i\)-scaled bracket is explicit. Its equation (2.2.20), after rescaling the modes and taking the constant term at \(\zeta_2/\zeta_1=e^{-z}\), gives

\[
h_m^s=\frac1{m!}\operatorname{CT}_z
\sum_{n\ne0}n^{m-s}e^{-nz}D^s(1-q^n)^{-1}.
\tag{5}
\]

For \(s=0\), the usual Laurent expansion of the Weierstrass functions gives (2). For \(s\ge1\), pairing \(n\) with \(-n\) yields the convergent double series in (2); interchanging its two positive summation indices gives the second case of (3). This also fixes the sign of (4). For example, its \(r=0\), \(m=1\) contribution is \(+E_2Z(a[1]v)/12\), in agreement with the reviewed quadratic recursion.

The source's general quasi-modularity theorem is not being used to assert homogeneous weight without proof. In (4), homogeneity follows directly by induction: the correction state has weight \(\operatorname{wt}[v]+2+2s-m\), and the sum of its weight, the remaining \(3(r-s)\), and the coefficient weight \(s+m+1\) equals \(\operatorname{wt}[v]+3(r+1)\). This argument applies to the repeated single zero mode used here and needs no heavy-Heisenberg closure assumption.

## The first primary term that survives the design

Start (4) with \(\mathcal T_4=Z_3(a)\) and continue until every term is a one-point trace. The branch that always selects the first term gives exactly

\[
Z_V(w_{12}),\qquad w_{12}=a[-1]\bigl(a[-1](a[-1]a)\bigr).
\tag{6}
\]

Its coefficient is one. Every other branch has at least one correction coefficient of weight at least two. Consequently its final one-point state has even bracket weight at most ten. All states involved are homogeneous polynomials of degree four in \(a\).

The full three-step expansion can also be displayed without a recursion tree. Define the \(q\)-linear operator

\[
\mathscr L(v)=a[-1]v-\sum_{m\ge1}h_m^0a[m]v.
\]

Extending \(Z_V\) linearly over scalar series, equation (4) gives

\[
\mathcal T_4=Z_V\!\left(
\mathscr L^3a
-\sum_{m\ge1}h_m^1\bigl(d_1[m]\mathscr L(a)
+2\mathscr L(d_1[m]a)\bigr)
-\sum_{m\ge1}h_m^2d_2[m]a
\right).
\tag{6a}
\]

Here \(\mathscr L\) acts on state factors and does not differentiate scalar coefficients. Equation (6a) makes the finite OPE content of the subsequent remainder explicit.

The [reviewed conformal-design consequence](extremal-charge48-audit.md#the-design-consequence) kills every nonvacuum primary one-point trace through weight eleven, and descendant recursion kills the corresponding descendant traces. The algebraic Virasoro decomposition at \(c=48\) supplies the projections, without a positive real form. Thus all terminal states of weight at most ten may be replaced by their bracket-vacuum Virasoro components. The same holds for the lower-primary descendant components of \(w_{12}\). Its only additional possible one-point contribution is its primary of weight twelve.

Let

\[
p_{12}(a)=\Pi_{P_{12}}\bigl(a_{-1}(a_{-1}(a_{-1}a))\bigr),
\qquad
\kappa(a)=\operatorname{Tr}_{V_3}o(p_{12}(a)).
\tag{7}
\]

The ordinary leading component of (6) is the ordinary state in (7), and the primary component is unchanged by the triangular bracket coordinate change. Since a nonvacuum primary has zero diagonal trace on the vacuum module and \(V_1=0\), its weight-twelve trace is a cusp form. Hence

\[
Z_V(p_{12}(a))=\kappa(a)\Delta.
\]

Define \(\mathcal R_a(q)\) by the following finite, unambiguous procedure: expand (4) completely, and in each terminal one-point trace retain only the bracket-vacuum Virasoro projection of its state. For the leading state (6), also retain only that vacuum projection. Then

\[
\boxed{\displaystyle
\mathcal T_4(a;q)=\mathcal R_a(q)+\kappa(a)\Delta,\qquad
\operatorname{Tr}_{V_3}Q^4=[q]\mathcal R_a+\kappa(a).}
\tag{8}
\]

This specifies the remainder using only finitely many state products, vacuum projections, and the usual Virasoro one-point recursion applied to the known character \(J^2-393767\). It does not presume those vacuum projections are determined by \(\langle a,a\rangle^2\). In particular, the primary-four projection of \(a_1a\) is an available self-OPE datum whose contribution has not been eliminated here.

## The equivalent Casimir functional

Choose dual bases \(u_i,u^i\) of \(P_3\), and define

\[
C_{12}=\Pi_{P_{12}}\lambda^{(12)},\qquad
\lambda^{(12)}=\sum_i(u_i)_{-7}u^i.
\tag{9}
\]

The [reviewed Casimir pairing identity](extremal-charge48-audit.md#the-lowest-primary-casimir), obtained from ordinary adjointness and skew symmetry, gives for a primary \(p\in P_{12}\)

\[
\langle C_{12},p\rangle=-\operatorname{Tr}_{V_3}o(p).
\]

Therefore the exact term in (8) can also be written

\[
\boxed{\displaystyle
\kappa(a)=-\left\langle C_{12},
a_{-1}(a_{-1}(a_{-1}a))\right\rangle.}
\tag{10}
\]

Design eleven forces \(\lambda^{(r)}\) to be vacuum-valued for \(r\le11\), but does not supply \(C_{12}=0\). Equations (8)–(10) identify exactly where this first surviving primary functional enters the quartic zero-mode recursion. They do not prove that \(C_{12}\), or its restriction to these quartic states, can vary independently in an actual VOA. Additional associativity identities could constrain it. Even a proof of \(C_{12}=0\) would leave the evaluation of the specified vacuum-projection remainder to be done.

For a nonisotropic \(a\), the invariant block in the reviewed primary-moment note also gives the useful consistency identity

\[
\operatorname{Tr}_{V_3}Q^4
=\frac9{32}\langle a,a\rangle^2
+\operatorname{Tr}_{P_3}\psi_a^4.
\tag{11}
\]

Here \(\psi_a a=0\), so taking the trace on all of \(P_3\) agrees with taking it on \(a^\perp\). Both sides are polynomial in \(a\), so (11) also holds for isotropic \(a\). No Jacobi identity is used.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_quartic_trace_check.py`. The check compares the double-series and Eisenstein-derivative coefficients, exhausts the recursion's weight paths through the quartic case, and verifies its sign on the Heisenberg Wick model and the block coefficient in (11). It does not implement an unknown extremal VOA or evaluate its primary-twelve functional.

## Review

An independent reviewer directly checked the Addabbo–Keller source normalization, including every \(2\pi i\) factor and the signed pairing of positive and negative summation indices. The reviewer rederived the bracket-zero cancellation and the coefficients of the finite expansion (6a), then verified the unique weight-twelve term, the triangular primary projection, the Casimir sign, and the fourth-power block. The exact check also passed. No correction was required, and no norm-only or free-realizability claim was inferred.
