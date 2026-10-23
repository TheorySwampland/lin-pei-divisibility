# Frobenius conformal quotient

Research date: 2026-10-23. Above three, the actual original-row quotient has a Frobenius-reindexed conformal vertex algebra structure. Its conformal vector is the surviving divided cubic stress state, and all its field modes agree with the descended coordinate generators. The central parameter divides from \(24n\) to \(8n\). This identifies the nontrivial quotient through which a saturated Virasoro correction must lift; it does not construct that invariant lift or establish Lin–Pei divisibility. A separate [Heisenberg calculation](heisenberg-frobenius-obstruction.md) excludes a natural auxiliary block by an actual state in this quotient.

Continuation: the [Frobenius Ward lift](frobenius-ward-lift.md) identifies the canonical successor with the full Tate connection on this quotient. Its dual connection obstructs a horizontal lift of the prescribed constant quotient vacuum, even with the full original-row correction module. Ordinary global Ward invariance remains open.

The [entry](../ENTRY.md) was reread in full, starting from the clean worktree at `c26422d`. This is an author derivation from the [original-row module](original-row-invariant.md), [simultaneous Virasoro system](virasoro-torsion-correction.md), and the inherited [full coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md). The last input supplies both the positive coordinate coaction and all negative coordinate distributions, together with their actual field covariance and integral central scalar. No independent audit is being asserted.

## The actual radical quotient

Let \(S\) be the coefficient DVR above three, assume \(3\nmid n\) and \(V_2=F\omega\), and put

\[
\nu=n/12,
\quad \kappa=12n,
\quad A\subseteq L=L^\#\subseteq U=A^\#,
\quad I=A\cap\nu^{-1}U,
\quad R=S/3S.
\tag{1}
\]

Since \(\nu\) is a unit times \(1/3\), the ideal has the exact description

\[
\boxed{I=\{a\in A:B(a,A)\subseteq3S\}.}
\tag{2}
\]

Thus \(I/3A\) is the radical of the induced invariant pairing on \(A/3A\). The quotient

\[
N=A/I
\tag{3}
\]

is an actual vertex algebra over \(R\), with finite conformal grades and induced pairing of zero radical. Its grades need not be free over \(R\). The ideal \(I\) is stable under the full supplied coordinate distributions: both \(A\) and \(\nu^{-1}U\) are stable, so their intersection is stable.

