# Effective central charge under conformal extension

## Result

Let \(U\subset W\) be a full conformal inclusion of strongly rational complex VOAs, with the definition of strong rationality in the [problem statement](../input/01-lin-pei-divisibility.md). Then

\[
h_{\min}(U)=h_{\min}(W),
\qquad
c_{\mathrm{eff}}(U)=c_{\mathrm{eff}}(W).
\]

Here the minimum ranges over the lowest conformal weights of all irreducible modules, and \(c_{\mathrm{eff}}(X)=c_X-24h_{\min}(X)\). The central charges agree because the inclusion preserves the conformal vector.

Consequently, if \(W\) is holomorphic, then every irreducible \(U\)-module has nonnegative conformal weight. Moreover, the vacuum column of the modular \(S\)-matrix of \(U\) is strictly positive. This conclusion does **not** assert that every non-vacuum module has strictly positive weight, and it does not establish analytic unitarity of \(U\) or \(W\).

This is a structural obstruction to a counterexample construction. A strongly rational CFT-type seed with a negative-weight irreducible module cannot be completed to a holomorphic CFT-type VOA through a finite full conformal extension, even after tensoring with arbitrary strongly rational CFT-type companions. The argument is a consequence of standard modularity and Gannon's minimal-primary observation; no novelty claim is made.

## Hypothesis

The proof uses the following established input.

