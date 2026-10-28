# Global reciprocity and the marked determinant anomaly

Research date: 2026-10-28. The global conformal model admits an ordinary finite quadratic carrier that preserves the exact marked obstruction and has trivial ordinary Gauss anomaly. An explicit extension of coefficients, still over the full ring of integers, gives a stronger version whose entire unmarked quadratic discriminant is metabolic. Both constructions retain the actual complete critical trace state. Thus an equality of unmarked arithmetic and holomorphic anomalies is already available; its marked counterpart is the missing assertion. The inserted character is a determinant of actual critical zero modes, and is compatible with integral seed refinement. No vanishing theorem, and no counterexample to Lin–Pei, is obtained. The new deductions are author derivations awaiting independent review.

The companion [determinant insertion note](marked-gauss-source.md) proves the source formula, characteristic interpretation and seed-refinement comparison in detail. This note supplies the global transfer, the metabolic realization and the exact boundary of a modular-functor comparison.

## Source

Use [arithmetic specialization](arithmetic-finite-presentation.md) and the [global conformal model](conformal-dvr-seed.md) to represent the original character by an eligible number-field VOA \(V_K\). Write \(\mathcal O=\mathcal O_K\), let \(S\) be its even conformal seed, and put

\[
M=S_2,\qquad P=(V_K)_n,\qquad D=\dim_K P,
\qquad \tau=\frac D{12}\omega.
\tag{1}
\]

The complete trace construction supplies the actual identities

\[
B(\tau,x)=\operatorname{Tr}_P o(x),\qquad
\tau\in M^\#,\qquad
B(\omega,\omega)=12n,\qquad
M\cap K\omega=\mathcal O\omega.
\tag{2}
\]

