# The selected cubic and the relative Zhu index lattice

Holomorphicity makes the ordinary Zhu algebra equal to \(\mathbb C\), but this reduction annihilates the actual trace state whose cubic is being studied. A higher Zhu algebra retains the relevant scalar and has a canonical integral Chern-character lattice. The selected cubic determines an explicit class modulo that lattice.

There is also an unconditional finite perfect complex with an endomorphism whose Hattori–Stallings trace is the cubic. This does not make the cubic an Euler index: the endomorphism is scalar multiplication by a generally nonintegral rational number. The distinction identifies a precise missing condition for a homological proof. The Lin–Pei proposition remains unresolved.

## Ordinary Zhu reduction annihilates the source

Let \(V\) be a target VOA, \(c=24n\), and use

\[
D=\dim V_n,\qquad
S=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},\qquad
\beta=D-24S.
\]

The complete trace state and its Hodge correction are

\[
\tau_n=\frac D{12}\omega,\qquad
\widehat\tau_n=\tau_n-2S\omega=\frac{\beta}{12}\omega.
\tag{1}
\]

The [finite triangle comparison](triangle-sewing.md) proves

\[
\mathcal I_n
=\frac n2B_V(\widehat\tau_n,(\widehat\tau_n)_1\widehat\tau_n)
=\frac{n^2\beta^3}{144}.
\tag{2}
\]

Rationality makes \(A_0(V)\) finite-dimensional semisimple. Holomorphicity leaves only the vacuum top \(V_0=\mathbb C\mathbf1\) as a simple module, so

\[
A_0(V)\cong\operatorname{End}(V_0)=\mathbb C.
\]

The action of the class of \(\omega\) is \(L_0|_{V_0}=0\). Thus

\[
\boxed{[\omega]_{A_0}=0,\qquad [\widehat\tau_n]_{A_0}=0.}
\tag{3}
\]