* Huang's [*Vertex operator algebras and the Verlinde conjecture*, arXiv:math/0406291v3](https://arxiv.org/html/math/0406291v3), Introduction and §5, applies to simple, self-contragredient, rational, \(C_2\)-cofinite VOAs of CFT type. It gives the Verlinde diagonalization and symmetry of \(S\). Its Introduction also explicitly records linear independence and modular transformation of the **full one-point trace maps**, as proved by Zhu and Dong–Li–Mason. Ordinary characters need not be linearly independent.
* The module category is a semisimple modular tensor category under these hypotheses. See also McRae, [*On rationality for \(C_2\)-cofinite vertex operator algebras*, arXiv:2108.01898v3](https://arxiv.org/html/2108.01898v3), Introduction, for the current statement of Huang's theorem. The hypotheses do not include unitarity or positivity of non-vacuum conformal weights.
* Gannon, [*Comments on nonunitary conformal field theories*, arXiv:hep-th/0305070v1](https://arxiv.org/html/hep-th/0305070v1), §3, Definition 3 and Fact 2, shows that the unique strictly positive \(S\)-column labels a module of minimum conformal weight. His proof explicitly permits several modules with that minimum. Only finite modular data, Verlinde's formula, and positivity of character coefficients enter this observation.

The last statement therefore applies to the specified strongly rational complex VOA class, rather than requiring a separately constructed physical RCFT. To make the matrix hypothesis explicit, the unitarity of the numerical \(S\)-matrix follows algebraically from the preceding modular-data properties; it does not mean the VOA has a positive Hermitian form.

Indeed, the real fusion matrices satisfy \(N_a^{\mathsf T}=N_{a^*}\), so they form a commuting family of normal matrices. The columns of \(S\) are common eigenvectors with pairwise distinct joint eigenvalues, hence \(D=S^\dagger S\) is positive diagonal. Symmetry of \(S\), the identity \(S^2=C\) for the contragredient permutation, and \(S_{0i}\ne0\) imply \(D_i=D_0\) for every \(i\): transpose \(\overline S=DCS\) and compare its \((0,i)\)-entry. Finally \(|\det S|^2=1\) implies \(D=I\).

## Branching identity

Write \(M_i\) for the irreducible \(U\)-modules and \(N_a\) for the irreducible \(W\)-modules. Their restrictions have finite decompositions

\[
N_a\!\downarrow_U\cong\bigoplus_i B_{ai}M_i,
\qquad B_{ai}\in\mathbb Z_{\ge0}.
\]

Finiteness follows from rationality of \(U\), its finite set of simple modules, and finite-dimensional homogeneous subspaces: the multiplicity of each simple module is bounded by the dimension at its lowest conformal weight.

For \(u\in U\), the full trace functions satisfy

\[
F^W_a(u,\tau)=\sum_i B_{ai}F^U_i(u,\tau).
\]

Since the conformal vectors agree, the coordinate-change factor in the modular transformation is the same on both sides. Transforming this equality by \(S\) and using linear independence of the \(U\) one-point trace maps gives

\[
\boxed{B S_U=S_W B.}
\]

This derivation avoids any inference from equality of ordinary characters alone. Alternatively, independence of the full trace maps can be seen by taking the least exponent in a proposed linear relation and choosing an element of the semisimple Zhu algebra that projects onto the top space of one selected simple module.

## Proof

Let \(o\) be the label of the strictly positive column of \(S_U\). Gannon's result gives

\[
(S_U)_{io}>0\quad\text{for every }i,
\qquad h_o=h_{\min}(U).
\]

The vacuum row of \(B\) is nonzero. Therefore

\[
(B S_U)_{0o}=\sum_i B_{0i}(S_U)_{io}>0.
\]

If column \(o\) of \(B\) were zero, the branching identity would make the same entry \((S_WB)_{0o}\) zero. Thus \(M_o\) occurs in the restriction of some \(N_a\). Its lowest vector is a vector of \(N_a\), so

\[
h_{\min}(W)\le h_a\le h_o=h_{\min}(U).
\]

Conversely, the top space of each \(N_a\) is contained in its restriction to \(U\); its lowest weight is therefore the lowest weight of at least one constituent \(M_i\). Hence \(h_{\min}(U)\le h_{\min}(W)\). This proves equality, and equality of effective central charges follows.

If \(W\) is holomorphic, its minimum module weight is zero. Thus \(h_o=0\), and \(M_o\) occurs in \(W\) itself. The copy of \(U\) already accounts for the one-dimensional space \(W_0\). CFT type therefore forces \(o=0\). By definition of \(o\), the vacuum column of \(S_U\) is strictly positive.

For the holomorphic case alone, the same proof is especially short. With branching row \(m\), one has \(mS_U=m\), because the one-dimensional modular \(S\)-representation of \(W\) equals \(+1\). Thus \(m_o=\sum_i m_i(S_U)_{io}>0\), and CFT type forces \(h_o=0\) and \(o=0\).

## Construction consequence

For a tensor product of strongly rational CFT-type VOAs,

\[
h_{\min}(U_1\otimes\cdots\otimes U_r)
=\sum_j h_{\min}(U_j).
\]

Every summand is at most zero, since each factor has its vacuum module. If the tensor product has a strongly rational holomorphic full conformal extension, the preceding result makes the sum zero. Consequently every factor has minimum zero. Adding a companion cannot offset a negative minimum.

For example, a nonunitary Virasoro minimal model \(\operatorname{Vir}_{p,q}\), with coprime \(p,q\ge2\) and \(|p-q|>1\), has

\[
h_{\min}=\frac{1-(p-q)^2}{4pq}<0.
\]

The formula is recorded in Dong–Mason, [*Rational Vertex Operator Algebras and the Effective Central Charge*, arXiv:math/0201318v1](https://arxiv.org/html/math/0201318v1), §4, example (e). Thus no tensor product containing such a factor can enter the proposed construction with strongly rational CFT-type companions. This conclusion concerns the construction mechanism as a whole, rather than individual central charges or arithmetic tests.

Likewise, suppose a strongly rational holomorphic VOA has a conformal pair \(U,C\) such that \(U\otimes C\) embeds fully and both factors are strongly rational of CFT type. Then both factors have minimum module weight zero. A proposed nonunitary minimal-model factor with negative minimum therefore requires failure of at least one of those hypotheses for the companion or the embedding.

The obstruction is stable along any finite chain of full conformal inclusions whose stages satisfy the stated strongly rational hypotheses, in either direction. Stages with negative vacuum degrees are outside those hypotheses; applying the argument to such a stage requires its modular-data and trace-independence results to be established separately. It would be incorrect to include them automatically merely because they are called regular or self-dual.

## Limit

No counterexample to Lin–Pei divisibility is produced. The result eliminates a broad proposed realization mechanism: start with genuinely nonunitary rational seeds exhibiting negative module weights, tensor with rational companions, and seek a holomorphic CFT-type extension or rational coset pairing. It leaves open the construction of a nonunitary holomorphic VOA itself, or of seeds with nonnegative module weights and positive vacuum \(S\)-column but without analytic unitarity.

The exact conclusion is nonnegativity of all irreducible module weights. An additional non-vacuum module of weight zero that does not occur in the holomorphic extension is not excluded by this proof.