For the canonical overorder used in the original-row construction, full negative stability follows directly from its actual multiplication description \(U=\operatorname{span}_S Y(L)L\), \(A=U^\#\). Negative coordinate covariance transforms a coefficient of \(Y(x,z)y\), with \(x,y\in L\), into coefficients whose local positive-coordinate transform of \(x\) and negative-coordinate transform of \(y\) still lie in \(L\). Hence \(U\) is stable. Adjoint coordinate stability gives the same conclusion for \(A\). This uses the full coordinate stability of the midpoint module, not only its ordinary mode action.

The conformal-line identity \(A_2=S\omega\), together with \(B(\omega,\omega)=\kappa\), gives \(\omega\in I\). Consequently every ordinary \(L_j\), including translation \(T=L_{-1}\), acts as zero on \(N\). The grading and translation identities imply

\[
\boxed{N_m=0\quad(3\nmid m),\qquad
Y_N(a,z)\in\operatorname{End}_R(N)[[z^3,z^{-3}]].}
\tag{4}
\]

The first assertion uses \(L_0=m\) on grade \(m\); an integer prime to three is a unit in \(R\). For the second, \(\partial_zY_N(a,z)=Y_N(Ta,z)=0\), so coefficients at exponents not divisible by three vanish.

Define the reindexed algebra by

\[
\widetilde N_r=N_{3r},
\qquad
\widetilde Y(a,t)=\sum_{m\in\mathbb Z}a_{3m+2}t^{-m-1},
\qquad t=z^3.
\tag{5}
\]

Vacuum and locality descend directly. For example, one may increase a locality exponent to a multiple of three and use \((z-w)^3=z^3-w^3\). The Hasse translations are

\[
\widetilde T^{(j)}=T^{(3j)}\quad\text{on }N.
\tag{6}
\]

Their iterative identities follow from the original ones and \(\binom{3(i+j)}{3i}\equiv\binom{i+j}{i}\pmod3\). The creation and Hasse translation covariance identities therefore descend as well. Equivalently, the original coefficient identities restricted to the powers in (4) give the vertex algebra identities for (5). In particular, \(\widetilde N\) is a graded vertex algebra over \(R\), with \(\widetilde N_0=R\mathbf1\).

## Coordinate descent with the central scalar retained

The action on \(N\) of each split positive or negative coordinate group has zero ordinary infinitesimal action, since every \(L_j\) is zero. Its coordinate coefficients consequently depend only on cubes of the coordinate parameters.

Here is the finite-coefficient justification. For a positive jet group, or a negative coordinate family over a universal nilpotent parameter ring, differentiate the group action in any translated coordinate direction. The derivative is the action of a translated Lie generator, hence is zero. In characteristic three, a power series with every partial derivative zero contains only monomials whose parameter exponents are multiples of three. Every fixed input grade, output grade, and parameter order uses finitely many coefficients; taking a sufficiently larger nilpotent order before differentiating avoids a truncation-edge issue. These compatible finite calculations give descent through the relative Frobenius of the coordinate group. The scaling action is handled in the same way, or directly from the multiples-of-three grading in (4).

No inverse Frobenius on \(R\) is required. Relative Frobenius replaces the coordinate variables by their cubes while leaving the base ring fixed. The coordinate groups are defined over the prime ring, and the resulting parameter-series expressions define their descended action over \(R\).

The mixed central scalar must be descended too. The accepted coordinate construction calibrates its universal scalar using an even self-dual lattice VOA. At the present central charge choose the auxiliary lattice VOA as

\[
W=(V_{E_8}^{\otimes n})^{\otimes3}.
\]

Coordinate action and normalized vacuum correlation multiply under tensor product. If \(\mu_c\) denotes the fixed central scalar at central charge \(c\), this gives the exact identity

\[
\boxed{\mu_{24n}=\mu_{8n}^{\,3}.}
\tag{7}
\]

The scalar \(\mu_{8n}\) is integral by the same auxiliary lattice construction. Its coordinate coefficients are universal integers at the specified integer central charge. Reduction of (7) is therefore precisely the relative Frobenius pullback of the scalar at central charge \(8n\). Thus the descended positive and negative actions fit together with that central extension. Simply setting the ordinary Lie central term to zero would have lost this information.

Write \(D_j\) for the descended coordinate generators, with the same infinitesimal sign convention as the original \(L_j\). Their integral Virasoro relation is

\[
\boxed{
[D_r,D_s]=(r-s)D_{r+s}
+\delta_{r+s,0}\,4n\binom{r+1}{3}\operatorname{id}.
}
\tag{8}
\]

This is central charge \(8n\), expressed using the integral half-central parameter \(4n\); it does not divide by three inside \(R\). Scaling and translation give

\[
D_0|_{\widetilde N_r}=r,
\qquad D_{-1}=\widetilde T=T^{(3)}.
\tag{9}
\]

## Covariance of the reindexed fields

The original coordinate action is compatible with actual vertex fields, including negative coordinate changes. This compatibility descends to (5). The relevant elementary identity is

\[
\bigl(g(z+X)-g(z)\bigr)^3
=g^{(F)}(t+X^3)-g^{(F)}(t),
\qquad t=z^3,
\tag{10}
\]

where \(g^{(F)}\) has the cubed coordinate coefficients. Thus the centered local coordinate in the field covariance formula is exactly the centered local coordinate for the reindexed field after relative Frobenius. Comparing the finite coefficients after Frobenius pullback proves the descended covariance identity; the substitution on universal coordinate variables is injective. The central scalar cancels in conjugation, while its composition law remains the one fixed by (7).

This step supplies a coordinate action compatible with the new state-field map. An abstract projective action on the underlying graded module alone would not identify its generators as modes of a state.

## The surviving cubic state and all of its modes

The negative integral flow

\[
g_s(z)=z(1+2sz^{-2})^{1/2}
\tag{11}
\]

has coefficients in \(\mathbb Z[1/2]\). Its original coordinate action is \(\exp(-sL_{-2})\), so the coefficient of \(s^3\) supplies the actual state

\[
w=\frac{L_{-2}^3\mathbf1}{6}\in A_6.
\tag{12}
\]

After relative Frobenius, (11) is the same negative flow in the reindexed variable with parameter \(s^3\). Comparing the first descended coefficient gives

\[
\boxed{D_{-2}\mathbf1=\bar w\in\widetilde N_2.}
\tag{13}
\]

The state survives. The ordinary \(L_2,L_{-2}\) commutator gives

\[
\begin{aligned}
B(w,w)
&=\frac{\kappa(\kappa+4)(\kappa+8)}6\\
&=32n(3n+1)(3n+2)
\equiv n\pmod3.
\end{aligned}
\tag{14}
\]

This is a unit, so \(w\notin I\). Its norm alone would not prove conformality. The full field identification follows from the descended negative coordinate covariance.

Let \(E(t)=\sum_{j\ge0}\widetilde T^{(j)}t^j\). The infinitesimal covariance for \(D_{-2}\) is

\[
[D_{-2},\widetilde Y(a,t)]
=\sum_{j\ge-1}(-1)^{j+1}t^{-j-2}
\widetilde Y(D_ja,t).
\tag{15}
\]

For a fixed homogeneous \(a\), the sum on the right is finite in its positive-index direction. Apply (15) to the vacuum and use creation:

\[
\widetilde Y(a,t)\bar w
=D_{-2}E(t)a
-\sum_{j\ge-1}(-1)^{j+1}t^{-j-2}E(t)D_ja.
\tag{16}
\]

Skew symmetry, \(E(t)E(-t)=1\), and the translated-coordinate identity

\[
E(t)D_{-2}E(-t)
=\sum_{k\ge0}t^kD_{-2-k}
\tag{17}
\]

then give

\[
\boxed{
\widetilde Y(\bar w,t)a
=\sum_{j\in\mathbb Z}D_ja\,t^{-j-2}
\quad\text{for every }a\in\widetilde N.
}
\tag{18}
\]

Identity (17) comes from translating the vector field, so it uses the supplied Hasse coordinate action rather than division by factorials in characteristic three. Each coefficient of (16)–(18) is finite on a homogeneous input.

In the original indices, the all-mode conclusion is

\[
\boxed{w_{3j+5}=D_j\quad\text{on }A/I.}
\tag{19}
\]

Equations (8), (9), and (18) prove that \(\bar w\) is a conformal vector for the reindexed vertex algebra, with central charge \(8n\). They also imply the expected self-OPE identities, but the argument identifies the modes on every state and does not rely on those self-OPE checks alone.

## What this changes in the invariant problem

The sufficient smaller correction problem is the equivariant lifting problem for

\[
0\longrightarrow I/3A
\longrightarrow A/3A
\longrightarrow N\longrightarrow0,
\tag{20}
\]

after multiplication by \(\nu\) and completion. Every ordinary Virasoro-labelled global current acts as zero on \(N\). The result above shows that this quotient nevertheless retains a nontrivial conformal field through its Frobenius coordinate action; it is not a vacuum-only quotient. Its divided stress state has unit norm and is explicitly identified by (18).

A Lie-invariant lift of the quotient vacuum in (20) would solve the Virasoro restriction in \(K=\nu I/A\). The descended action does not supply such a splitting: zero ordinary Lie action on a quotient does not imply an equivariant section in characteristic three. Allowing the larger kernel \(H_I\) can add further corrections through \(L/A\).

The [Heisenberg block obstruction](heisenberg-frobenius-obstruction.md) gives an explicit instance of this distinction. Its ordinary stress projection passes the weight-two and weight-four integrality tests, but \(w\) detects a nonzero quotient contribution at sewing degree three. The prospective correction then fails even to pair integrally with \(A\).

No rationality, holomorphy, \(C_2\)-cofiniteness, characteristic-zero lift, or freeness of the grades of \(\widetilde N\) is inferred. The selected original critical grade \(n\) still lies in \(I\) because \(3\nmid n\); this is compatible with, and does not resolve, the existing selected linking equation. A solution must still lift the specified vacuum and cancel the full nonvacuum pairing, rather than discard the Frobenius quotient.
