# The determinant line and the missing orientation

The critical graded space defines a line bundle on the moduli stack of elliptic curves whose triviality is exactly Lin–Pei divisibility. Two concrete obstructions prevent the standard VOA bundle construction from trivializing it: the invariant form is line-valued, and the flat VOA connection does not preserve any finite nonvacuum truncation. The usual bundle on the modular curve doubles the relevant weight and therefore cannot detect the final dyadic bit without an additional orientation.

These are general deductions for the specified strongly rational holomorphic complex class; no unitary structure is used. A canonical orientation has not been constructed, and the proposition remains unresolved.

## The critical determinant

Write \(\mathcal M=\mathcal M_{1,1,\mathbb C}\), let \(\lambda\) be its Hodge line, and let \(p:\mathcal M\to\mathbb A^1\) be the \(j\)-map. Fulton–Olsson, [Theorem 1.1](https://msp.org/ant/2010/4-1/ant-v4-n1-p04-p.pdf), gives

\[
\operatorname{Pic}(\mathcal M)=\mathbb Z/12,
\qquad [\lambda]=1.
\tag{1}
\]

The discriminant supplies the canonical nonvanishing section of \(\lambda^{12}\) on this open stack.

Consider the VOA coordinate bundle on the universal elliptic curve, restricted to its zero section. Its filtration by conformal weight is preserved by changes of formal coordinate. On the associated graded, the positive-coordinate subgroup acts trivially and a linear coordinate change \(z\mapsto az\) acts by \(a^{L_0}\). In the standard uniformization, \(z\mapsto z/(c\tau+d)\). Thus, with the convention that sections of \(\lambda^r\) have automorphy factor \((c\tau+d)^r\),

\[
\mathcal E_m=\operatorname{gr}_m\mathcal V
\cong\lambda^{-m}\otimes_{\mathbb C}V_m.
\tag{2}
\]

Set \(D=\dim V_n\). The relative determinant of successive truncations is

\[
\boxed{
\mathcal L_n
=\det(\mathcal V_{\le n})\otimes\det(\mathcal V_{\le n-1})^{-1}
=\det\mathcal E_n
\cong\lambda^{-nD}.
}
\tag{3}
\]

Indeed, positive Virasoro modes are strictly triangular in the conformal filtration, so their exponentials have determinant one. Only the diagonal scaling contributes.

Equation (1) gives the exact equivalence

\[
\boxed{
\mathcal L_n\cong\mathcal O_{\mathcal M}
\quad\Longleftrightarrow\quad
\mathcal L_n\text{ descends to }\mathbb A^1
\quad\Longleftrightarrow\quad
12\mid nD.
}
\tag{4}
\]

The middle equivalence also follows from the inertia criterion for descent in characteristic zero and \(\operatorname{Pic}(\mathbb A^1)=0\). Concretely, an automorphism of the elliptic curve acting on the invariant differential by \(\zeta\) acts on the determinant by \(\zeta^{-nD}\). The stabilizers of orders four and six at \(j=1728\) and \(j=0\) therefore recover the factor four and the factor three.

This locates a possible general mechanism: prove coarse descent of this specific determinant, rather than integral descent of all state bundles or all Fourier coefficients. Coordinate descent to the stack itself already exists and does not prove coarse descent.

## Why the invariant form does not orient the line

The invariant bilinear form on \(V_n\) induces

\[
B_n:\mathcal E_n\otimes\mathcal E_n\longrightarrow\lambda^{-2n},
\tag{5}
\]

not a pairing to \(\mathcal O_{\mathcal M}\). In a local coordinate, both inputs scale by \(a^n\), so the value has weight \(2n\). Taking determinants gives

\[
(\det\mathcal E_n)^2\cong\lambda^{-2nD},
\tag{6}
\]

which is already the square of (3). It supplies neither triviality of \(\mathcal L_n\) nor triviality of its square.

The distinction is not repaired by self-contragredience. The invariant-form adjunction exchanges \(L_m\) with \(L_{-m}\). Consequently the module identification with the contragredient is not an identification of the positive-coordinate representation with its ordinary linear dual. Treating it as such would erase exactly the twist in (5).

The holomorphic vacuum conformal-block line has Hodge weight \(c/2=12n\). Its open-stack trivialization by \(\Delta^n\) concerns \(\lambda^{12n}\), not \(\lambda^{nD}\); no determinant identity relating these two powers has been obtained.

## The doubled bundle and its residual sign

There is a different natural construction using coordinates on the modular curve itself. Barake–Chuchman–Franc–Mason–Nasserden, [arXiv:2601.10686v1, §§3.1–3.2 and 7.3](https://arxiv.org/html/2601.10686v1), gives its coordinate cocycle and its splitting:

\[
K(\gamma,\tau)
=\exp\!\left(-c(c\tau+d)L_1\right)(c\tau+d)^{-2L_0},
\qquad
P=\exp\!\left(-\frac{2\pi i}{12}E_2L_1\right).
\tag{7}
\]

The factor two comes from the derivative of the base coordinate,
\(d(\gamma\tau)/d\tau=(c\tau+d)^{-2}\). It is not the derivative of the elliptic fiber coordinate used in (2). The relative determinant in this construction is

\[
\mathcal L_n^{\otimes2}=\lambda^{-2nD}.
\tag{8}
\]

The splitting \(P\) is triangular with diagonal one on every finite truncation. Its determinant is one, so this explicit splitting does not trivialize (8). Even if triviality of (8) were established by some additional argument, it would give only \(6\mid nD\).

Under that additional square-triviality hypothesis, the remaining possibilities are

\[
\mathcal L_n\cong\mathcal O_{\mathcal M}
\quad\text{or}\quad
\mathcal L_n\cong\lambda^6.
\tag{9}
\]

The second line is the exact residual \(\mu_2\) obstruction. Its inertia character at \(j=1728\) sends the order-four generator to \(i^6=-1\), while its square is trivial. Thus a successful refinement must retain this sign. An unoriented symmetric line with a chosen square trivialization cannot distinguish the two alternatives in (9).

There is also an algebraic limitation on a mode-algebra shortcut:

\[
\operatorname{End}(\mathcal E\otimes\mathcal T)
\cong\operatorname{End}(\mathcal E)
\tag{10}
\]

for every line bundle \(\mathcal T\), compatibly with composition, identity, and ordinary trace. Hence strong identities in an endomorphism or mode-transition algebra do not, by themselves, recover the determinant line of its module. Already the rank-one alternatives \(\mathcal O\) and \(\lambda^6\) have identical endomorphism algebras, identities, traces, and square-trivialization type. For even module rank this particular twist need not change the determinant; the rank-one example establishes the general loss of orientation data, not a countermodel inside the VOA class.

## Why flatness does not trivialize the critical determinant

The modular-curve VOA bundle carries the connection

\[
\nabla=d+L_{-1}\,d\tau
\tag{11}
\]

([Barake et al., §4](https://arxiv.org/html/2601.10686v1#S4)). It raises the conformal filtration, so it induces no connection on \(\mathcal E_n\) by ordinary restriction or quotient.

More sharply, a connection-stable subbundle locally generated by sections of uniformly bounded conformal degree is contained in the vacuum line. To prove this, take a local frame with maximal degree \(N>0\). In \(\nabla f\), the degree-\(N+1\) term is \(L_{-1}f_N\,d\tau\). Stability forces it to vanish.

For a CFT-type VOA, \(L_{-1}\) is injective in positive degree. Indeed, \(L_{-1}v=0\) makes \(Y(v,z)\) constant by translation covariance. Locality then makes this constant operator commute with every field, including \(L_0\). Since its conformal degree is the positive weight of \(v\), it must be zero, and creation gives \(v=0\). Therefore \(f_N=0\), contradicting the choice of \(N\). Repeating the argument leaves only degree zero.

Thus the trace-zero nilpotence of \(L_{-1}\) on a *putative* finite truncation cannot be used to manufacture a flat determinant: the truncation is not connection-stable. Independently, flatness of a line bundle would not imply trivial monodromy. The nontrivial torsion line \(\lambda^6\) is itself an example of that distinction.

## Remaining mechanism

The determinant route isolates the missing datum as a canonical orientation at order-four elliptic inertia, after any square-level argument. The natural invariant form, the explicit \(E_2/L_1\) splitting, and the mode-algebra identity do not supply that orientation. A new VOA construction must produce either a nonvanishing section of (3), a coarse-descent datum for it, or a sign-sensitive refinement of a specific sewing operation. None of these has been established here.
