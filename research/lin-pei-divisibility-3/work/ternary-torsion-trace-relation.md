# A state relation for the ternary torsion trace

Research date: 2026-10-28. The normalized three-twist source admits an exact state identity: all weight-two primary components cancel, leaving the conformal vector and the original current Casimir tensors. The current contribution has zero finite-grade trace. This gives a genuine cancellation within the actual source, but does not annihilate the remaining conformal torsion trace.

The full [task entry](../ENTRY.md) was reread for this batch. The [source boundary](../input/README.md) is unchanged. No unitarity, perfect seed, integral individual twist lattice, or new normalization is assumed. The results are author derivations awaiting independent review.

## Original mark and notation

Retain the actual symmetric order-three construction, its geometric cap and sheet marking, and its [complete bounded kernel](ternary-jacobi-source.md):

\[
w\le3n,\qquad |r|\le6n,\qquad k+\ell\le36n.
\]

Put

\[
W=V^{\otimes3},\qquad
N=3n,\qquad
a=P_V(0),\qquad
b=3^{6n}v_2\in W_2,
\qquad
\Omega=\omega_1+\omega_2+\omega_3.
\]

The multiplier \(3^{6n}\) is the previously computed inverse anomaly \(C_n^{-1}\), in its fixed cover convention. It is not varied in this note. The selected scalar remains

\[
\mathcal J_n
=\operatorname{Tr}_{W_N}o(b)-16na\Sigma_N,
\qquad
\Sigma_N=\sum_{s=1}^{N}\sigma_1(s)\dim W_{N-s}.
\tag{1}
\]

The [canonical determinant source](ternary-determinant-saturation.md) gives the actual fractional vacuum lattice \(I_b\), the quotient \(D_b=I_b/A_N\), and a self-extension whose torsion trace is \(-\mathcal J_n\bmod R\). No new determinant presentation is introduced here.

For currents, distinguish the OPE form from the normalized invariant state form:

\[
\kappa(x,y)\mathbf1=x_1y,
\qquad \kappa=-B|_{V_1},
\qquad B(\mathbf1,\mathbf1)=1.
\tag{2}
\]

Let \(\{e_\alpha\}\) and \(\{e^\alpha\}\) be \(\kappa\)-dual bases of \(V_1\). For \(i<j\), define the original current Casimir state

\[
K_{ij}^{\kappa}
=\sum_\alpha e_\alpha^{(i)}\otimes e^{\alpha\,(j)}
\in W_2,
\tag{3}
\]

with vacuum entries in the remaining factor. This notation suppresses only those vacuum entries. The tensor is basis independent and retains the original current pairing. In terms of \(B\)-dual current bases, \(K_{ij}^{B}=-K_{ij}^{\kappa}\).

## The actual fused state

**Proposition.** In the fixed geometric cover normalization,

\[
\boxed{
b=\frac a9\left(2\Omega-\sum_{1\le i<j\le3}K_{ij}^{\kappa}\right)
=\frac a9\left(2\Omega+\sum_{1\le i<j\le3}K_{ij}^{B}\right).
}
\tag{4}
\]

This is equality of actual states in \(W_2\), not only equality after the critical trace. In particular, when \(V_1=0\), the whole source is \(b=(2a/9)\Omega\); when \(a=0\), the fused weight-two state itself is zero.

### Vanishing of the one-point components

The normalized form is nondegenerate in every grade. The standard Möbius decomposition and \(B(\omega,\omega)=12n\ne0\) give

\[
V_2=\mathbb C\omega\ \oplus\ L_{-1}V_1\ \oplus\mathcal P_2,
\qquad
\mathcal P_2=\ker L_1\cap\ker L_2\cap V_2.
\tag{5}
\]

The three summands are orthogonal and their pairings are nondegenerate. In particular, the components of a weight-two state can be determined by pairing with them and with the cross-current summands of \(W_2\).

For a current \(x\), its zero mode is skew-adjoint under \(B\), hence

\[
\operatorname{Tr}_{V_m}x_0=0
\quad\text{for every }m.
\tag{6}
\]

Its genus-one one-point function and all position derivatives therefore vanish. This removes the \(L_{-1}V_1\) components of the cover source.

