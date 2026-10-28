# The integral source at a separating genus-two node

Seventh-batch exploration, 2026-10-28. The accepted global integral primal elliptic evaluator is the starting point. This note constructs the actual relative source of the selected separating contraction \(\mathcal T_2=nD^2/12\), gives a geometric extension criterion, and determines the degrees in the proposed elliptic odd-pairing argument. Its new derivations await independent review. No integral genus-two vacuum section or vanishing of the selected residue is proved.

## Literal mixed sewing

Let \(S\) be the accepted full-coordinate integral conformal seed over a DVR \(R\), and let \(K=\operatorname{Frac}(R)\). On two elliptic components, use the globally integral primal maps \(\sigma_i\) of [selected-dual-residue.md](selected-dual-residue.md#primal-extension-to-a-good-elliptic-curve). In integral local state and Hodge frames, their restrictions to grade \(r\) are ordinary functionals

\[
\alpha_{i,r}:S_r\longrightarrow A,
\]

where \(A\) is the integral coefficient algebra of the chosen product chart. Fix an integral basis of \(S_r\) and its Gram matrix \(G_r\). The ordinary coevaluation is integral in \(S_r\otimes S_r^*\), but sewing to a second physical primal insertion uses the inverse invariant pairing. Its actual generic coefficient is

\[
c_r=\alpha_{1,r}^{\mathsf t}G_r^{-1}\alpha_{2,r}.
\]

The two functionals are integral; no conclusion about \(c_r\) is included in that statement. Put

\[
Q_r=S_r^\#\simeq S_r^*,\qquad
\mathfrak D_r=Q_r/S_r,
\qquad
u_{i,r}=B_r^{-1}\alpha_{i,r}\in Q_r\otimes_RA.
\]

The equality \(Q_r\simeq S_r^*\) uses the generic invariant form to realize the ordinary algebraic dual as a lattice in \(V_r\); it does not identify \(Q_r\) with \(S_r\). The exact residue is the base change of the original discriminant linking form:

\[
\boxed{c_r\bmod A=b_r([u_{1,r}],[u_{2,r}]).}
\tag{1}
\]

Changing either physical dual vector by a primal vector changes the pairing by an integral element. Thus (1) is independent of basis and of integral representatives.

## An actual two-current source for the selected coefficient

This residue has a construction using the full current complexes, beyond the displayed Gram matrix. For finite Tate jets \(A_i=R[q_i]/(q_i^{N_i+1})\), retain the actual complexes \(\mathsf C_i(S)\), \(\mathsf C_i(Q)\), and \(\mathsf C_i(Q/S)\) from [dual-node-evaluation.md](dual-node-evaluation.md). Their derived triangle and evaluator morphism are

\[
\begin{array}{ccccc}
\mathsf C_i(S)&\longrightarrow&\mathsf C_i(Q)&\longrightarrow&\mathsf C_i(Q/S)\\
\downarrow\pi_i&&\downarrow\pi_i^\#&&\downarrow\beta_i\\
A_i&\longrightarrow&K\otimes_RA_i&\longrightarrow&(K/R)\otimes_RA_i.
\end{array}
\tag{2}
\]

The coefficient modules retain their original actions, and each complex uses all global currents. The integral tensor

\[
\Omega_r=\sum_a v_a\otimes v^a
\in S_r\otimes_RQ_r
\tag{3}
\]

is inserted into degree zero of the two current complexes. Projecting its second factor to \(Q/S\) gives a specific class for the product of the first primal evaluator and the second relative evaluator. Formula (1) is exactly the evaluation of this class by \(\pi_1\otimes\beta_2\), after restoring the two raw trace normalizations. This defines a relative source with the literal mixed coevaluation; an integral genus-two factorization isomorphism is not being asserted.

For the selected term, take \(r=2\), \(N_i\ge n\), and extract the original coefficient of \(q_1^n\) from the first raw trace. The resulting integral functional on \(M=S_2\) is

\[
\alpha_n(a)=\operatorname{Tr}_{V_n}o(a),
\]

so its partial contraction with (3) is the actual complete trace state:

\[
(\alpha_n\otimes1)\Omega_2
=\tau_n=\frac D{12}\omega=D e,
\qquad e=\frac\omega{12}.
\tag{4}
\]

Use the accepted bounded coordinate-compatible module \(L_e\) and quotient \(E_e=L_e/S\), with \(12E_e=0\), from [selected-dual-residue.md](selected-dual-residue.md). Equation (4) shows that this selected contraction lies in that actual module, even though arbitrary sewing states would require the whole physical dual. Applying the second relative evaluator and the raw coefficient functional

\[
\ell_n(f)=[q_2^n]\bigl(P(q_2)f(q_2)\bigr),
\qquad P(q)=\sum_{m\ge0}(\dim V_m)q^m,
\]

gives

\[
\boxed{
\ell_n\beta_2([\tau_n])
=D\,\ell_n\beta_2([e])
=\frac{nD^2}{12}\pmod R.
}
\tag{5}
\]

The factor \(P\) restores the raw trace from the vacuum-normalized evaluator. Likewise, if one starts with the global Hodge map \(\sigma\), the factor \(\prod_{m\ge1}(1-q^m)^{24n}\) is removed before this coefficient extraction. That factor and its inverse are integral. Neither normalization is silently discarded.

Pulling back the actual coefficient Bockstein along the mark \(D[e]\), instead of \([e]\), yields

\[
\boxed{
0\longrightarrow Ru\longrightarrow
\frac{Ru\oplus Rz}{(12z-nD^2u)}
\longrightarrow R/12R\longrightarrow0.
}
\tag{6}
\]

Its extension class is \(nD^2\bmod12R\). It splits exactly when \(\mathcal T_2\in R\). This is a weaker selected extension than the Lin–Pei extension with coefficient \(nD\), and is sourced by two elliptic current evaluators and the original mixed propagator. It is not deduced from generic rank one.

The normalized Hodge genus-two partition section may require a further transition from the sewing trivialization to a Hodge trivialization. No unproved integrality of that transition, nor an identification of an individual period coefficient with (5), is used here.

## The elliptic trace marks have different degrees

The suggestion that \(b(t,t)\) might be an odd self-pairing can be decided on the actual finite geometric complex. Let \(b_M:M\to M^*\) be the original invariant-form map. The explicit residue contraction of [integral-elliptic-duality.md](integral-elliptic-duality.md#an-integral-contraction) reduces the elliptic Gram cone to

\[
\left[M\xrightarrow{b_M}M^*\right]
\;\oplus\;
\left[M\xrightarrow{b_M}M^*\right][-1],
\tag{7}
\]

where the first two-term complex has cohomological degrees \(-1,0\). Consequently its cohomology is one copy of \(\mathfrak D_2\) in degree zero and a second copy in degree one.

The two trace marks computing (5) are

\[
t^{(0)}=[b_M(\tau_n)\otimes1]\in H^0,
\qquad
t^{(1)}=[b_M(\tau_n)\otimes z^{-1}]\in H^1.
\tag{8}
\]

Their cross-degree residue is

\[
\operatorname{Res}_P
\left(b_M(\tau_n)(b_{M,K}^{-1}b_M(\tau_n))z^{-1}\eta\right)
=B(\tau_n,\tau_n)
=\mathcal T_2.
\tag{9}
\]

The notation \(b_M(\tau_n)\) in (8) means the integral functional \(B(\tau_n,-)\in M^*\); \(\tau_n\) need not lie in \(M\). The normalization \(\operatorname{Res}(z^{-1}\eta)=1\) is the original integral residue normalization.

Thus the repeated state label \(t\) does not make (9) the self-pairing of one odd cohomology class. Interchanging degrees zero and one has Koszul sign \((-1)^{0\cdot1}=+1\). The cup-square of a degree-one class belongs to degree two and vanishes for a different reason; it is not (9). Therefore this source does not give \(2\mathcal T_2=0\) in \(K/R\), even at a prime over three where two is a unit. Any antisymmetrization must retain both degree copies and its contact terms; forgetting one copy changes the selected observation.

There is also a concrete obstruction to identifying these two representatives by an unmarked geometric homotopy. The principal part \(z^{-1}\) has residue one, while every principal part of a global function has residue zero against \(\eta\). Thus multiplication by the residue representative is not a homotopy supplied by the integral elliptic principal-part complex. A new full-current relation could still change the marked class after imposing the VOA Ward relations; it must supply that relation explicitly, with the residue contact retained.

## What a separating expansion principle would prove

The genus-one denominator-removal argument does generalize geometrically, but its hypothesis is a full formal expansion, not only the separating value.

**Formal extension criterion.** Let \(X/R\) be a noetherian quasi-compact quasi-separated scheme or Deligne–Mumford stack, flat over \(R\) with integral special fiber, and let \(\mathcal E\) be finite locally free. Let \(D\subset X\) be a horizontal effective Cartier divisor whose special fiber is nonempty. Suppose an actual generic global section \(s_K\) has an integral pullback to the formal completion along \(D\). Then \(s_K\) extends uniquely to \(H^0(X,\mathcal E)\).

Here one can use an integral atlas and its formal completion; no stabilizer averaging is required. As in [primal-q-expansion.md](primal-q-expansion.md), first clear a globally bounded power \(\pi^N\) and take \(N\) minimal. If \(N>0\), the reduction of \(\pi^Ns_K\) vanishes on the formal completion of \(D_k\). At a point of \(D_k\), the Krull intersection theorem makes its germ zero. It therefore vanishes on a nonempty open subset of the integral special fiber, and hence everywhere. Dividing globally by \(\pi\) contradicts minimality. This proves the criterion.

For \(X=\overline{\mathcal M}_{2,R}\), these are the usual stable-curve deformation hypotheses. The stack is smooth and proper over \(\mathbb Z\); see [Stacks, Theorem 109.25.3](https://stacks.math.columbia.edu/tag/0E9C). Geometric irreducibility of its fibers is the stable-curve irreducibility theorem of [Deligne–Mumford](https://www.numdam.org/item/PMIHES_1969__36__75_0/). A formal separating chart retains both elliptic moduli and the transverse smoothing parameter. The latter is indispensable: the pullback at \(t=0\) only gives the integral product \(f_V\boxtimes f_V\).

If \(X\) is proper and \(D_k\) is an effective Cartier divisor, a finite but possibly ineffective jet bound also exists for each fixed \(\mathcal E\). Indeed, the finite-dimensional spaces

\[
H^0(X_k,\mathcal E_k(-mD_k))
\]

form a decreasing sequence with zero intersection. Hence they vanish for \(m\) sufficiently large. Integrality of the normal expansion through that order then suffices for the same minimal-denominator proof. This observation reduces full arithmetic extension to finitely many normal coefficients at a fixed weight, but does not make the mixed contractions in those coefficients integral.

The boundary restriction alone has no such property. For example, whenever an integral global section \(H\in H^0(X,\mathcal E(-D))\) is primitive as a section of \(\mathcal E\), the generic section \(H/\pi\) has zero separating restriction but fails to extend integrally. In genus two there are genuine characteristic-zero sections vanishing on the separating divisor: the Igusa cusp form \(X_{10}\), multiplied by \(X_4^2X_6\), has weight \(24\) and vanishes there. The identity \(W(X_{10})=0\) is recorded in [Kikuta–Takemori, arXiv:1508.01610v1, §4.3](https://arxiv.org/html/1508.01610v1#S4.SS3). After clearing its bounded vertical denominator minimally, it provides such an integral primitive \(H\) for \(\mathcal E=\lambda^{24}\). This is an obstruction to an extension argument using only the boundary value; it is not a claimed alternative partition function with the same complete one-point OPE data.

There is a sharper finite-jet statement in the Siegel Fourier lattice. For an integral weight-\(12n\) form \(G\), [Kikuta–Takemori, Proposition 4.10](https://arxiv.org/html/1508.01610v1#S4.SS4) gives, at two and three,

\[
W(G)\equiv W''(G)\equiv0\pmod\pi
\quad\Longrightarrow\quad
\overline G=\overline X_{10}^{\,2}\,\overline H,
\qquad \operatorname{wt}(H)=12n-20.
\tag{10}
\]

Here \(W''\) is their second period Taylor coefficient, with their normalization. Suppose \(F_K\) has bounded Fourier denominators and both \(W(F_K)\) and \(W''(F_K)\) are integral. Applying (10) to a minimally cleared \(\pi^NF_K\) shows where any remaining denominator must live. For weight \(12\), the right side is zero and hence \(F_K\) is integral. In weight \(24\), the right side can contain \(\overline X_{10}^{\,2}\overline X_4\), so those two jets do not complete the argument. This is a conditional modular statement; it does not identify \(W''\) with the uncorrected contraction (5).

## Arithmetic finiteness does not yet supply this source

The relevant current-construction input is [Griffin, *Conformal blocks for modular vertex algebras*, arXiv:2609.38376v1, 29 September 2026](https://arxiv.org/html/2609.38376v1). Its §9.1 proves finiteness over the coefficient field under modular \(C_2\)-cofiniteness and hypotheses on the inserted modules. Its §9.2 retains strong identity equations as the criterion for smoothing. The accepted seed does not automatically satisfy these arithmetic hypotheses at two or three.

There are two separate interfaces. The existing character-preserving arithmetic specialization controls characteristic-zero \(C_2\)-cofiniteness; it does not prove the required finiteness for the fixed integral reduction. Furthermore, the actual dual module cannot simply be substituted for the primal vacuum module in a theorem requiring generation by degree zero. Since \(Q_0=R\mathbf1\), the submodule of \(Q=S^\#\) generated by its degree-zero vacuum is exactly \(S\). If \(Q\ne S\), it is not the whole dual. The bounded module \(L_e\), generated by \(S\) and the explicit positive-weight insertion \(e\), is the smaller source actually needed for (5).

Even an arithmetic coherence theorem would leave the normalization problem visible in (6). To prove the selected square condition, the useful additional theorem must force the displayed Bockstein to split, or give an equivalent vanishing of the relative evaluator on the mark \(D[e]\). It need not establish a perfect Gram pairing or integrality of every dual evaluation.

## Source boundary

The complex analytic factorization theorem and the accepted generic holomorphic vacuum line identify the generic sewing source. An integral extension at the node must retain the mixed coefficient modules, all current relations, and the physical normalization. Neither a perfect seed nor characteristic-zero rank one is used to declare an integral contraction.

The stronger assertion that every actual normalized genus-two partition function has integral Fourier coefficients is [disproved in the companion calculation](genus-two-selected-integrality.md); the selected extension (6) remains open.
