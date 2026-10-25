# A prime-power obstruction in the universal deck model

Research date: 2026-10-24. This author deduction strengthens the earlier obstruction to a correction depending only on the Tate zeta variable. In the universal scalar algebra used for the prime-torsion deck lift, arbitrary normalized negative cyclic corrections cannot retain a unit logarithmic residue at prime-power order greater than one. The proof allows all three differential components and dependence on both multiplicative variables. It does not exclude a lift in the actual theta-function algebra, where additional relations hold, or in a native coefficient system with a different connection.

The subsequent [actual theta construction](tate-prime-power-cyclic-lift.md) supplies the additional geometric relation and constructs prime-power scalar deck lifts, including a quarter-order lift matching the prescribed node. It falls outside the free-generator hypotheses below. The [native mark connection](native-mark-connection.md) retains a separate obstruction for an unpaired moving residue.

## The universal scalar algebra

Let \(R\) be the coefficient DVR above a rational prime \(p\), let \(q\ge2\), and put \(k=R/p^qR\). Consider the smooth relative algebra

\[
\mathcal U_q=k[t,t^{-1},(t-1)^{-1},G,G^{-1},Z],
\tag{1}
\]

with the actual universal deck substitution from [the prime-torsion construction](tate-deck-cyclic-lift.md),

\[
\tau(t)=t,\qquad \tau(G)=tG,\qquad \tau(Z)=Z-1.
\tag{2}
\]

Write \(D=b+uB\), with \(|u|=-2\), on normalized negative cyclic chains. A degree-one deck cycle consists of

\[
X=X_1+uX_3+u^2X_5+\cdots,
\qquad
J=J_2+uJ_4+\cdots,
\]
\[
DX=0,\qquad (\tau-1)X=DJ.
\tag{3}
\]

The leading Hochschild class is a differential form

\[
\alpha=[X_1]\in HH_1(\mathcal U_q/k)
\cong\Omega^1_{\mathcal U_q/k}.
\tag{4}
\]

Define its logarithmic \(G\)-residue by expanding in powers of the Laurent variable \(G\): it is the coefficient of \(G^0d\log G\). Thus a prescribed unit residue means

\[
\operatorname{Res}_G\alpha=1
\quad\text{in }k[t,t^{-1},(t-1)^{-1},Z].
\tag{5}
\]

This condition is satisfied by the leading form of the prime-torsion cycle \(\chi(G)+F\star\chi(t)\). It is stronger than prescribing only a residue after specialization to a particular theta-function curve. That distinction is essential to the conclusion below.

## The obstruction theorem

**Proposition.** For any pair (3), a constant logarithmic residue \(v\in k\) must satisfy \(pv=0\). In particular, no pair has the unit residue (5) when \(q\ge2\). At the relevant primes two and three, every constant \(v\) killed by \(p\) is attained, so the set of possible constant residues is exactly \(k[p]=p^{q-1}k\).

First, (3) implies

\[
d\alpha=0,\qquad \tau\alpha=\alpha.
\tag{6}
\]

The deck identity follows from \((\tau-1)X_1=bJ_2\). The first higher cyclic equation is \(BX_1=-bX_3\), so the induced Connes differential annihilates \([X_1]\). For the localized polynomial algebra (1), the diagonal Koszul resolution identifies Hochschild homology with exterior differential forms, and the induced Connes differential is \(d\).

For clarity, this last assertion uses the integral Koszul identification, not division by a factorial in an antisymmetrization formula. Degree-one classes are the ordinary differentials; their shuffle products represent the exterior generators in the Koszul resolution. The integral shuffle/cyclic-shuffle identity makes the induced Connes operator a graded derivation on that algebra. It sends a degree-zero function to its differential and annihilates an exact degree-one generator, which proves the assertion on all generators and their localizations. Thus (6) holds also at two and with nilpotents in \(k\).

Take the component of Laurent \(G\)-degree zero in (6). Both the de Rham differential and \(\tau\) preserve this degree, although \(\tau(d\log G)=d\log G+d\log t\). For the stated unit residue, the component has the form

\[
\alpha_0=d\log G+F(t,Z)d\log t+H(t,Z)dZ.
\tag{7}
\]

No other \(G\)-degree contributes to its closedness or invariance. Equations (6) give

\[
\partial_ZF=t\partial_tH,
\qquad F(t,Z-1)-F(t,Z)=-1,
\qquad H(t,Z-1)-H(t,Z)=0.
\tag{8}
\]

Expand at \(t=0\) using \((t-1)^{-1}=-\sum_{j\ge0}t^j\). This is an algebra map into the Laurent-series ring \(k[Z]((t))\); every element of (1) has a finite lower bound in \(t\). Let

