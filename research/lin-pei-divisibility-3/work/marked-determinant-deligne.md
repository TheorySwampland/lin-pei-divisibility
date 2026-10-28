# Relative determinant and the marked vacuum contact

Research date: 2026-10-28. The finite elliptic determinant cancels the critical coordinate character between its constant and residue terms. A normalized degree-one Deligne polarization retains that character, but also retains the original physical Gram determinant cost. The actual logarithmic vacuum contact is a different obstruction: an explicit unipotent change of the two marked state lattices has determinant one and balanced relative torsion while its distinguished column is nonintegral. These source calculations delimit ordinary determinant transport without invoking generic acyclicity alone. No vanishing theorem or counterexample to Lin–Pei is obtained. The new deductions are author derivations awaiting independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The companion [vacuum determinant descent note](marked-vacuum-determinant-descent.md) constructs the corresponding shear of the full original OPE cone, retaining every descendant correction. This note gives its geometric logarithmic companion and the precise Deligne-pairing interface.

## Source

Use the arithmetic representative and conformal seed of [integral-elliptic-duality.md](integral-elliptic-duality.md). At a prime over two or three, let \(R\) be the original DVR and \(K\) its fraction field. The actual complete trace state and divided stress state satisfy

\[
\tau=\frac D{12}\omega,\qquad x_0=\frac{\omega}{12},\qquad
B(\tau,x_0)=\frac{nD}{12}.
\tag{1}
\]

At the multiplicative cusp the logarithmic coordinate transport on their actual vacuum/stress span has

\[
U\mathbf1=\mathbf1,\qquad U\tau=\tau+\kappa\mathbf1,
\qquad \kappa=\frac{nD}{12}.
\tag{2}
\]

The bounded coordinate subgroup is the accepted map \(\varphi(1)=[\omega/12]\), whose marked determinant is \(\det(\zeta_{12}^{L_0}|_{V_n})=\zeta_{12}^{nD}\). Its comparison with vacuum sewing must preserve the contact \(\kappa\), rather than only the determinant of the displayed two-state transport. A linear coordinate change below is a change of formal frame; no order-twelve automorphism of the underlying elliptic curve is assumed.

## The normalized elliptic determinant

