# Selected spectral trace

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full for this task. This note gives a positive arithmetic refinement of [paired character spectral integrality](paired-character-spectral-integrality.md). It decomposes an actual selected pairing trace into local field traces, retains the multiplicity of every spectral orbit, and uses the local different to supply dyadic divisibility. The resulting criterion can annihilate the selected numerical trace even when the operator norm class from [paired character order](paired-character-order.md) remains nonzero. It is not a proof that that norm class descends, and it does not assert the required spectral ramification for every actual VOA base.

## Actual selected quantity

Use the actual paired base \(U\) of the spectral-integrality note:

\[
\operatorname{Rep}(U)\simeq
\mathcal C\boxtimes\mathcal C^{\mathrm{rev}},
\qquad c(U)=24n.
\tag{1}
\]

Let \(X=X(i)\) be its \(s\times s\) paired ordinary-character matrix at the elliptic point \(i\). The preceding theorem supplies

\[
\det(T-X)\in\mathbb Z[T],
\tag{2}
\]

and the entries of \(X\) are algebraic. For \(k\ge1\), every pairing \(\pi\in S_k\) over the actual base \(U^{\otimes k}\) has an eligible holomorphic endpoint \(W_\pi\), in the author completion theorem's recorded scope. Choose

\[
Y=\sum_{\pi\in S_k}c_\pi P_\pi,\qquad c_\pi\in\mathbb Z.
\tag{3}
\]

The selected elliptic value is the rational integer

\[
x_Y=\operatorname{Tr}(Y X^{\otimes k})
=\sum_\pi c_\pi Z_{W_\pi}(i)
=\sum_\pi c_\pi P_{W_\pi}(1728).
\tag{4}
\]

Thus

\[
x_Y\equiv
\sum_\pi c_\pi\dim(W_\pi)_{nk}\pmod4.
\tag{5}
\]

All endpoints here have central charge \(24nk\). Nothing in this note transfers a conclusion down to the original parameter \(n\), identifies the original holomorphic host with a pairing endpoint, or enlarges a fixed base without changing its charge.

## Spectral color coefficient

Let \(\lambda_1,\ldots,\lambda_h\) be the distinct eigenvalues of \(X\), and let \(r_a\) be the dimension of its generalized \(\lambda_a\)-eigenspace. These eigenvalues are algebraic integers. For a color multiplicity

\[
\mu=(\mu_1,\ldots,\mu_h),\qquad
\mu_a\ge0,\quad\sum_a\mu_a=k,
\tag{6}
\]

define

\[
\theta_\mu=\prod_a\lambda_a^{\mu_a}
\tag{7}
\]

and the integer

\[
A_\mu=
[t_1^{\mu_1}\cdots t_h^{\mu_h}]
\sum_{\pi\in S_k}c_\pi
\prod_{c\text{ cycle of }\pi}
\left(\sum_{a=1}^{h}r_a t_a^{|c|}\right).
\tag{8}
\]

Here a zero exponent contributes the factor one, including when \(\lambda_a=0\).

There is an exact identity

\[
\boxed{x_Y=\sum_{\mu}A_\mu\theta_\mu.}
\tag{9}
\]

This needs no diagonalizability assumption. Decompose the tensor power into the sums of tensor words with a specified color multiplicity \(\mu\). Each such sum is invariant under every tensor permutation. A tensor basis vector is fixed by \(P_\pi\) exactly when all labels along each cycle agree. Choosing its color \(a\) gives \(r_a\) choices and contributes \(t_a^{|c|}\), proving that the trace of \(Y\) on this color summand is (8).

On the same summand, \(X^{\otimes k}\) has sole eigenvalue \(\theta_\mu\), so it equals \(\theta_\mu I+N_\mu\), with \(N_\mu\) nilpotent. It commutes with \(Y\). Hence \(YN_\mu\) is nilpotent and has trace zero, proving (9). The nilpotent part of the spectral algebra therefore does not affect this selected trace.

