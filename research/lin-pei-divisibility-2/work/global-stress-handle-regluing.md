# Stress handle re-gluing and its arithmetic boundary

Author derivation, 2026-10-27, batch 43 from `de5b177`. The [entry](../ENTRY.md) was reread in full. A canonical nonseparating sewing source, followed by two ordinary zero-mode residues, acts on the critical state space by \((n/12)I\). Its first trace is exactly the Lin–Pei quantity. Re-gluing finitely many copies by permutations gives an actual exterior-power identity, whose top coefficient proves that this entire selected operation cannot descend to an integral endomorphism at the relevant primes. The obstruction holds for every eligible VOA with nonzero critical space; it does not require a family calculation.

The full weight-two handle has an additional finite OPE return. An exact determinant identity below keeps that return and specifies its possible cancellations. No integrality of the full handle, no global invariance of its selected stress component, and no counterexample to Lin–Pei are asserted.

## The actual handle source

Let \(V\) satisfy the [specified hypotheses](../input/01-lin-pei-divisibility.md), with \(c=24n\), normalized invariant bilinear form \(B\), and \(d_h=\dim V_h\). Write

\[
Y(u,z)=\sum_{m\in\mathbb Z}u_mz^{-m-1},
\qquad o(u)=u_{k-1}\quad(u\in V_k).
\tag{1}
\]