Let \(\pi:E\to\operatorname{Spec}R\) be the smooth elliptic curve with zero section \(P\), local coordinate \(z\), and invariant differential \(\eta\) of the accepted [elliptic source](integral-elliptic-duality.md#elliptic-frame-and-finite-complex). Write \(\lambda=\pi_*\Omega^1_{E/R}\). For a finite free coefficient module \(Q\) of rank \(d\), the actual complex is

\[
C_N(Q)=
\left[Q\otimes L_N\xrightarrow{\operatorname{pp}}Q\otimes P_N\right],
\qquad
L_N=H^0(E,\mathcal O_E(NP)),\quad
P_N=z^{-N}R[[z]]/R[[z]].
\tag{3}
\]

The integral residue contraction of the source note gives

\[
H^0C_N(Q)=Q,\qquad
H^1C_N(Q)=Q\otimes\lambda^{-1}.
\tag{4}
\]

Its normalization is fixed by \(r_\eta(z^{-1})=1\). Consequently the determinant functor yields a canonical isomorphism

\[
\boxed{
\det C_N(Q)
\simeq\det Q\otimes\det(Q\otimes\lambda^{-1})^{-1}
\simeq\lambda^d.
}
\tag{5}
\]

The cancellation in (5) follows from the explicit integral contraction, including its residue normalization. It is compatible with increasing the pole cutoff. The determinant-functor additivity being used is the standard one for finite perfect complexes; see [Knudsen–Mumford, *The projectivity of the moduli space of stable curves I*, Theorem 1](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976b--DetDiv%2BKnudsenSequel-GT.pdf).

There is a useful equivariant distinction. An automorphism \(g\) of \(Q\), acting trivially on the geometric factors in (3), acts on both copies in (4). Its determinant on the full complex is exactly one. If \(Q=S_n\) instead carries the accepted coordinate action \(a^{L_0}=a^nI\), and the frame is simultaneously changed by \(z\mapsto az\), then the normalized differential changes by \(\eta\mapsto a\eta\). The constant and residue determinant weights are respectively

\[
nD\quad\text{and}\quad(n-1)D,
\qquad D=\operatorname{rank}S_n.
\tag{6}
\]

Their difference is \(D\), the weight of \(\lambda^D\). Thus the full elliptic determinant remembers its Hodge factor, while the critical coefficient character \(a^{nD}\) cancels. Restriction to \(a^{12}=1\) does not change this calculation. Coefficient action and change of formal frame must not be conflated when comparing a determinant with a vacuum line.

The physical pairing is also not silently made equivariant as an ordinary scalar metric. For a grade-\(n\) coefficient, the algebraic dual has coordinate weight \(-n\), whereas its physical dual state has weight \(n\). On the scalar-coordinate subgroup, the physical Gram map can be written as

\[
b:Q\longrightarrow Q^*\otimes\lambda^{2n}.
\tag{7}
\]

In a chosen differential frame this is the original integral Gram map. This records its weight covariance; it does not assert scalar-metric invariance under nonlinear coordinate changes. Such changes include the actual vacuum contact (2).

## A degree-one Deligne polarization retains the character

Write \(\mathcal D(\mathcal F)=\det R\pi_*\mathcal F\) for determinant of cohomology. The exact divisor sequence is

\[
0\longrightarrow\pi^*Q
\longrightarrow\pi^*Q(P)
\longrightarrow P_*(Q\otimes\nu_P)
\longrightarrow0,
\qquad
\nu_P=\mathcal O_E(P)|_P\simeq\lambda^{-1}.
\tag{8}
\]

The last identification is the normal line at the zero section, normalized by the same invariant differential as the residue. It gives an actual finite construction of the polarized line

\[
\begin{aligned}
\mathcal P(Q)
&=\mathcal D(\pi^*Q(P))
  \otimes\mathcal D(\pi^*Q)^{-1}\otimes\lambda^d\\
&\xrightarrow[\text{residue/normal line}]{\ \sim\ }
\det(Q\otimes\nu_P)\otimes\lambda^d
\xrightarrow{\ \sim\ }\det Q.
\end{aligned}
\tag{9}
\]

There is no inverse physical Gram matrix in this construction. It is natural for isomorphisms of the coefficient module and has an equivalent Deligne-pairing presentation

\[
\boxed{
\mathcal P(Q)\simeq
\left\langle\pi^*(\det Q),\mathcal O_E(P)\right\rangle
\simeq\det Q.
}
\tag{10}
\]

The last map restricts the first line bundle to the degree-one section. For the determinant description of the Deligne pairing, divisor restriction, and the pullback formula, see [Dolce, *Explicit Deligne pairing*, arXiv:1911.05367v2, Remark 3.10 and Propositions 3.13–3.14](https://arxiv.org/pdf/1911.05367v2).

For \(Q=S_n\), (9) transports the accepted coordinate determinant to a concrete elliptic line with character \(a^{nD}\). The residue factor first has weight \((n-1)D\); the \(\lambda^D\) correction restores the original normalization. This supplies a geometric interface for the actual critical determinant. Its value is the critical determinant line itself, not an identification with the holomorphic vacuum line.

The same construction gives an exact tradeoff for the original physical Gram map. In the unpolarized complex (3), the generic determinant comparison induced by \(b\) is

\[
\frac{(\det b)^N}{(\det b)^N}=1.
\tag{11}
\]

On the polarized line (9), the comparison is instead

\[
\boxed{\mathcal P(b)=\det b.}
\tag{12}
\]

The scalar-coordinate twist in (7) changes the displayed line weights, but not the following local valuation. The section (12) is integral and generically nonzero, with

\[
v_\pi(\det b)=\operatorname{length}_R(Q^*/bQ).
\tag{13}
\]

If the Gram pairing is not perfect, (12) is not an integral isomorphism. One must not use determinant functoriality for integral quasi-isomorphisms to invert it. Thus this explicit polarization preserves both the desired critical character and the original Gram determinant cost. Removing that cost by an independently chosen perfect dual changes the specified physical source.

## The actual OPE cone retains a separate marked column

The [integral node source](integral-nodal-source.md#the-complete-ope-chain-map) gives the actual chain map

\[
f:F_n=[P\otimes P\xrightarrow{\mu}\operatorname{End}P]
\longrightarrow F_2=[M\xrightarrow{\beta}M^*],
\tag{14}
\]

with its complete descendant-corrected degree-one formula. Here \(P=S_n\), and \(\mu(u\otimes v)(x)=uB(v,x)\). If \(G\) and \(H\) are the original Gram matrices in grades \(n\) and two, respectively, then

\[
\det\mu=(\det G)^D,\qquad \det\beta=\det H,
\tag{15}
\]

in compatible determinant bases. The cone's torsion determinant ratio is therefore

\[
\frac{\det H}{(\det G)^D},
\qquad
\operatorname{length}H_0\operatorname{Cone}(f)
-\operatorname{length}H_1\operatorname{Cone}(f)
=\operatorname{length}A_2-D\operatorname{length}A_n.
\tag{16}
\]

This retains the explicit torsion terms. It does not convert the map (14), which need not be an integral quasi-isomorphism, into an integral determinant trivialization.

The companion [vacuum determinant descent note](marked-vacuum-determinant-descent.md) proves more: over \(K\), a shear retaining the full original OPE map separates this cone, and its ordinary determinant is one. On the marked vector it adds \(n\tau=(nD/12)\omega\). Thus the selected obstruction lies in a particular column of that shear, while (16) is independent of the off-diagonal OPE map. The logarithmic construction below exhibits the same loss of marked information in an actual coordinate transport.

## An explicit relative-lattice obstruction

Assume \(D>0\), and use the genuine two-dimensional state subspace \(K\mathbf1\oplus K\tau\). Let \(\Lambda=R\mathbf1\oplus R\tau\). This is an auxiliary lattice retaining the actual dual marked state; it is not asserted to lie in the original seed or to be mode closed. On the original conformal lattice \(R\mathbf1\oplus R\omega\), the transport is the integral shear \(\omega\mapsto\omega+n\mathbf1\). Multiplying the marked state by \(D/12\) produces exactly \(\kappa=nD/12\) in (2).

If \(v_\pi(\kappa)=-d<0\), direct coefficient comparison gives

\[
\Lambda+U\Lambda=\pi^{-d}R\mathbf1\oplus R\tau,
\qquad
\Lambda\cap U\Lambda=R\mathbf1\oplus\pi^dR\tau.
\tag{17}
\]

Both quotients \(\Lambda/(\Lambda\cap U\Lambda)\) and \(U\Lambda/(\Lambda\cap U\Lambda)\) have length \(d\). In the fixed generic determinant line,

\[
\bigwedge^2U\Lambda=\bigwedge^2\Lambda,
\qquad \det(U)=1.
\tag{18}
\]

The common intersection in (17) is itself preserved by \(U\): the potentially fractional entry becomes the integral unit \(\pi^d\kappa\). Thus \(U\) gives an actual isomorphism between the two finite quotient modules, not just equality of their lengths. The ordinary relative determinant of these lattices cancels exactly, while the distinguished difference remains

\[
U\tau-\tau=\kappa\mathbf1,
\qquad
[\kappa]\in K/R.
\tag{19}
\]

The calculation retains both relative torsion quotients and does not infer cancellation from generic acyclicity. It excludes using this relative determinant alone to prove integrality of the marked contact.

This failure persists for constructions made solely from the determinant line of this two-state transport and ordinary Deligne pairings of that line. The induced automorphism of the determinant line in (18) is the identity, so naturality gives the identity after any such pairing. The Deligne pairing is not being ruled out as part of a richer construction with marked sections or additional descent data. What it forgets here is exactly the off-diagonal extension datum (19).

The same point applies to a determinant of the full finite state filtration. Nonlinear coordinate transport is triangular with respect to weight, and a determinant sees the product of its associated-graded actions. The vacuum/stress contact lies strictly off diagonal. Passing to the single associated grade \(S_n\) preserves \(a^{nD}\) but discards this contact; retaining the whole filtration makes its ordinary determinant insensitive to the same contact. Neither operation alone supplies their required source-compatible comparison.

## Remaining transport

The finite construction (9) is an explicit, normalized transport of the critical determinant into a degree-one elliptic polarization. The missing map is from that polarized, physically paired source to the holomorphic vacuum sewing line, with the following already exhibited data retained: the Gram section (12), the relative OPE column of the companion note, and the vacuum contact (19).

The available primal vacuum evaluator is not being denied. The [integral chiral evaluation construction](integral-chiral-evaluation.md#an-actual-derived-current-evaluator) provides it with the actual Hasse-Ward relations and vacuum normalization. The further comparison with the physical dual is where the marked contact remains. A determinant identity for the unpolarized perfect complex, or a Deligne isomorphism after forgetting the marked columns, does not extend that evaluator to the required dual source.

A successful construction could use a relative determinant together with additional marked section or higher descent data that do not factor through the ordinary determinant line. Such data would have to give an actual integral relation for (19), rather than choose a new lattice or use the equality of determinant volumes. This note supplies a source-preserving Deligne interface and an exact obstruction to the ordinary determinant shortcuts; it does not construct the missing holomorphic relation.