The coefficients in (8) are ordinary integers obtained from cycle lengths and generalized multiplicities. They do not depend on a spectral eigenbasis, its denominators, or a choice of an elliptic group lattice.

## Orbit multiplicity

Fix an embedding into an algebraic closure of \(\mathbb Q_2\), and let \(E/\mathbb Q_2\) be a finite Galois splitting field for (2). Its Galois group permutes the distinct eigenvalues and preserves \(r_a\). In particular,

\[
A_{\sigma\mu}=A_\mu.
\tag{10}
\]

One color orbit contributes

\[
A_\mu\operatorname{Tr}_{L_\mu/\mathbb Q_2}(\theta_\mu),
\qquad
L_\mu=E^{\operatorname{Stab}(\mu)}.
\tag{11}
\]

The field \(L_\mu\) can be strictly larger than \(\mathbb Q_2(\theta_\mu)\). In terms of the latter field, (11) is

\[
A_\mu[L_\mu:\mathbb Q_2(\theta_\mu)]
\operatorname{Tr}_{\mathbb Q_2(\theta_\mu)/\mathbb Q_2}
(\theta_\mu).
\tag{12}
\]

The integer factor in (12) must be retained; it can itself supply dyadic divisibility.

It is convenient to combine all equal product eigenvalues before applying arithmetic. Let \(\Theta\) be the set of distinct values \(\theta_\mu\), and put

\[
B_\theta=\sum_{\mu:\theta_\mu=\theta}A_\mu\in\mathbb Z.
\tag{13}
\]

This sum retains both the orbit multiplicity in (12) and cancellation between different color types with the same product. The integer \(B_\theta\) is constant on a Galois orbit of \(\theta\). Taking one representative of each orbit gives

\[
\boxed{
x_Y=\sum_{[\theta]}B_\theta
\operatorname{Tr}_{L_\theta/\mathbb Q_2}(\theta),
\qquad L_\theta=\mathbb Q_2(\theta).
}
\tag{14}
\]

The term \(\theta=0\) contributes zero and will be omitted below. Only the characteristic polynomial and the permutation combination enter this formula. No Galois descent of the joint \(X,S\)-eigenbasis, or of the distribution of elliptic eigenvalues inside a spectral block, is asserted.

## Trace ideal theorem

For a representative \(\theta\ne0\), let \(\mathcal O_\theta\) be the ring of integers of \(L_\theta\), let \(\mathfrak P_\theta\) be its maximal ideal, and normalize \(v_\theta(\mathfrak P_\theta)=1\). Write

\[
e_\theta=v_\theta(2),\qquad
\mathfrak D_{L_\theta/\mathbb Q_2}
=\mathfrak P_\theta^{d_\theta},
\qquad
b_\theta=v_2(B_\theta),\quad
r_\theta=v_\theta(\theta).
\tag{15}
\]

Terms with \(B_\theta=0\) may be discarded. Integrality of the spectral roots gives \(r_\theta\ge0\).

For every integer \(r\),

\[
\boxed{
\operatorname{Tr}_{L_\theta/\mathbb Q_2}
(\mathfrak P_\theta^r)
=2^{\lfloor(r+d_\theta)/e_\theta\rfloor}\mathbb Z_2.
}
\tag{16}
\]

Here is a proof fixing the precision. The inverse different is defined by

\[
\mathfrak D^{-1}
=\{z:\operatorname{Tr}(z\mathcal O_\theta)\subset\mathbb Z_2\}
=\mathfrak P_\theta^{-d_\theta}.
\tag{17}
\]

Since \(\mathfrak P_\theta^r\) is an \(\mathcal O_\theta\)-ideal, its trace is contained in \(2^a\mathbb Z_2\) exactly when

\[
\mathfrak P_\theta^r
\subset 2^a\mathfrak D^{-1}
=\mathfrak P_\theta^{ae_\theta-d_\theta}.
\tag{18}
\]