These Zhu-algebra facts follow from the simple-module correspondence and semisimplicity in [Dong–Li–Mason, *Vertex operator algebras and associative algebras*](https://arxiv.org/html/q-alg/9612010v1).

Nevertheless the actual VOA cubic has

\[
B_V(\omega,\omega_1\omega)=24n\ne0.
\tag{4}
\]

Therefore no trilinear form on \(A_0(V)\), or on \(HH_0(A_0(V))\), pulls back to the actual Griess cubic on weight-two states. For the selected state, the same obstruction applies whenever \(\beta\ne0\), since its unscaled cubic is \(n\beta^3/72\). When \(\beta=0\), the target already holds because \(D=24S\).

There is a precise chain-level version. Suppose a degree-zero cycle \(w\) representing \(\omega\) is a boundary \(w=dh\) in a complex \(C^\bullet\). Any degree-zero closed trilinear functional \(F:(C^\bullet)^{\otimes3}\to\mathbb C\) satisfies

\[
F(w,w,w)
=F\bigl(d(h\otimes w\otimes w)\bigr)=0.
\tag{5}
\]

It cannot have value (4). Thus replacing the source by its ordinary nodal Zhu class, and then applying a closed trilinear homological pairing, loses the cubic even if higher homology vanishing were separately available. A more elaborate derived or anomalous functional must retain the relevant primitive and its boundary correction; (5) is not a claim about every possible higher cyclic construction.

This issue is distinct from the hypotheses needed to compare higher chiral homology with ordinary Hochschild homology. For example, [van Ekeren–Heluani, Theorem 15.2](https://arxiv.org/html/1804.00017v3#S15) states its first-homology comparison under a specified arc-space condition. No strengthening of that theorem is assumed here.

## The cylinder shift changes the retained scalar

The ordinary Zhu statement (3) uses the original grading. If one instead inserts the literal cylinder-shifted vector

\[
\omega_{\mathrm{cyl}}=\omega-n\mathbf1,
\]

then its ordinary Zhu class is \(-n\mathbf1\). Accordingly,

\[
\boxed{
\left[\frac{\beta}{12}\omega_{\mathrm{cyl}}\right]_{A_0}
=-\frac{n\beta}{12}\mathbf1.
}
\tag{6}
\]

The source no longer vanishes, but the coefficient in (6) belongs to the canonical unit lattice \(\mathbb Z\mathbf1\) precisely when

\[
12\mid n\beta
\quad\Longleftrightarrow\quad
12\mid nD.
\tag{7}
\]

Thus the cylinder shift does not supply an automatic integral index. It moves the question into the scalar coefficient of the unit. In particular, the original Griess product and pairing cannot be silently replaced by multiplication and trace in \(A_0=\mathbb C\); their normalizations and the vacuum correction are part of the comparison.

## A canonical relative Chern-character lattice

Fix \(N\ge n\), and omit zero homogeneous spaces. The higher-Zhu module correspondence, rationality, and holomorphicity give the split semisimple algebra

\[
A_N(V)\cong
\bigoplus_{\substack{0\le r\le N\\d_r>0}}
\operatorname{End}_{\mathbb C}(V_r),
\qquad d_r=\dim V_r.
\tag{8}
\]

The natural map \(A_N(V)\to A_0(V)\) is projection onto the vacuum block. Under (8),

\[
[\omega]_{A_N}=(rI_{V_r})_r,\qquad
[\widehat\tau_n]_{A_N}
=\left(\frac{r\beta}{12}I_{V_r}\right)_r.
\tag{9}
\]

This retains the actual energy labels that ordinary Zhu reduction forgets.

For each nonzero grade \(r\), let \(P_r\) be the simple projective \(A_N(V)\)-module corresponding to \(V_r\). Define \(\epsilon_r\in HH_0(A_N(V))\) as the class of a rank-one idempotent in its matrix block. This class is independent of the chosen matrix unit, because the block matrix trace induces the isomorphism \(HH_0(\operatorname{End}V_r)\cong\mathbb C\). In particular,

\[
[I_{V_r}]=d_r\epsilon_r,\qquad
\operatorname{ch}([P_r])=\epsilon_r.
\tag{10}
\]

Define the relative groups here by the kernels of the vacuum projections. Their exact Chern-character lattice is

\[
\boxed{
K_0(A_N,A_0)=\bigoplus_{\substack{1\le r\le N\\d_r>0}}\mathbb Z[P_r],
\qquad
\operatorname{ch}K_0(A_N,A_0)
=\bigoplus_{\substack{1\le r\le N\\d_r>0}}\mathbb Z\epsilon_r
\subset
\bigoplus_{\substack{1\le r\le N\\d_r>0}}\mathbb C\epsilon_r.
}
\tag{11}
\]

This lattice uses only projective-module classes. It is not obtained by choosing an integral VOA order or a perfect invariant Gram lattice.

Assume \(D>0\), so the critical block exists. The selected cubic defines the relative class

\[
\boxed{
\Theta_n=\frac{n^2\beta^3}{144}\epsilon_n
\in HH_0(A_N,A_0).
}
\tag{12}
\]

Its obstruction modulo the integral Chern-character lattice is the explicit torsion class

\[
[\Theta_n]\in
\mathbb Q\epsilon_n/\mathbb Z\epsilon_n,
\qquad
\boxed{
\operatorname{ord}[\Theta_n]
=\frac{144}{\gcd(144,n^2\beta^3)}.
}
\tag{13}
\]

The zero class has order one. In particular,

\[
\Theta_n\in\operatorname{ch}K_0(A_N,A_0)
\quad\Longleftrightarrow\quad
\mathcal I_n\in\mathbb Z
\quad\Longleftrightarrow\quad
12\mid nD.
\tag{14}
\]

The first equivalence is the exact lattice calculation (11); the last is the valuation calculation in [the genus-three note](genus-three-arithmetic.md). If \(D=0\), the target is automatic and \(\beta=-24S\) makes \(\mathcal I_n=-96n^2S^3\) an integer. No nonexistent critical block is used in that case.

## A perfect-complex trace is already available

For \(D>0\), put \(\lambda=n\beta/12\). Let \(P_\beta^\bullet\) be the finite perfect complex consisting of \(\beta\) copies of \(P_n\) in degree zero if \(\beta\ge0\), or \(-\beta\) copies in degree one if \(\beta<0\), with zero differential. Give every copy the \(A_N\)-linear scalar endomorphism

\[
u=\lambda^2I.
\]

The Hattori–Stallings supertrace is exactly

\[
\boxed{
\operatorname{tr}_{\mathrm{HS}}(u|P_\beta^\bullet)
=\beta\lambda^2\epsilon_n
=\Theta_n.
}
\tag{15}
\]

Thus a finite perfect complex with an endomorphism trace equal to the selected cubic exists without proving Lin–Pei. The endomorphism trace of a perfect complex is generally complex-valued. It need not lie in the Chern-character lattice. Already a scalar endomorphism of the one-dimensional \(\mathbb C\)-module can have any complex trace.

By contrast, the Euler index is the trace of the identity:

\[
\operatorname{tr}_{\mathrm{HS}}(I|P_\beta^\bullet)
=\beta\epsilon_n
=\operatorname{ch}([P_\beta^\bullet]).
\tag{16}
\]

Replacing (15) by (16) would discard the entire factor \(\lambda^2\). Semisimplicity, finite-dimensionality, or the vanishing of positive ordinary Hochschild homology does not perform that replacement.

## The exact condition needed from a chiral index construction

A successful index proof along this route must construct an actual relative perfect complex \(Q_n^\bullet\), or an actual relative \(K_0\) class, whose **Euler Chern character** is \(\Theta_n\), with the equality obtained from the complete VOA source. Equivalently, it must show that the cyclic class calculated from the corrected cubic lies in the specific lattice (11), rather than merely in its complex span.

There are two concrete requirements. The construction must retain the positive-energy relative information annihilated by \(A_N\to A_0\), including the vacuum shift when cylinder coordinates are used. It must also turn the scalar endomorphism trace (15) into an Euler class or another demonstrably integral character; a perfect complex carrying that endomorphism is already available and is not the missing advance.

The non-descent calculation (3)–(5) and the exact lattice obstruction (11)–(15) are complete within their stated scope. They identify the selected source and the necessary integral class without assuming a perfect seed order. No construction establishing that class for every target VOA is supplied here.
