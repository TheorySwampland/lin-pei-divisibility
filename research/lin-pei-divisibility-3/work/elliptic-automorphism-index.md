# A finite elliptic index retaining the critical energy

The actual critical state lattice gives a finite principal-part complex whose energy-marked determinant is \(\lambda^{nD}\), where \(D=\dim V_n\). Its characters at the order-three and order-four elliptic stabilizers are exactly \(\zeta_3^{nD}\) and \(i^{nD}\). Thus this index retains the arithmetic information lost by the ordinary holomorphic coinvariant Hodge line.

Ordinary index integrality does not force those characters to be trivial. The finite construction below also shows exactly how cylinder energy transfers the mark to the vacuum contact, and why a complete residue pairing cancels the known tangent cost without repairing a nonperfect physical pairing. No holomorphic source comparison trivializing the marked determinant has been constructed. The derivations have not received an independent proof review.

## Actual finite coefficient complex

Use the integral coordinate-equivariant state sheaf from the accepted [conformal seed](conformal-dvr-seed.md). Let \(\pi:E\to B\) be a smooth elliptic family with zero section \(P\), let \(\lambda=\pi_*\omega_{E/B}\), and use translation coordinates to trivialize the state sheaf along each elliptic fiber. Its critical associated grade over the base is

\[
\mathcal Q_n=\lambda^{-n}\otimes_R S_n.
\tag{1}
\]

This is the actual associated grade, not an assumption that a finite weight truncation is stable under the full VOA connection. Positive coordinate changes are triangular in the conformal filtration, so (1) retains the induced determinant and stabilizer character.

For any \(N\ge1\), put

\[
\mathcal P_N=\pi_*\bigl(\mathcal O_E(NP)/\mathcal O_E\bigr),
\qquad
\mathscr C_N(Q)=
\left[
Q\otimes\pi_*\mathcal O_E(NP)
\longrightarrow Q\otimes\mathcal P_N
\right],
\tag{2}
\]

in cohomological degrees zero and one. Both displayed bundles have rank \(N\operatorname{rank}Q\). The map is the actual principal-part map. Since \(R^1\pi_*\mathcal O_E(NP)=0\), the ordinary divisor sequence identifies (2) with
\(Q\otimes^{\mathbf L}R\pi_*\mathcal O_E\). Consequently,

\[
\boxed{
H^0\mathscr C_N(Q)=Q,\qquad
H^1\mathscr C_N(Q)=Q\otimes\lambda^{-1},
\qquad
\det\mathscr C_N(Q)=\lambda^{\operatorname{rank}Q}.
}
\tag{3}
\]

This is the finite elliptic principal-part complex constructed on the parallel arithmetic branch. The determinant convention is \(\det H^0\otimes(\det H^1)^{-1}\). In particular, it does not depend on the chosen pole cutoff \(N\).

If \(\eta\) is an invariant differential, the connecting map is represented by

\[
p\longmapsto\operatorname{Res}_P(p\eta).
\tag{4}
\]

The residue is an integral map of the algebraic coefficient lattice and its literal dual. No invariant Gram inverse occurs in (2)–(4).

## The original vacuum contact supplies the mark

The actual two-point sphere source from [the vacuum homotopy](holomorphic-vacuum-nullhomotopy.md) is

\[
c_n=\sum_{a=1}^D\varphi_a\otimes u_a,\qquad
c_0=\varphi_0\otimes\mathbf1,\qquad
h_n=\sum_a t^{-1}u_a\otimes\varphi_a\otimes\mathbf1,
\]

where \(u_a\) is an \(R\)-basis of \(S_n\), \(\varphi_a\) is its literal dual, and

\[
dh_n=c_n-Dc_0.
\tag{5}
\]