The largest such integer \(a\) is \(\lfloor(r+d_\theta)/e_\theta\rfloor\). Every nonzero \(\mathbb Z_2\)-ideal is determined by that largest exponent, proving (16).

Combining (14) and (16) gives a new sufficient criterion for the actual selected endpoints:

\[
\boxed{
b_\theta+
\left\lfloor\frac{r_\theta+d_\theta}{e_\theta}\right\rfloor
\ge2
\quad\text{for every contributing }[\theta]
\quad\Longrightarrow\quad
\sum_\pi c_\pi\dim(W_\pi)_{nk}\equiv0\pmod4.
}
\tag{19}
\]

This is a lower bound on each spectral contribution; cancellation between different orbits can give divisibility even when one of these inequalities fails. It uses neither the global matrix conductor nor preservation of a chosen projective elliptic block.

The mechanism has two independent sources of improvement. A nonunit spectral product contributes \(r_\theta>0\). Ramification contributes the different exponent \(d_\theta\). For a unit product, \(d_\theta\ge e_\theta\) forces its field trace to be even; \(d_\theta\ge2e_\theta\) forces it to be divisible by four before the coefficient \(B_\theta\) is used. For an unramified field \(d_\theta=0\), no such automatic gain follows for a unit product. Even extension degree by itself does not imply that the full integral trace ideal is even.

For a concrete local-algebra illustration, take \(\pi^4=2\), \(L=\mathbb Q_2(\pi)\), and \(\mathcal O_L=\mathbb Z_2[\pi]\). The Eisenstein uniformizer gives \(e_L=4\), while its power basis has \(\operatorname{Tr}(1)=4\) and \(\operatorname{Tr}(\pi^j)=0\) for \(1\le j\le3\). Hence \(\operatorname{Tr}(\mathcal O_L)=4\mathbb Z_2\). The unit \(\theta=1+\pi\) generates the same field and has trace four, so this spectral field kills its entire integral contribution modulo four even when \(B_\theta\) is odd. This illustrates the arithmetic criterion and does not assert a VOA realization of that spectral block.

## Exact selected trace functional

There is an exact version independent of the particular element \(\theta\). Form the product of maximal integral spectral orders

\[
\widetilde{\mathscr A}
=\prod_{[\theta]}\mathcal O_\theta
\tag{20}
\]

and the integral functional

\[
\ell_Y((a_\theta)_\theta)
=\sum_{[\theta]}B_\theta
\operatorname{Tr}_{L_\theta/\mathbb Q_2}(a_\theta).
\tag{21}
\]

Its value on the spectral coordinate \((\theta)_\theta\) is \(x_Y\). By (16), its image ideal is exactly

\[
\boxed{
\ell_Y(\widetilde{\mathscr A})
=2^{\nu_Y}\mathbb Z_2,\qquad
\nu_Y=
\min_{[\theta]}
\left\{
b_\theta+
\left\lfloor\frac{d_\theta}{e_\theta}\right\rfloor
\right\}.
}
\tag{22}
\]

If every \(B_\theta\) is zero, the image is zero and \(\nu_Y=\infty\). Otherwise, the minimum is exact because the product order permits a test element supported in one field factor, and (16) is an equality of ideals.

Thus the class of the selected trace functional in \(\operatorname{Hom}_{\mathbb Z_2}(\widetilde{\mathscr A},\mathbb Z_2/4)\) vanishes exactly when \(\nu_Y\ge2\). This can occur without annihilating the operator class in a conjugation-norm quotient. Condition (19) is sometimes stronger for the particular coordinate \((\theta)_\theta\), since it also uses the valuations \(r_\theta\).

The remaining precision is finite and explicit. If \(b_\theta\ge2\), discard that orbit modulo four. Otherwise set

\[
h_\theta=
\max\{0,(2-b_\theta)e_\theta-d_\theta\}.
\tag{23}
\]

If \(h_\theta=0\), its entire integral field factor contributes zero modulo four. If \(h_\theta>0\), its contribution is determined by