\[
F_0(Z)=[t^0]F(t,Z)\in k[Z].
\tag{9}
\]

The constant coefficient of \(t\partial_tH\) is zero. Extracting it in (8) therefore gives

\[
F_0'(Z)=0,
\qquad F_0(Z-1)-F_0(Z)=-1.
\tag{10}
\]

Put \(h=p^{q-1}\). Since \(h^2=0\) in \(k\), the ordinary polynomial expansion gives

\[
F_0(Z+h)-F_0(Z)=hF_0'(Z)=0.
\tag{11}
\]

On the other hand, iterating the unit translation in (10) exactly \(p^{q-1}\) times gives

\[
F_0(Z+h)-F_0(Z)=h.
\tag{12}
\]

The element \(p^{q-1}\) is nonzero in \(R/p^qR\), also when \(R\) is ramified over \(p\). Equations (11)–(12) contradict one another. This proves the proposition.

For an arbitrary constant residue \(v\), replace \(1\) by \(v\) in (7) and the increment by \(-v\) in (10). There is a stronger translation consequence of \(F_0'=0\). The Hasse derivatives satisfy

\[
j\partial^{[j]}F_0=\partial^{[j-1]}F_0'=0\qquad(j\ge1).
\tag{13}
\]

The number \(p^j/j\) belongs to \(\mathbb Z_{(p)}\), hence to \(R\), for every positive integer \(j\). Multiplying (13) by that number and using the finite polynomial Taylor formula gives

\[
F_0(Z+p)-F_0(Z)
=\sum_{j\ge1}p^j\partial^{[j]}F_0=0.
\tag{14}
\]

The increment equation instead gives \(F_0(Z+p)-F_0(Z)=pv\). Thus \(pv=0\), proving the full necessary condition. This is an obstruction in the leading Hochschild class. Arbitrarily many higher \(u\)-components or a different choice of the deck homotopy cannot remove it.

Conversely, at \(p=2,3\), take the existing unit-residue deck cycle over \(R/pR\). If \(pv=0\) in \(k\), lift each of its normalized bar components arbitrarily to \(\mathcal U_q\) and multiply the entire component by \(v\). The normalized chain modules are flat over \(k\): the Laurent/localized polynomial algebra has the usual monomial and partial-fraction basis, including the scalar basis vector, and the reduced bar factors are free as well. Reduction of these modules modulo \(p\) is the normalized bar over \(R/pR\). Hence the multiplied lifts are well defined, independent of choices, because their differences lie in \(p\) times the module. The operators \(b,B,\tau\) commute with this coefficient map. Applying it componentwise to the negative cyclic cycle and its deck homotopy gives (3) with residue \(v\). No interchange of an arbitrary tensor product with an infinite completion is used. This proves the claimed exact set of residues.

In particular, for \(q=2\), the universal model can retain a selected scalar residue only after its order has dropped from \(p^2\) to at most \(p\). That is a precise loss of one prime-power digit; it does not force the surviving residue to vanish. A construction whose only required scalar residue is already killed by \(p\) is not obstructed by this proposition.

## Scope for the Tate comparison

At prime order, \(q=1\), there is no contradiction: \(F=Z^p-1\) has zero derivative and increment \(-1\), exactly as in the existing [prime-torsion lift](tate-deck-cyclic-lift.md). At quarter order, \(p=q=2\), the obstruction proves that the universal three-generator construction cannot be lifted with its full unit logarithmic residue, even by adding arbitrary \(t\)- and \(G\)-dependent scalar bar corrections and a \(dZ\)-component.

The result also applies to a proposed universal construction over \(R/p^qR[[Q]]\) with that residue: specializing \(Q=0\) would give the forbidden pair above. This is a specialization of the universal free-variable model, not an assertion that the actual nodal theta-function algebra remains free on \(t,G,Z\).

In the actual Tate diagram, \(G\) and \(Z\) are functions of a common geometric variable and satisfy additional relations. Projection to Laurent \(G\)-degree zero need not descend through those relations. A cycle in that geometric algebra therefore need not lift to the universal algebra (1), and (11) is not a nonexistence theorem for such a geometric cycle. In particular it does not contradict the existing [quarter-torsion nodal cyclic lift](torsion-cyclic-node-lift.md).

Likewise, a native coefficient connection or a nontrivial scalar gauge changes the closedness equation used in (8). Those comparisons remain open. The precise new limitation is on the universal scalar deck construction with the original constant coefficient and its prescribed logarithmic residue. To retain prime-power residue, a further construction must use additional geometric relations, different coefficient transport, or another carrier; merely extending the free three-variable bar lift is insufficient.
