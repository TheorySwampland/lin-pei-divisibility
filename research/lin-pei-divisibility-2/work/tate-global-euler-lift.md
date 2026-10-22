# A global Euler lift on the Tate curve

Status: an integral global regular-current Ward normalizer on the proper formal Tate curve with its identity marked. The calculation includes the complete nonprimary Virasoro action, the regular node lattice, and the vacuum insertion. No divided connection or cyclic norm conclusion is asserted. Written 2026-10-23.

## The curve and the Euler lift

Let \(R\) be an accepted DVR base, let \(M\) be its coordinate-stable VOA model, and put \(A=R[[Q]]\). Use the proper formal one-gon Tate curve over \(A\), with identity section \(e\). Its annular presentation has multiplicative coordinate \(z\) and deck transformation \(z\mapsto Qz\); its node has coordinates \(zw=Q\). The construction of the proper flat formal curve and its algebraization over the integers is recalled in [Conrad, §2.5](https://math.stanford.edu/~conrad/papers/kmpaper.pdf).

Set \(D=Q\partial_Q\), with \(z\) held fixed on the multiplicative chart, and define

\[
Z(z,Q)=\frac{z}{z-1}
-\sum_{s\geq1}\frac{Q^s}{1-Q^s}(z^s-z^{-s}).
\tag{1}
\]

Its quasiperiod is

\[
Z(Qz,Q)=Z(z,Q)-1.
\tag{2}
\]

For a formal derivation of (2), use

\[
\Theta(z,Q)
=(1-z)\prod_{m\geq1}(1-Q^mz)(1-Q^mz^{-1}),
\qquad
Z=z\partial_z\log\Theta.
\]

Index shifting gives \(\Theta(Qz,Q)=-z^{-1}\Theta(z,Q)\), hence (2). This is an identity on the annular charts; it does not rely on an unrestricted substitution \(z\mapsto Qz\) into the Laurent expansion (1).

Write \(\mathcal F=zZ\). The vector field

\[
\widetilde D=D-\mathcal F\,\partial_z
=D-Zz\partial_z
\tag{3}
\]

is deck-equivariant. Indeed, differentiating the deck map in the base direction contributes \(z'\partial_{z'}\), with \(z'=Qz\), while (2) supplies exactly the compensating change of \(Z\). Its only pole on the quotient is at \(e\).

The node coefficient is regular. In \(zw=Q\),

\[
Z_B
=\sum_{s\geq1}\frac{w^s-z^s}{1-(zw)^s}
\in R[[z,w]].
\tag{4}
\]

For the larger \(Q\)-adic formal node open, use the equivalent expression

\[
Z_B=
\frac{w}{1-w}-\frac{z}{1-z}
+\sum_{s\geq1}\frac{Q^s}{1-Q^s}(w^s-z^s).
\tag{5}
\]

Thus it is regular in the \(Q\)-adic completion of

\[
A[z,w,(1-z)^{-1},(1-w)^{-1}]/(zw-Q).
\]

The excluded divisors represent the identity on the two annular charts. Put

\[
\delta=z\partial_z-w\partial_w,\qquad D_0=w\partial_w.
\]

Then (3) is

\[
\widetilde D=D_0-Z_B\delta
\tag{6}
\]

on the node. It is regular there and satisfies \(\widetilde D(Q)=Q\).

## The full state and current derivative

A coefficient-only Lie derivative would omit the transformation of VOA states. Let \(x\) be an ordinary local coordinate, and write \(F(x,Q)\) for the coefficient \(\mathcal F\) in that chart. In particular, at the marked identity use \(x=u=z-1\), so

\[
F(u,Q)=(1+u)Z(1+u,Q).
\tag{7}
\]

Use Hasse derivatives \(F^{[j]}=\partial_x^jF/j!\), interpreted by their integral binomial coefficients on Laurent monomials. Define operators on state-valued functions and currents respectively by

\[
K_r
=D-F\partial_x+F'(L_0-r)
+\sum_{j\geq2}F^{[j]}L_{j-1},
\qquad r=0,1.
\tag{8}
\]

For \(a\in M_h\),

\[
\begin{aligned}
K_1(a f)
={}&a\bigl(Df-Ff'+(h-1)F'f\bigr)\\
&+\sum_{j\geq2}fF^{[j]}L_{j-1}a.
\end{aligned}
\tag{9}
\]

The sum is finite on each state because positive Virasoro modes lower conformal weight. All coefficients are integral. In particular, no inverse of \(2\) or \(3\) is introduced by writing a Hasse derivative.

Let \(T=L_{-1}\). The current relation is preserved exactly:

\[
K_1(T+\partial_x)=(T+\partial_x)K_0.
\tag{10}
\]

To check this, use

\[
[L_{j-1},T]=jL_{j-2},
\qquad
\partial_xF^{[j]}=(j+1)F^{[j+1]}.
\]

The resulting identity is \([K_0,T+\partial_x]=F'(T+\partial_x)\), and \(K_1=K_0-F'\).

The nonprimary term is essential. For \(a=\omega\), the summand involving \(L_2\omega\) is

\[
\frac c2\,fF^{[3]}\mathbf1.
\tag{11}
\]

It is already integral in the model; in the target problem \(c/2=12n\). Formula (11) is retained throughout.

## The regular node operator

Use the logarithmic state frame \(z^{L_0}\), with transition

\[
\gamma=e^{L_1}(-1)^{L_0}
\]

to the other branch, and use \(\lambda=dz/z=-dw/w\) for currents. The relative connection is

\[
(\delta+T+L_0)\lambda.
\tag{12}
\]

This is the integral node extension described in [nodal current transport](nodal-current-transport.md).

For \(j\geq1\), define

\[
C_j(Z_B)=\binom{\delta+1}{j+1}Z_B.
\tag{13}
\]

This notation is integral: on \(z^aw^b\), the multiplier is the integer \(\binom{a-b+1}{j+1}\), including when \(a-b\) is negative. The operator can equivalently be computed by expanding the integral multiplicative substitution \(z\mapsto(1+t)z,\ w\mapsto(1+t)^{-1}w\). Hence it also preserves the regular formal node open used in (5).

In the logarithmic frame, (8) becomes

\[
\boxed{
P=D_0-Z_B\delta+(\delta Z_B)L_0
+\sum_{j\geq1}C_j(Z_B)L_j,
\qquad
P_{\mathrm{cur}}=P-\delta Z_B.
}
\tag{14}
\]

For example,

\[
z^{j-1}\partial_z^{[j]}(zZ_B)
=\binom{\delta+1}{j}Z_B
\]

on the annular chart. This identity explains why the apparent derivative powers in ordinary coordinates introduce no poles in the weighted node frame.

Every coefficient in (14) is regular and integral. The correction coefficients lie in \((z,w)\) at the completed node. The sum is finite on each state. Moreover,

\[
[P,\delta+T+L_0]
=(\delta Z_B)(\delta+T+L_0),
\tag{15}
\]

so

\[
P_{\mathrm{cur}}(\delta+T+L_0)
=(\delta+T+L_0)P.
\tag{16}
\]

Here is an integral verification. The coefficient of \(T\) in (15) is \(\delta Z_B\). The coefficient of \(L_0\) uses

\[
2C_1(Z_B)=\delta(\delta+1)Z_B.
\]

The coefficient of \(L_j\), \(j\geq1\), cancels by

\[
(\delta-j)C_j(Z_B)=(j+2)C_{j+1}(Z_B).
\]

These are integer binomial identities applied monomialwise. Thus the entire logarithmic current lattice and its connection image are preserved, including all nonprimary state terms.

## Descent under the deck transformation

In the logarithmic frame, the deck transition on states is the identity. Let \(\sigma f(z,Q)=f(Qz,Q)\). Then

\[
\sigma D_0=(D_0-\delta)\sigma,
\qquad
\sigma Z=Z-1,
\qquad
\sigma(\delta Z)=\delta Z.
\tag{17}
\]

Also \(\sigma C_j(Z)=C_j(Z)\) for \(j\geq1\), because \(\binom{1}{j+1}=0\). Substitution into (14) gives

\[
\sigma P=P\sigma,\qquad
\sigma P_{\mathrm{cur}}=P_{\mathrm{cur}}\sigma.
\tag{18}
\]

Thus these are global state and current operators on the punctured Tate curve, not merely operators on a chosen annulus.

The same compatibility can be checked without logarithmic frames. Under \(z'=Qz\), a weight-\(h\) current transforms as

\[
a f(z,Q)\,dz
\longmapsto
Q^{h-1}a f(z'/Q,Q)\,dz'.
\]

The identity

\[
\mathcal F(Qz,Q)=Q\mathcal F(z,Q)-Qz
\]

cancels the extra \(D\)-derivative of this frame. For \(j\geq2\), the factor \(Q^{1-j}\) in the transformed \(\mathcal F^{[j]}\) is cancelled by the weight decrease of \(L_{j-1}a\). Deck scaling has zero Schwarzian; the Virasoro central contribution is already present in (11).

Together, (10), (16), and (18) show that \(K_1\) sends global regular current sections on the complement of the identity to global regular current sections, and preserves their current relations.

## The global Ward normalizer

Let \(E\) be an integral module lattice inserted at the identity; \(E=M\) is sufficient for the vacuum statement. Complete it \(Q\)-adically from algebraic graded states, so every coefficient has finite conformal support. Let \(\rho(J)\) be the residue action of a global regular current \(J\) on \(E\). Use the closed span of these actual operators to define the global Ward relation submodule \(I\); no abstract Lie assertion about an unsaturated integral current quotient is required.

Define

\[
\boxed{
\nabla_{\mathrm{Tate}}
=D+
\operatorname{Res}_{u=0}
F(u,Q)Y_E(\omega,u)\,du.
}
\tag{19}
\]

The full Virasoro commutator gives

\[
[\operatorname{Res}F Y(\omega),Y(a,u)]
=\sum_{j\geq0}F^{[j]}Y(L_{j-1}a,u).
\]

Taking the current residue and integrating the \(j=0\) translation term by parts yields

\[
[\nabla_{\mathrm{Tate}},\rho(J)]
=\rho(K_1J).
\tag{20}
\]

By the global descent and node calculation, \(K_1J\) is again a global regular current. Therefore

\[
\nabla_{\mathrm{Tate}}(\rho(J)v)
=\rho(K_1J)v+\rho(J)\nabla_{\mathrm{Tate}}v
\in I.
\tag{21}
\]

This proves that (19) descends to the actual global regular-current Ward quotient of the proper formal Tate curve, including \(Q=0\). It is a relation-level statement. It requires neither flatness of that quotient nor an integral sewing isomorphism.

The operator is well-defined on the stated completion. At the external puncture, \(F\) has only one negative Laurent term, while positive Virasoro modes eventually annihilate a fixed state. Thus a coefficient of fixed \(Q\)-order has finite conformal support after applying (19).

## The vacuum insertion

The external Laurent expansion is

\[
F(u,Q)
=u^{-1}+2+
\left(1-2\sum_{s\geq1}\frac{sQ^s}{1-Q^s}\right)u+\cdots.
\tag{22}
\]

For \(r\geq2\), the coefficient of \(u^r\) is

\[
-\sum_{s\geq1}\frac{Q^s}{1-Q^s}
\left(\binom{s+1}{r}-\binom{1-s}{r}\right).
\tag{23}
\]

Every coefficient is integral. At the nodal fibre,

\[
\nabla_{\mathrm{Tate}}\big|_{Q=0}
=D+L_{-2}+2L_{-1}+L_0.
\tag{24}
\]

The sole negative-power term of \(F\) is exactly \(u^{-1}\), independent of \(Q\). Creation therefore gives the exact identity on the external vacuum module,

\[
\nabla_{\mathrm{Tate}}\mathbf1=\omega.
\tag{25}
\]

This identifies the vacuum-to-conformal-state insertion in the global Ward connection. It does not assert that the class of \(\omega\) vanishes.

## Forward sewing and the global insertion

The normalization comparison is the constant three-pointed sphere with external mark \(z=1\) and node marks \(z=0,\infty\). Place the canonical pair \(M_0\otimes_RN_\infty\) at its node marks, and put

\[
C(Q)=\sum_{h\geq0}Q^h c_h.
\tag{26}
\]

The local regular-node Ward cancellation gives the forward global map

\[
\mathsf S:[v]\longmapsto[v\otimes C(Q)]
\tag{27}
\]

from the Tate external Ward quotient to the completed comparison-sphere Ward quotient. As in [nodal current transport](nodal-current-transport.md), this is a well-defined map; no sewing isomorphism or flatness is being asserted.

The connection comparison can be proved by an explicit global current on that sphere. Use the Virasoro current with coefficient \(\mathcal F(z,Q)=zZ(z,Q)\), and write

\[
a_s=\frac1{1-Q^s},\qquad
b_s=\frac{Q^s}{1-Q^s}.
\]

Its residue operator at \(z=0\) is

\[
A_0=-\sum_{s\geq1}a_sL_s
       +\sum_{s\geq1}b_sL_{-s}.
\tag{28}
\]

At infinity, with \(w=z^{-1}\), its current coefficient is
\(-w^2\mathcal F(w^{-1},Q)\). Consequently,

\[
A_\infty=-L_0-\sum_{s\geq1}a_sL_s
                    +\sum_{s\geq1}b_sL_{-s}.
\tag{29}
\]

The inversion is Möbius, so there is no Schwarzian term in (29). At the external mark the residue is precisely

\[
A_e=\operatorname{Res}_{u=0}F(u,Q)Y(\omega,u)\,du.
\]

Canonical duality gives

\[
(L_s\otimes1)C(Q)
=Q^s(1\otimes L_{-s})C(Q),
\qquad
(L_{-s}\otimes1)C(Q)
=Q^{-s}(1\otimes L_s)C(Q).
\tag{30}
\]

The apparently negative power in the second identity is cancelled by the coefficient \(b_s\) when used in (28). Since \(a_sQ^s=b_s\) and \(b_sQ^{-s}=a_s\), equations (28)–(30) give the exact integral cancellation

\[
(A_0\otimes1+1\otimes A_\infty)C(Q)
=-(1\otimes L_0)C(Q).
\tag{31}
\]

All sums are locally finite in the \(Q\)-adic state completion. The \(L_s\) terms lower weight and vanish for sufficiently large \(s\) on a fixed coefficient; the \(L_{-s}\) terms have coefficients divisible by \(Q^s\).

The global comparison-sphere Ward relation is \(A_e+A_0+A_\infty=0\). Combining it with (31) yields

\[
[A_ev\otimes C(Q)]
=[v\otimes(1\otimes L_0)C(Q)].
\tag{32}
\]

Since \(DC(Q)=(1\otimes L_0)C(Q)\), the actual global sewing map intertwines the two connections:

\[
\boxed{
D\,\mathsf S=\mathsf S\,\nabla_{\mathrm{Tate}}.
}
\tag{33}
\]

This identity holds in the global comparison Ward quotient, before any scalar trace is taken.

For the external vacuum module \(E=M\), there is also a canonical integral scalar block on the comparison sphere,

\[
\ell(a\otimes u\otimes\phi)
=\phi\bigl(Y_M(a,1)u\bigr).
\tag{34}
\]

For homogeneous inputs, the graded functional selects one mode, so evaluation at \(1\) is a finite algebraic operation. Its Ward compatibility is the ordinary one-dual genus-zero matrix-coefficient identity, as in [integral sphere coinvariants](holomorphic-coinvariant-descent.md). In particular,

\[
\ell\mathsf S(\mathbf1)=\sum_{h\geq0}d_hQ^h,
\qquad
\ell\mathsf S(\omega)=\sum_{h\geq0}h\,d_hQ^h,
\qquad d_h=\operatorname{rank}_RM_h.
\tag{35}
\]

Thus the weighted rank series follows from the global Ward map (27), the global connection (19), and the explicit comparison (31)–(33). It is not being substituted for a missing global construction.


## Scope

The proposed lift gives an actual integral global Ward normalizer on the proper one-pointed Tate family, and (33) compares it with forward global sewing. The complete state correction is (8), or equivalently (14) at the node. Omitting those terms would not prove preservation of the global VOA current lattice.

Additional marked modules require their own local-coordinate corrections. A comparison with an active-cycle normalization or a semistable base change of a \(K_4\) plumbing must specify those corrections and its parameter map. None is inferred here merely from the existence of the Tate lift.

This note establishes a first-order logarithmic connection. It does not assert that \(\binom{\nabla_{\mathrm{Tate}}}{3}\) or \(\binom{\nabla_{\mathrm{Tate}}}{4}\) preserves the integral Ward lattice, and the divided connection of the earlier four-point family does not automatically transfer to this one. The cyclic trace-boundary comparison and the required norm cancellation remain separate.