\[
\theta\bmod\mathfrak P_\theta^{h_\theta},
\qquad
2^{-b_\theta}B_\theta\bmod2^{\,2-b_\theta},
\tag{24}
\]

using the well-defined trace map

\[
\mathcal O_\theta/\mathfrak P_\theta^{h_\theta}
\longrightarrow
\mathbb Z_2/2^{\,2-b_\theta}.
\tag{25}
\]

The exponent \(h_\theta\) is the smallest nonnegative exponent for which the whole ideal \(\mathfrak P_\theta^{h_\theta}\) is killed by this trace map. This follows directly from the equality (16), rather than an unspecified denominator estimate. Summing these finitely many residues gives an exact test for \(x_Y\bmod4\), with cross-orbit cancellation retained.

## Polynomial implementation and discriminant boundary

The product-spectrum polynomial

\[
F_k(T)=\det(T-X^{\otimes k})
\tag{26}
\]

belongs to \(\mathbb Z[T]\). Its coefficients are integral symmetric polynomials in the eigenvalues of \(X\), with their algebraic multiplicities, and (2) gives integrality over \(\mathbb Z\). Factor \(F_k\) over \(\mathbb Q_2\) into distinct monic irreducible factors \(g\), ignoring their powers for the moment. Every \(g\) has coefficients in \(\mathbb Z_2\). The integer \(B_\theta\) from (13) is constant on the roots of \(g\); denote it by \(B_g\). If

\[
g(T)=T^{d_g}+a_gT^{d_g-1}+\cdots,
\tag{27}
\]

then (14) becomes the exact finite formula

\[
\boxed{x_Y=-\sum_g B_g a_g.}
\tag{28}
\]

The multiplicity of an irreducible factor in \(F_k\) is not an extra factor to insert in (28): it has already been accounted for by the generalized multiplicities and the coefficients \(B_g\). For \(Y=I\), \(B_g\) is precisely that multiplicity.

Thus exact local spectral factorization and the integer color coefficients determine the selected value modulo four from the next-leading coefficients \(a_g\bmod4\). This does not assert that factorization of \(F_k\bmod4\) alone identifies the characteristic-zero irreducible factors, particularly when factors collide modulo two. The positive content of (19) and (22) is that suitable valuation or ramification data force divisibility before those individual residues are known.

The different in (15) is the field different of the maximal order. A nonunit discriminant of the polynomial \(g\) can also arise from the index of \(\mathbb Z_2[\theta]\) in \(\mathcal O_\theta\). It cannot be substituted uncritically for \(d_\theta\). If \(\mathcal O_\theta=\mathbb Z_2[\theta]\) is established, the inverse different is generated by \(g'(\theta)^{-1}\), and \(d_\theta=v_\theta(g'(\theta))\). Otherwise one must account for the order index or compute the maximal-order trace pairing. Formula (28) remains valid without any maximal-order computation.

## Relation to the selected norm obstruction

The [Perron spectral norm obstruction](perron-spectral-norm-obstruction.md) can leave a nonzero norm class on an individual spectral line, including on an actual Perron line. The present theorem does not contradict it. An operator norm certificate demands an integral preimage for the operator on the chosen lattice. Equations (14)–(25) instead evaluate one integral spectral trace functional, sum its Galois orbit with the correct multiplicity, and use the trace ideal of the local field. This arithmetic image can vanish while the operator class remains nonzero.

Consequently there is a concrete positive target beyond the general conductor bound: determine enough of the actual product spectrum to verify (19), or compute only the residual field traces specified in (23)–(25). Wild spectral ramification, a nonunit spectral product, and an even orbit coefficient each reduce the required precision. None is proved to occur uniformly for the desired endpoints. The construction still starts from an actual paired conformal base, and its tensor-power endpoints have the charge stated in (4)–(5).

No family scan, new lattice-existence argument, independent proof audit, status/result edit, or commit was performed.