The form is symmetric, distinct grades are orthogonal, and every graded restriction is nondegenerate. The sewing convention inserts the identity tensor in \(V_k\otimes V_k^\vee\), or its inverse-Gram representative in \(V_k\otimes V_k\). This is the convention of [Carpi–Codogni, §2.1 and §5.8, equation (28)](https://arxiv.org/html/2605.26972v1#S5.SS8). Their sewing operation also permits joining two marks on the same connected surface. Only finite coefficients of that operation are needed here.

Fix a grade \(h\), and let \(P_h\) be the grading projection. On a sphere put the incoming and outgoing states at \(0\) and \(\infty\), and put two additional marks at \(z,w\), in the radial expansion \(|z|>|w|>0\). Before sewing, the relevant block is the matrix coefficient

\[
B\bigl(b,Y(u,z)Y(v,w)a\bigr),
\qquad a,b\in V_h.
\tag{2}
\]

Sew the two additional marks together, and select grade \(k\) at that new handle. For a basis \(\{u_a\}\) of \(V_k\) with \(B\)-dual basis \(\{u^a\}\), its open return is

\[
\mathcal A_{h,k}(z,w)
=P_h\sum_aY(u_a,z)Y(u^a,w)P_h.
\tag{3}
\]

This is the coefficient of the handle sewing parameter to the power \(k\); that monomial is suppressed in (3). It is a genus-one source with two external marks. Now take its two specified residues:

\[
\boxed{
C_{h,k}
=\operatorname*{Res}_{z=0}\operatorname*{Res}_{w=0}
z^{k-1}w^{k-1}\mathcal A_{h,k}(z,w)
=\sum_a o(u_a)o(u^a)\big|_{V_h}.
}
\tag{4}
\]

Each zero mode preserves \(V_h\), so (4) is a finite endomorphism of the actual state space. The residue is a coefficient operation in the displayed radial expansion, not a newly asserted globally defined differential on the sewn curve. It uses the original vertex products, the actual coevaluation, and fixed local coordinates. There is no intermediate replacement by an abstract matrix algebra.

Closing the two remaining marks with the grade-\(h\) identity tensor gives a selected genus-two sewing coefficient, equal to \(\operatorname{Tr}_{V_h}C_{h,k}\). Using the propagator as \(V_h\otimes V_h^\vee\) makes this an ordinary trace, with no extra sign from an independently reversed state leg.

## The canonical stress return

The Virasoro relations give

\[
\kappa:=B(\omega,\omega)=c/2=12n\ne0.
\tag{5}
\]

Hence the stress line has its canonical inverse-Gram tensor

\[
\mathfrak c_\omega=\frac{\omega\otimes\omega}{\kappa}.
\tag{6}
\]

This is precisely the summand of the weight-two coevaluation determined by the orthogonal projection onto \(\mathbb C\omega\). It is a well-defined complex projection, with no integral-preservation premise. Selecting this summand in (3) and taking the same two residues gives

\[
\begin{aligned}
S_h
&=\frac1\kappa
\operatorname*{Res}_{z=0}\operatorname*{Res}_{w=0}
zw\,P_hY(\omega,z)Y(\omega,w)P_h\\
&=\frac1\kappa L_0^2\big|_{V_h}
=\frac{h^2}{12n}I_{V_h}.
\end{aligned}
\tag{7}
\]

The ordinary, unshifted zero mode in (7) is essential: \(o(\omega)=L_0\). No square-bracket replacement by \(L_0-c/24\) is made. At the critical grade,

\[
\boxed{
S_n=\nu I_{V_n},\qquad
\nu=\frac n{12},\qquad
\operatorname{Tr}S_n=\frac{n\,d_n}{12}.
}
\tag{8}
\]

Thus the conjecture is exactly the integrality of the first closed return of this particular inverse-Gram stress source. Equation (8) does not make that trace a dimension or the trace of an idempotent.

## Finite nonseparating re-gluing

Let \(K\in\operatorname{End}(V_h)\) be any return obtained by the preceding source construction, or a finite linear combination of its coefficients. Take \(r\) copies of the open genus-one source. For \(\pi\in S_r\), sew the outgoing mark of copy \(i\) to the incoming mark of copy \(\pi(i)\), selecting grade \(h\) on every new seam. Denote the resulting contraction by \(\mathcal G_\pi(K)\).

For a cycle of length \(\ell\), the \(\ell\) genus-one pieces have a cyclic gluing graph. Its first Betti number is one, so the resulting connected component has genus \(\ell+1\). In a basis and dual basis of \(V_h\), the cyclic contraction is matrix multiplication followed by trace. Consequently

\[
\boxed{
\mathcal G_\pi(K)
=\prod_{\gamma\text{ a cycle of }\pi}
\operatorname{Tr}\bigl(K^{|\gamma|}\bigr).
}
\tag{9}
\]

The omitted external sewing monomial is the same for each permutation. Although the number of connected components changes, the sum of \(g-1\) over them is always \(r\). The construction can equivalently use independent copies of every local residue variable and take their residues before closing the external seams. All sums in (9) are finite.

Form the signed re-gluing combination

\[
\mathcal E_r(K)
=\frac1{r!}\sum_{\pi\in S_r}
\operatorname{sgn}(\pi)\mathcal G_\pi(K).
\tag{10}
\]

These signs are coefficients of a chosen linear combination of bosonic sewing sources; they do not introduce super parity into \(V\). The operator \(K^{\otimes r}\) commutes with the permutation action. Tracing it after the antisymmetrizer proves

\[
\boxed{
\mathcal E_r(K)=\operatorname{Tr}(\Lambda^rK),
\qquad
\sum_{r\ge0}t^r\mathcal E_r(K)=\det(I+tK).
}
\tag{11}
\]

In particular \(\mathcal E_r(K)=0\) for \(r>d_h\). Equations (9)–(11) are identities of actual selected sewing contractions across the indicated connected and disconnected surfaces. They need no permutation-orbifold existence theorem and make no arithmetic assertion merely from the factor \(1/r!\).

For the stress source, (7) specializes this identity to

\[
\boxed{
\mathcal E_r(S_h)
=\binom{d_h}{r}\left(\frac{h^2}{12n}\right)^r,
\qquad
\det(I+tS_n)=(1+\nu t)^{d_n}.
}
\tag{12}
\]

The first coefficient in the critical polynomial is the desired \(\nu d_n\). Its top coefficient is instead \(\nu^{d_n}\), because the top exterior power of \(V_n\) has dimension one.

## Integrality of the full operation fails on the nontrivial branch

Write

\[
a=\frac{12}{\gcd(12,n)},\qquad
b=\frac{n}{\gcd(12,n)},\qquad
\nu=b/a,\qquad \gcd(a,b)=1.
\tag{13}
\]

Assume \(d=d_n>0\). The following three assertions have different strengths.

* The first coefficient of \(\det(I+tS_n)\) is integral exactly when \(a\mid d\). This is Lin–Pei.
* Every coefficient of \(\det(I+tS_n)\) is integral exactly when \(a=1\), or equivalently \(12\mid n\).
* For a prime \(p\mid a\), the scalar operator \(S_n\) preserves no nonzero finite free lattice over a characteristic-zero DVR with \(v(p)>0\).

For the second assertion, the top coefficient in (12) is

\[
\boxed{[t^d]\det(I+tS_n)=\frac{b^d}{a^d},}
\tag{14}
\]

whose reduced denominator is exactly \(a^d\). Conversely, \(a=1\) makes all coefficients integral. For the third assertion, any matrix of the scalar operator in a lattice basis is \(\nu I\); its scalar has negative valuation. Equivalently, its determinant has valuation

\[
v_p(\det S_n)=d\bigl(v_p(n)-v_p(12)\bigr)<0,
\tag{15}
\]

where the valuation is normalized by \(v_p(p)=1\). The same sign holds after any finite extension of the coefficient field. Thus a change of state basis, lattice, or coefficient field cannot repair integral preservation of this selected return. No integral VOA model has been assumed in making this exclusion.

Here a lattice lies in a vector space over the DVR's fraction field, with the displayed scalar endomorphism \(\nu I\). The statement concerns that rational scalar return alone; it does not presume a descent of the other VOA products to this field.

This is a universal boundary. For every \(n\ge2\), the critical space is nonzero: the Virasoro identity

\[
L_nL_{-n}\mathbf1
=\frac c{12}(n^3-n)\mathbf1\ne0
\tag{16}
\]

shows that \(L_{-n}\mathbf1\in V_n\) is nonzero. Thus (14)–(15) apply to every eligible VOA with \(n\ge2\) and \(12\nmid n\). For \(n=1\), they apply whenever \(V_1\ne0\); if \(V_1=0\), the selected critical return is zero and the original divisibility is tautological.

Even if the conjecture holds, so that \(a\mid d\), the denominator \(a^d\) in (14) remains. Requiring an integral full characteristic polynomial or an integral state endomorphism is therefore an incorrect strengthening of the desired first-trace assertion. This failure comes from the canonical inverse-Gram handle, not from the averaging denominator in (10): the top exterior space is already one-dimensional.

## The retained non-vacuum OPE return

The preceding exclusion concerns the selected stress component. It does not delete the other summands of the actual weight-two sewing source. Since \(\kappa\ne0\), there is a canonical complex orthogonal decomposition

\[
V_2=\mathbb C\omega\perp W,
\qquad W=\omega^\perp\cap V_2.
\tag{17}
\]

Choose a basis \(r_\alpha\) of \(W\), with Gram matrix \(G_W\). The full operator (4) at weight two is exactly

\[
\boxed{
C_{h,2}=\alpha_h I+R_h,
\qquad
\alpha_h=\frac{h^2}{12n},
\qquad
R_h=\sum_{\alpha,\beta}(G_W^{-1})_{\alpha\beta}
o(r_\alpha)o(r_\beta)\big|_{V_h}.
}
\tag{18}
\]

The complement includes all states in (17), including any nonvacuum descendants; no primary-only replacement is made. The expression is independent of its chosen basis. Its entries and exterior traces need not be rational or integral for a general complex VOA.

Set \(e_k(R_h)=\operatorname{Tr}(\Lambda^kR_h)\), with \(e_0=1\), and put \(d=d_h\). The exact re-gluing polynomial is

\[
\boxed{
\det(I+tC_{h,2})
=\sum_{k=0}^{d}e_k(R_h)t^k(1+\alpha_ht)^{d-k}.
}
\tag{19}
\]

Indeed, factor \((1+\alpha_ht)I\) from \((1+\alpha_ht)I+tR_h\) formally and expand the remaining determinant. This proves (19) without diagonalizing \(R_h\). Coefficientwise,

\[
\boxed{
e_r(C_{h,2})
=\sum_{k=0}^{r}
\binom{d-k}{r-k}\alpha_h^{r-k}e_k(R_h).
}
\tag{20}
\]

At the critical grade the first relation is

\[
\operatorname{Tr}C_{n,2}
=\frac{n\,d_n}{12}+\operatorname{Tr}R_n.
\tag{21}
\]

Thus (19)–(21) retain the actual OPE quantities capable of canceling the stress denominator. The signed sewing identity supplies these terms; it does not declare either term in (21) integral. In particular, even an arithmetic theorem for a full coefficient would still require a comparison controlling the complementary return before it implied the target.

One can see the transition from automatic dimension integrality directly in the whole zero-mode handle series

\[
K_h(s)=\sum_{k\ge0}s^kC_{h,k}
=I+sC_{h,1}+s^2C_{h,2}+\cdots.
\tag{22}
\]

At \(s=0\), (11) is simply \((1+t)^d\). At the first two sewing orders, the same actual re-gluing gives

\[
\begin{aligned}
[s]\det(I+tK_h(s))
&=t(1+t)^{d-1}\operatorname{Tr}C_{h,1},\\
[s^2]\det(I+tK_h(s))
&=t(1+t)^{d-1}\operatorname{Tr}C_{h,2}
+t^2(1+t)^{d-2}e_2(C_{h,1}).
\end{aligned}
\tag{23}
\]

The last summand is omitted if \(d<2\), and both positive sewing coefficients vanish if \(d=0\). This follows by expanding the determinant of \(I+\frac{t}{1+t}(sC_{h,1}+s^2C_{h,2}+\cdots)\). Equation (23) exhibits the first current return, the full weight-two return, and their second exterior contraction in the same source. Their coefficients are OPE contractions, rather than dimensions of permutation-isotypic state spaces.

## Scope of the arithmetic distinction

The [earlier sewing determinant note](sewing-critical-determinant.md) excludes extracting an oriented volume tensor from closed scalar contractions. The [cyclic sewing calculation](sewing-symmetry-prime.md) identifies fixed diagonal terms. The present construction instead gives a finite nonseparating operation with two actual mode residues and proves that an integral full operation is universally too strong, while its first trace is precisely the unresolved arithmetic claim.

There is also a source distinction from the [annular Wightman return](annular-wightman-trace.md). That construction obtains integral minor formulas from supplied integral field labels and a pairing; it does not insert an inverse Gram matrix. The source (6) explicitly does. Multiplying (6) by \(\kappa\) replaces it by \(\omega\otimes\omega\) and replaces (7) by the ordinary word return \(h^2I\). Its integral scalar action is immediate, but recovering (8) requires division by the actual factor \(\kappa=12n\). An integral determinant for the unnormalized word source therefore cannot be identified with the selected inverse-Gram determinant.

All formulas here use fixed local coordinates and specified source projections. A complete mapping-class comparison transports that data and can mix it with other sewing terms; its existence is not a claim that the selected stress return is separately invariant. The operation-level result does not exclude such a comparison. It shows that it must retain enough of the full OPE source, such as the return (18), or a relative correction to prove a first-trace cancellation. It cannot proceed by asserting an integral full power operation on the canonical stress handle itself.

No unitarity, TMF lift, or good integral model enters the derivation. The universal Lin–Pei statement remains unresolved.