The \(\mathcal O\)-quadratic discriminant \(A=M^\#/M\) therefore has an actual mark \(t=[\tau]\) with

\[
\operatorname{Ann}_{\mathcal O}(t)=b\mathcal O,
\qquad b=\frac{12}{\gcd(12,D)},
\qquad nq(t)=\frac{n^2D^2}{24}\pmod{\mathcal O}.
\tag{3}
\]

The source is the arithmetic representative, not an asserted descent of the original complex isomorphism class. All statements about the selected rational scalar transfer back through equality of characters.

## Trace transfer without loss of the mark

The ordinary field trace is unsuitable for the selected value: it multiplies the rational scalar in (3) by \([K:\mathbb Q]\), possibly killing its two- or three-primary part. It can also give a degenerate pairing on the subgroup \(M^\#/M\), because the different changes the full trace dual.

Let \(\mathfrak d_K^{-1}\) be the codifferent. Choose

\[
\beta\in\mathfrak d_K^{-1},\qquad
\operatorname{Tr}_{K/\mathbb Q}\beta=1.
\tag{4}
\]

This is always possible. The element \(1\) is primitive in the free abelian group \(\mathcal O\), since a rational algebraic integer is integral. Extend the functional \(1\mapsto1\) to an integral linear functional on \(\mathcal O\), and represent it using trace duality.

On the underlying \(\mathbb Z\)-lattice \(L=M\), define

\[
B_\beta(x,y)=\operatorname{Tr}_{K/\mathbb Q}\bigl(\beta B(x,y)\bigr).
\tag{5}
\]

This form is nondegenerate, integral and even. Its full dual and finite quadratic discriminant are

\[
L^\vee=\beta^{-1}\mathfrak d_K^{-1}M^\#,
\qquad F_\beta=L^\vee/L,
\qquad Q_\beta(x)=\frac12 B_\beta(x,x)\pmod{\mathbb Z}.
\tag{6}
\]

In particular, \(M^\#\subseteq L^\vee\). The actual mark \(t_\beta=\tau+L\) retains its exact additive order \(b\), and

\[
\boxed{Q_\beta(t_\beta)=\frac{nD^2}{24}\pmod{\mathbb Z}.}
\tag{7}
\]

Every use of an ordinary Gauss sum below concerns the full nonsingular module \(F_\beta\), not its possibly degenerate subgroup \(A\). This transfer introduces neither positivity nor unitarity.

## A trivial ordinary Gauss anomaly over the maximal order

Extend the arithmetic representative and seed to \(K(i)\), and then use its full ring of integers. Choose a new coefficient \(\beta\) satisfying (4) for that field. Multiplication by \(i\) is a rational linear anti-isometry:

\[
B_\beta(ix,iy)=-B_\beta(x,y).
\tag{8}
\]

Hence \(B_\beta\) has real signature zero. With \(e(r)=\exp(2\pi i r)\), Milgram's formula gives

\[
\boxed{
\gamma(Q_\beta):=|F_\beta|^{-1/2}
\sum_{x\in F_\beta}e(Q_\beta(x))=1.
}
\tag{9}
\]

The finite quadratic-module convention and Milgram formula are [Strömberg, arXiv:1108.0202v1, §1.2 and equation (2.4)](https://arxiv.org/html/1108.0202v1). Equation (7) is unchanged. Thus the ordinary arithmetic Gauss anomaly is trivial for a genuine source model of every eligible character before the selected divisibility is proved.

Signature zero alone does not imply that the quadratic discriminant is metabolic. The next construction gives that stronger property over a full ring of integers.

## A metabolic discriminant from an actual coefficient extension

Return to the field \(K\), the trace-one coefficient \(\beta\), and the lattice \((L,B_\beta)\) in (4)–(6). Choose an integer \(r\ge2\), divisible by every prime dividing \(\operatorname{disc}(K)\), such that \(2r-1\) and \(2r+1\) are squarefree. The elementary existence argument is given below. Set

\[
\Delta=1-4r^2,\qquad
E=\mathbb Q(\sqrt\Delta),\qquad
K'=KE,\qquad
\theta=\frac{1+\sqrt\Delta}{2}.
\tag{10}
\]

The two odd integers \(2r-1\) and \(2r+1\) are coprime. Hence \(\Delta\) is a squarefree negative discriminant congruent to one modulo four, and

\[
\mathcal O_E=\mathbb Z[\theta],\qquad
\theta^2-\theta+r^2=0,\qquad
\gcd(\Delta,\operatorname{disc}(K))=1.
\tag{11}
\]

The coprime-discriminant theorem gives linear disjointness and

\[
\mathcal O_{K'}=\mathcal O_K\otimes_{\mathbb Z}\mathcal O_E
=\mathcal O\oplus\theta\mathcal O.
\tag{11a}
\]

For the stated theorem on rings of integers, see [Jakhar–Khanduja–Sangwan, *On the compositum of integral closures of valuation rings*, Introduction](https://www.sciencedirect.com/science/article/pii/S0022404917303067). Locally it follows because at every rational prime at least one of the two integral extensions is unramified, so their tensor product is normal.

The scalar extension \(S_{K'}=S\otimes_{\mathcal O}\mathcal O_{K'}\) is a genuine conformal seed over the full ring of integers: all modes, divided Möbius operators, the vacuum, the unscaled conformal vector and evenness of grade two survive. Its selected complex fiber is the same eligible VOA as before.

Define the rational trace functional on \(E\) by

\[
f(a)=\operatorname{Tr}_{E/\mathbb Q}(\eta a),
\qquad f(1)=1,\quad f(\theta)=0.
\tag{12}
\]

Explicitly,

\[
\eta=\frac12-\frac1{2\sqrt\Delta}
=\frac{\theta-1}{2\theta-1}\in\mathfrak d_E^{-1}.
\tag{13}
\]

Equation (11a) and factorization of trace on a tensor product show that

\[
\alpha=\beta\eta\in\mathfrak d_{K'}^{-1},\qquad
\operatorname{Tr}_{K'/\mathbb Q}\alpha=1.
\tag{13a}
\]

On \((S_{K'})_2=M\oplus\theta M\), restrict scalars and transfer the pairing using \(\alpha\). Since \(f(\theta)=0\) and \(f(\theta^2)=-r^2\), the coordinates \((x,y)\leftrightarrow x+\theta y\) give

\[
\boxed{
\widehat B((x,y),(x',y'))
=B_\beta(x,x')-r^2B_\beta(y,y').
}
\tag{14}
\]

This is an even integral lattice \(\widehat L=L\oplus L\). Its rational quadratic space is hyperbolic. More precisely, the rational subspace

\[
U=\{(r y,y):y\in L\otimes\mathbb Q\}
\tag{15}
\]

is a half-dimensional isotropic subspace, and the full finite discriminant \(\widehat F=\widehat L^\vee/\widehat L\) has the isotropic subgroup

\[
H=(U\cap\widehat L^\vee)/(U\cap\widehat L)
\simeq (r^{-1}L^\vee)/L.
\tag{16}
\]

If \(d=\operatorname{rank}_{\mathbb Z}L\) and \(C\) is a Gram matrix for \(B_\beta\), then

\[
|H|=r^d|\det C|,
\qquad |\widehat F|=r^{2d}|\det C|^2.
\tag{17}
\]

Therefore \(H\) is Lagrangian: \(H=H^\perp\). The finite quadratic module \((\widehat F,\widehat Q)\) is metabolic and has normalized Gauss sum one. This is a direct construction from the mode-closed source; it does not posit that a generic finite quadratic form is metabolic.

The complete critical trace state remains

\[
\widehat\tau=(\tau,0),\qquad
\widehat Q(\widehat t)=\frac{nD^2}{24}\pmod{\mathbb Z},
\qquad \operatorname{ord}(\widehat t)=b.
\tag{18}
\]

The natural Lagrangian does not generally preserve the mark. Indeed, pairing \((\tau,0)\) with the lifts \((r y,y)\), \(y\in r^{-1}L^\vee\), gives

\[
\begin{aligned}
\widehat t\in H^\perp
&\Longleftrightarrow B_\beta(\tau,L^\vee)\subseteq\mathbb Z\\
&\Longleftrightarrow\tau\in L\\
&\Longleftrightarrow12\mid D.
\end{aligned}
\tag{19}
\]

Thus this explicit Lagrangian reduction transports the trace determinant to the trivial quadratic quotient only under the stronger condition \(12\mid D\). That condition is already false for the inherited eligible example \(n=3,D=200\), which satisfies \(12\mid nD\). This use of the existing example identifies the failure of the proposed transport; it is not a new survey of examples. The Lagrangian describes a quadratic-lattice reduction; no closure of its associated overlattice under VOA modes is asserted.

For the required orthogonal sum of \(n\) copies, the canonical Lagrangian \(H^{\oplus n}\) has the same compatibility condition \(12\mid D\), whereas the diagonal mark \(\delta=(\widehat t,\ldots,\widehat t)\) has

\[
\widehat Q^{\oplus n}(\delta)=\frac{n^2D^2}{24}\pmod{\mathbb Z}.
\tag{20}
\]

The target therefore requires an additional marked relation, potentially a different \(n\)-dependent construction. The available metabolic presentation does not supply it.

To justify the choice of \(r\), fix a positive integer \(N\) divisible by every prime dividing \(2\operatorname{disc}(K)\), and set \(r=Nk\). If \(p\mid2N\), neither \(2Nk-1\) nor \(2Nk+1\) is divisible by \(p\). For every other prime, exactly two residue classes of \(k\) modulo \(p^2\) are forbidden. The finite Chinese remainder sieve therefore has density \(\prod_{p\le Y,\,p\nmid2N}(1-2/p^2)\). For \(k\le X\), the additional exclusions from \(p>Y\) are at most

\[
2X\sum_{p>Y}p^{-2}+O(\sqrt{NX}),
\tag{20a}
\]

because a square dividing either linear factor has \(p\le\sqrt{2NX+1}\). Letting \(X\) tend to infinity and then \(Y\) tend to infinity gives the positive density \(\prod_{p\nmid2N}(1-2/p^2)>0\). This proves existence of arbitrarily large choices of \(r\) without an unproved squarefree-values conjecture.

## The actual determinant supplies the secondary phase

For either transferred source, let \(F=L^\vee/L\), \(Q\) and \(t=[\tau]\) denote its ordinary finite quadratic data, and let \(\alpha\) denote the chosen trace coefficient. The [companion source theorem](marked-gauss-source.md#the-insertion-is-an-actual-critical-determinant) gives

\[
\chi_\tau([x])
=\det_{\mathbb C}\exp\left(2\pi i\,
o(\alpha x)|_{\operatorname{Res}_{K/\mathbb Q}P}\right)
=e(b(t,[x])).
\tag{21}
\]

For the metabolic coefficient extension one uses the composite field \(K'\) in place of \(K\), and \(P\otimes_K K'\) in place of \(P\). Restriction of scalars here concerns only a finite-dimensional vector space and its actual zero modes; it does not assert a new holomorphic VOA over \(\mathbb Q\). Multiplication by \(\alpha\) need not preserve a critical lattice; the determinant identity only needs its trace, which is integral on the source lattice by codifferent duality. An integral-matrix Newton or Wu identity must not silently be applied to this weighted operator.

Completing the square gives

\[
\frac{|F|^{-1/2}\sum_{x\in F}e(Q(x))\chi_\tau(x)}
{\gamma(Q)}=e(-Q(t)).
\tag{22}
\]

This is the finite shift identity in [Deloup–Massuyeau, arXiv:math/0301040v3, equation (4.1)](https://arxiv.org/html/math/0301040v3). On \(n\) orthogonal copies, its phase is

\[
\boxed{
\Gamma_n(V)=e\left(-\frac{n^2D^2}{24}\right).
}
\tag{23}
\]

Both the ordinary and the determinant-inserted Gauss sum are preserved under common conformal seed refinement, because actual trace integrality puts the mark in the orthogonal complement of the subgroup removed. The proof retains the determinant insertion in the orbit sum; see the [refinement theorem](marked-gauss-source.md#common-seed-refinement-preserves-both-gauss-sums). The ratio is additionally independent of the trace-one coefficient, since its selected rational norm is fixed.

The shifted function \(Q_t=Q+b(t,-)\) comes from the characteristic covector \(-2\tau\). Its homogeneity defect is \(2b(t,-)\), so

\[
Q_t\text{ is homogeneous}\quad\Longleftrightarrow\quad2t=0.
\tag{24}
\]

This matters for a categorical comparison. The shifted function is not generally another ordinary metric-group twist. In the inherited \(n=3,D=200\) example, \(t\) has exact order three, and the shifted function remains inhomogeneous even on three copies, although (23) equals one. Replacing it by the twist of an ordinary pointed ribbon category would impose an extra condition that fails on that eligible source.

Under the weaker integral genus-two premise, the remaining dyadic obstruction is a Brown-invariant change by four, equivalently \(\Gamma_n=-1\). This is a secondary characteristic phase, rather than the ordinary unmarked anomaly.

## Global reciprocity includes an archimedean compensator

Apply the Weil-index shift formula to the rational quadratic space underlying a transferred lattice. With a standard global additive character \(\psi=\prod_v\psi_v\) trivial on \(\mathbb Q\), the local quadratic phase and its translated phase satisfy

\[
\frac{\gamma_v\bigl(\psi_v(Q(x)+B(\tau,x))\bigr)}
{\gamma_v\bigl(\psi_v(Q(x))\bigr)}
=\psi_v(-Q(\tau)).
\tag{25}
\]

The character-shift formula and isotropic reduction are [Ranga Rao, *On some explicit formulas in the theory of Weil representation*, Appendix A, Theorems A.2(4) and A.3](https://msp.org/pjm/1993/157-2/pjm-v157-n2-p09-s.pdf). On \(n\) copies, the product over all places is

\[
\prod_v\psi_v\left(-\frac{n^2D^2}{24}\right)=1
\tag{26}
\]

for every rational value of \(n^2D^2/24\), including nonintegral values. With \(\psi_\infty(x)=e(x)\), the finite product is \(e(n^2D^2/24)\), and its inverse is the archimedean factor. The sign of the finite lattice convention in (23) is the inverse convention for this finite local product.

Consequently global reciprocity does not force the finite marked phase to equal one. It explains how that phase is compensated at infinity. Declaring the archimedean phase trivial would be the missing selected assertion again, not a consequence of the product formula.

## What a holomorphic modular-functor comparison must preserve

The strongly rational VOA has an actual modular functor by [Damiolini–Woike, arXiv:2507.05845v2, Theorem 4.2.2](https://arxiv.org/html/2507.05845v2). Their §2.2 identifies its projective connection with the \((c/2)\)-multiple of the Hodge Atiyah algebra. At \(c=24n\) this coefficient is \(12n\); the Hodge twisting is not a proof of any congruence involving \(D\).

For a holomorphic VOA the category of ordinary modules has only its unit object. Its categorical Gauss anomaly is one, and its character has \(T\)-multiplier \(e(-c/24)=1\). Equations (9) and (17) show that the ordinary discriminant anomaly can already agree with this value while the entire marked problem (23) remains. The full algebraic Hodge connection must not be confused with only this root-of-unity anomaly.

The determinant in (21) does not automatically define a VOA symmetry or a module label. For a weight-two state \(a\), the mode commutator is

\[
[a_1,Y(v,z)]=Y(a_1v,z)+zY(a_0v,z).
\tag{27}
\]

Thus the zero-mode exponential is generally not an automorphism at fixed coordinate, and its determinant character does not make the operators a representation of the additive discriminant group. This is consistent with the actual zero-mode correlator theorem: even for holomorphic VOAs of central charge divisible by 24, inserted zero modes give quasi-modular or quasi-Jacobi anomalies, rather than automatically inheriting the vacuum transformation law. See [Addabbo–Keller, arXiv:2411.08008v2, §1 and §5.2](https://arxiv.org/html/2411.08008v2).

A precise sufficient comparison would be a map from the Weil state space of \((F^{\oplus n},Q^{\oplus n})\) to the holomorphic vacuum line that intertwines \(T\) and does not annihilate the basis vector of the diagonal actual mark \(\delta\). Since

\[
\rho(T)e_\delta=e\bigl(Q^{\oplus n}(\delta)\bigr)e_\delta,
\tag{28}
\]

such a map would force (23) to equal one. This is a construction requirement, not an existing map: a lattice Weil representation, a determinant insertion and the VOA modular functor are distinct objects. Even the explicit Lagrangian projection in (16) fails to retain the mark under precisely the condition (19).

The concrete next input is therefore a holomorphic sewing construction that transports the actual determinant insertion, or its characteristic refinement, through an \(n\)-dependent marked null-cobordism. Ordinary global reciprocity, ordinary Gauss-anomaly matching and even an available full unmarked metabolic presentation do not perform that transport. No identification of the grade-two discriminant with \(\operatorname{Rep}(V)\) is made.