Under the physical invariant form, \(\varphi_a\) is the original dual state in \(S_n^\#\). Formula (5) does not replace that dual by a chosen perfect physical lattice.

There is a concrete elliptic obstruction to simply transplanting this sphere primitive. With \(\eta/dt|_P=1\),

\[
\operatorname{Res}_P(t^{-1}\eta)=1.
\tag{6}
\]

Thus \(t^{-1}\) has no lift to a global elliptic meromorphic function with its only pole at \(P\). Componentwise, (4) applied to the displayed principal parts of \(h_n\) gives precisely \(c_n\); ordinary evaluation gives \(D\), and marking the creation energy gives \(nD\). The higher-principal-part corrections with zero residue do not remove this marked obstruction. A further VOA current relation is needed.

The corresponding finite relative geometric class is

\[
\mathscr R_n=
\mathscr C_N(\mathcal Q_n)-D\,\mathscr C_N(\mathcal O_B),
\tag{7}
\]

retaining both terms of the contact in (5). Its unmarked determinant is trivial by (3). To retain the ordinary energy, weight the first summand by \(n\) and the reference vacuum by zero. This gives the actual finite marked class

\[
\mathscr K_n^{\mathrm{ord}}=n\,\mathscr C_N(\mathcal Q_n),
\qquad
\boxed{\det\mathscr K_n^{\mathrm{ord}}=\lambda^{nD}.}
\tag{8}
\]

Here multiplication by \(n\) is the integral grading weight in the determinant construction. It does not tensor-stabilize the VOA or change its central charge.

## Cylinder energy keeps a vacuum contribution

On the contact (7), cylinder energy \(L_0-n\) has weight zero on the critical grade and weight \(-n\) on the vacuum. Therefore the cylinder-marked class is

\[
\mathscr K_n^{\mathrm{cyl}}
=0\cdot\mathscr C_N(\mathcal Q_n)
-D(-n)\mathscr C_N(\mathcal O_B)
=nD\,\mathscr C_N(\mathcal O_B).
\tag{9}
\]

Its determinant is again

\[
\boxed{\det\mathscr K_n^{\mathrm{cyl}}=\lambda^{nD}.}
\tag{10}
\]

Thus cylinder normalization transfers the mark to the retained vacuum contact. It does not erase it. Equations (8) and (9) need not be the same equivariant \(K\)-class, although their determinant lines coincide.

This is consistent with [the marked Euler calculation](euler-marked-source.md): ordinary and cylinder energy have the same inner derivation, but their physical state observations differ by the central vacuum mark. In the geometric relative index, the central shift cancels only because the coefficient ranks of the two terms in (7) are both \(D\). Removing the reference-vacuum term before making that comparison would incorrectly turn (9) into zero.

## Elliptic fixed point calculation

Work first on the characteristic-zero fiber. Let \(g\) be an elliptic automorphism fixing the origin and satisfying \(g^*\eta=\chi\eta\), with

\[
\chi=\zeta_3 \quad\text{at }j=0,
\qquad
\chi=i \quad\text{at }j=1728.
\]

The tangent ages are \(1/3\) and \(1/4\), respectively. On the critical coefficient bundle, \(g\) acts by \(\chi^{-n}\). By (3), its two cohomology characters are

\[
H^0:\ D\chi^{-n},\qquad
H^1:\ D\chi^{-(n+1)}.
\]

Therefore

\[
\boxed{
L_g^{\mathrm{ord}}=nD\chi^{-n}(1-\chi^{-1}),
\qquad
L_g^{\mathrm{cyl}}=nD(1-\chi^{-1}).
}
\tag{11}
\]

The difference
\[
nD(\chi^{-n}-1)(1-\chi^{-1})
\]
retains the change of the critical and vacuum fibers; it must not be dropped as a supposedly invisible scalar shift.

The fixed-point formula yields the same values. There are

\[
r_\chi=(1-\chi)(1-\chi^{-1})
=\begin{cases}3,&\chi=\zeta_3,\\2,&\chi=i,\end{cases}
\]

fixed points, all with tangent eigenvalue \(\chi\). Each contributes
\(nD\chi^{-n}/(1-\chi)\) in the ordinary normalization. Thus
\[
\frac{r_\chi nD\chi^{-n}}{1-\chi}
=nD\chi^{-n}(1-\chi^{-1}).
\]
This is the curve specialization of [Atiyah–Bott's holomorphic Lefschetz formula](https://projecteuclid.org/journals/bulletin-of-the-american-mathematical-society/volume-72/issue-2/A-Lefschetz-fixed-point-formula-for-elliptic-differential-operators/bams/1183527784.pdf).

The equivariant determinants, unlike the supertraces, are identical:

\[
\boxed{
\det(g\mid\mathscr K_n^{\mathrm{ord}})
=\det(g\mid\mathscr K_n^{\mathrm{cyl}})
=\chi^{nD}.
}
\tag{12}
\]

Triviality at these two stabilizers is exactly \(3\mid nD\) and \(4\mid nD\). The central vacuum conformal-block line has exponent \(12n\), so its stabilizer character is already trivial. Replacing (8) by that ordinary Hodge line loses \(D\).

## Why index integrality is insufficient

The supertraces in (11) are cyclotomic integers for every nonnegative integer \(D\). Integrality of a finite equivariant index therefore places no new congruence on \(D\).

At the relevant residue primes, \(1-\zeta_3\) and \(1-i\) are nonunits. The exact normalizations that would extract the desired linear fractions are

\[
\boxed{
\frac{L_{\zeta_3}^{\mathrm{ord}}}{(1-\zeta_3)^3}
=\zeta_3^{\,1-n}\frac{nD}{3},
\qquad
\frac{L_i^{\mathrm{ord}}}{(1-i)^5}
=-i^{\,1-n}\frac{nD}{4}.
}
\tag{13}
\]

Indeed, \((1-\zeta_3)^2=-3\zeta_3\) and \((1-i)^4=-4\). These are useful exact targets for a future derived localization construction. They are not ordinary integral indices supplied by (2), and no additional normal complex producing the divisions in (13) has been constructed. Inferring their integrality from the generic-fiber localization formula would invert precisely the factors being sought.

Likewise, a finite perfect complex may have a nontrivial determinant character (12). Perfectness or local freeness does not imply descent of its determinant to the coarse moduli space. The required additional statement is coarse descent, or an actual equivariant trivialization, of the marked determinant (8).

## Residue transport and the nonperfect physical pairing

The [local duality calculation](elliptic-local-duality.md) does supply a positive normalization result relevant to the source comparison. For the original attachment parameter
\[
q=aY,\qquad a=2u^3,\qquad v_3(a)=\frac34,
\]
one has

\[
\boxed{
\sum_{j=0}^{N}q^j\otimes q^{-j-1}\,dq
\longmapsto
\sum_{j=0}^{N}Y^j\otimes Y^{-j-1}\,dY,
\qquad
\frac{dq_2}{q_2-q_1}=\frac{dY_2}{Y_2-Y_1}.
}
\tag{14}
\]

The full residue-dual pair cancels the tangent powers \(a^j\) and \(a^{-j}\). This is a genuine integral equality for the completed paired jet, not an assertion that the two unpaired coordinate lattices agree. The map \(R[[q]]\to R[[Y]]\), \(q\mapsto aY\), is not finite flat when \(a\) is a nonunit; it cannot be given a finite-extension codifferent by fiat.

The local calculation separately constructs the actual finite flat quotient at the merged ramification cluster and its different of special-fiber exponent six. Its trace-dual residue map handles that wild geometry. It does not supply a perfect invariant form on \(S_n\).

If the physical map \(S_n\to S_n^\vee\) is substituted for the literal duality used in (14), its cone remains. At the finite elliptic level, that cone is tensored with the same two-term geometric complex and can contribute in both cohomological degrees. Neither the tangent cancellation nor the generic-fiber Lefschetz formula permits deleting this torsion.

## The missing holomorphic comparison

The construction now has three explicit pieces: the finite geometric index (2), the original integral sphere primitive (5), and the coordinate-exact residue kernel (14). It retains the critical rank, its energy, the vacuum shift, the stabilizer ages, and the physical dual defect.

What is still absent is a source-compatible map from the completed holomorphic vacuum complex to this marked index whose determinant trivialization survives the residual torsion. The accepted integral Tate-jet trace evaluates ordinary \(S\)-insertions; it does not automatically extend to the distinguished dual insertion represented by \(c_n\) after the complete weight-two observation. The nonzero residue (6) identifies the first geometric contact such an extension must carry.

A successful comparison could prove triviality of (12), or realize the normalized quantities (13) as genuine integral derived indices. Neither follows from the rank-one holomorphic Hodge line, the ordinary finite index, or the cancellation of coordinate tangent factors alone. The universal proposition remains unresolved.