For \(v\in\mathcal P_2\), the holomorphic VOA one-point function is a scalar weakly holomorphic modular form of weight two, regular in the upper half-plane. At the order-three elliptic point \(\rho\), weight-two covariance forces its value to vanish. Genus-one convergence and modular covariance are the primary input of [Huang, *Differential equations, duality and modular invariance*](https://arxiv.org/abs/math/0303049); the [cover correspondence](https://arxiv.org/html/2111.04662v3#S2.SS2) carries these one-point functions to the actual fused-state pairings.

Consequently, all \(\mathcal P_2\) components of \(b\) vanish. The conformal component is fixed by the already established separate sheet contacts

\[
B(\omega_i,b)=\frac{8na}{3}.
\tag{7}
\]

Since \(B(\omega_i,\omega_i)=12n\), its coefficient is \(2a/9\) in every sheet.

### The full current two-point function at the CM point

Let \(F_{x,y}(\tau,z)\) be the ordinary torus two-current function in a flat elliptic coordinate. It is elliptic in \(z\). Its double-pole coefficient is \(\kappa(x,y)Z_V(\tau)\); the possible simple-pole coefficient is the current one-point function for \([x,y]\), which vanishes by (6).

Therefore

\[
H_{x,y}(\tau)
=F_{x,y}(\tau,z)-\kappa(x,y)\wp_\tau(z)Z_V(\tau)
\]

is independent of \(z\). Current primarity and genus-one modular covariance make \(H_{x,y}\) a scalar weakly holomorphic modular form of weight two. It is regular at \(\rho\), so \(H_{x,y}(\rho)=0\). Hence

\[
\boxed{
F_{x,y}(\rho,z)=\kappa(x,y)\wp_\rho(z)\,a.
}
\tag{8}
\]

This removes the actual zero-mode constant in the two-point function by modular covariance. It is not a free-current approximation or an omission of a zero-mode trace.

### The marked node factor

Use the actual minimal cover model and attachment coordinates from [ternary-cover-normalization.md](ternary-cover-normalization.md#the-attachment-nodes-are-tame-at-three):

\[
V^2-V=U^3,\qquad
\alpha^3=-\frac14,\qquad
P_j=(\zeta^j\alpha,\tfrac12),\qquad
q_j=2V-1.
\]

The normalized differential is \(\omega_{\min}=dU/(2V-1)\). Its local derivative at the marked node is

\[
\delta_j=\left.\frac{\omega_{\min}}{dq_j}\right|_{P_j}
=\frac{\zeta^{-2j}}{6\alpha^2}.
\tag{9}
\]

The three \(P_j\) are the nonzero two-torsion points. Thus, for distinct \(i,j\), one has \(P_i-P_j=P_k\), with \(k\equiv-i-j\pmod3\). In this minimal model the Weierstrass function is the coordinate \(U\), so

\[
\wp(P_i-P_j)=\zeta^k\alpha.
\]

The complete coordinate factor is therefore

\[
\boxed{
\delta_i\delta_j\wp(P_i-P_j)
=\frac1{36\alpha^3}=-\frac19.
}
\tag{10}
\]

The cover geometry confirms that no additional coordinate unit occurs. Combining (8) and (10) gives the cross-current pairing

\[
B\bigl(b,x^{(i)}\otimes y^{(j)}\bigr)
=-\frac a9\kappa(x,y).
\]

Because the two minus signs from \(B=-\kappa\) cancel in the tensor pairing, the state in (3) pairs with \(x\otimes y\) as \(\kappa(x,y)\). This proves the cross-current part of (4). Together with (5)–(7), nondegeneracy proves the full state identity.

The original node tangent valuation \(3/4\) and the factor \(C_n=3^{-6n}\) remain in the cover-to-state comparison. Equation (10) is computed in the specified original attachment coordinates; it does not replace them by unmarked good coordinates.

## A genuine current cancellation in the complete trace

The zero mode of a cross-current tensor contains the full energy-transfer sum

\[
o(x^{(i)}\otimes y^{(j)})
=\sum_{m\in\mathbb Z}x_m^{(i)}y_{-m}^{(j)}.
\tag{11}
\]

On a fixed total grade, only finitely many terms act. Every term with \(m\ne0\) changes the individual factor grades and has zero trace on their direct-sum decomposition. At \(m=0\), the trace factors into the two current traces (6). It is therefore zero as well. Consequently,

\[
\boxed{
\operatorname{Tr}_{W_N}o(K_{ij}^{\kappa})=0
\quad\text{for every }N.
}
\tag{12}
\]

This is an actual cancellation using all mode returns and the original coevaluations. At three, the skew-adjoint current trace argument uses only the unit two; no division by three occurs in proving (12).

Equations (4) and (12) eliminate the entire current contribution to the canonical torsion trace. They leave the conformal part \((2a/9)\Omega\), together with the integral contact in (1). Thus the calculation does not make the selected torsion trace vanish. It identifies exactly which part of the actual state remains to be controlled.

### The diagonal current symmetry

The state relation also identifies which current Ward identities can interact with the mark. For \(x\in V_1\), put \(x^{\mathrm{diag}}=x^{(1)}+x^{(2)}+x^{(3)}\). The literal current OPE gives

\[
(K_{ij}^{\kappa})_1x^{(i)}=x^{(j)},
\]

\[
(K_{ij}^{\kappa})_0x^{(i)}
=Tx^{(j)}+\sum_\alpha[e_\alpha,x]^{(i)}e^{\alpha\,(j)}.
\]

Casimir invariance cancels the bracket terms when the diagonal current is inserted. Therefore

\[
b_mx^{\mathrm{diag}}=0\quad(m\ge0).
\tag{13}
\]

Thus \(b\) belongs to the commutant of the diagonal current algebra. Its action on the relative current subspace is nevertheless nonzero:

\[
\boxed{
b_1x^{(i)}=\frac a9(3x^{(i)}-x^{\mathrm{diag}}),
\qquad
b_1(x^{(i)}-x^{(j)})=\frac a3(x^{(i)}-x^{(j)}).
}
\tag{14}
\]

These are actual mode identities. They do not assert that \(b_1\) preserves the original integral current lattice. In particular, diagonal-current Ward relations alone cannot provide a nontrivial marked commutator with \(b\); a successful boundary must retain additional holomorphic fields or the remaining conformal/ramification contact.

## Integral coordinate control of the insertion

The [child source calculation](ternary-sphere-trace-boundary.md) proves

\[
L_1b=0,\qquad L_2b=8na\mathbf1.
\tag{15}
\]

For the first identity, the full weight-one fused component is cyclically invariant and hence lies in the diagonal \(V_1\). Its cover interpretation consists of current one-point functions, all zero by (6), for every three-point shape. Applying the \(L_1\) Ward identity to that identically zero component proves quasiprimary status of \(b\).

For \(f(z)=a_1z+a_2z^2+a_3z^3+\cdots\), its actual full coordinate action is therefore

\[
\boxed{
U(f)b=a_1^2b+
8na\left(\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}\right)\mathbf1.
}
\tag{16}
\]

Thus \(R\mathbf1+Rb\) is stable under the positive formal-coordinate action. This does not assert that its infinite divided-translation orbit is generated by those two states under ordinary modes. The child note gives integral coordinate formulas for each finite Hasse jet and retains that distinction. Arithmetic full/Hasse \(C_2\)-finiteness, where applicable, can make a source presentation finite; it does not by itself cancel the marked conformal residue.

## The tested source relation and its limit

An ordinary primal genus-one current period is a genuine Ward boundary. Extending it to the actual insertion module gives the marked period

\[
\sum_{j\ge0}\binom{h-1}{j}x_jb,
\]

whose raw trace is the trace of \([o(x),o(b)]\), hence zero. This identity respects the original normalization, but does not have the selected state as its boundary. For example, the translation contact retains \((T+2)b\), and \(o(Tb)=-2o(b)\); the fact that two is a unit does not permit discarding the derivative term and concluding that \(o(b)\) has zero trace.

The marked sphere observation also has a specific nonzero compatibility term. For a labelled ordinary mode source, its boundary defect is

\[
\boxed{
\varphi([b_1,x_m]v)
=\varphi\bigl((b_0x)_{m+1}v+(b_1x)_m v\bigr).
}
\tag{17}
\]

Both collision fields belong to the actual insertion module and must be transported. The [child note](ternary-sphere-trace-boundary.md) keeps these terms in the complete coevaluation recursion arising from two holomorphic Zhu primitives. It retains their nonunit clearing scalar and both endpoint sums. The ordinary primal period does not supply the additional marked homotopy which would kill the canonical torsion trace.

A square-zero vertex-algebra extension \(T\ltimes\epsilon L_b\), \(\epsilon^2=0\), can make \(\epsilon b\) a genuine primal current and include (17) in its Ward identities. However, its underlying dual-number module has

\[
\ker\epsilon/\operatorname{im}\epsilon=L_b/T.
\tag{18}
\]

Its ordinary \(R\)-trace of an \(\epsilon b\)-operator is zero and does not recover the marked dual-number coefficient. Treating it as a flat deformation would erase precisely this nonflat defect. No derived trace comparison removing that defect has been established.

## Remaining boundary problem

The new state identity (4) is a complete holomorphic cancellation of the weight-two primary and cross-current trace contributions. It keeps the actual cover, original pairing signs, and normalized source. Its surviving conformal term still has the sheet evaluation \(8na/3\), so the physical vacuum inclusion in \(I_b\) is unchanged.

A proof of marked vanishing now needs an actual full holomorphic relation whose sphere/current transport includes (17), its endpoint terms, and the ramification-vacuum contact, and whose selected evaluation cancels that remaining conformal term. Neither the tested current periods nor the square-zero extension supplies such a boundary. The canonical torsion trace is therefore still not proved to vanish.
