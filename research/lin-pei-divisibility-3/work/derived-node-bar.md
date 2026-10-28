# A derived node complex carrying the marked trace class

The full integral mode-transition bimodules give a derived source for the actual trace discriminant. Its relative cone carries the marked identity in degree zero, retains ordinary Zhu torsion and higher \(\operatorname{Tor}\), and maps by the complete VOA trace-state formula to the finite grade-two discriminant complex. Holomorphicity makes this **full** cone generically acyclic. It does not annihilate its integral homology.

The construction supplies a pairing on the marked degree-zero quotient and an explicit conformal bar identity. The latter is an inner-commutator homotopy: its two energy shifts cancel. No integral relation killing \(nt_n\), or its secondary quadratic value, has been obtained.

## Coefficient and source boundary

Use a number-field representative with the same character and a conformal DVR seed \(S\) from [arithmetic specialization](arithmetic-finite-presentation.md) and [the integral seed theorem](conformal-dvr-seed.md). Write \(R\) for the DVR, \(K\) for its fraction field, and
\[
A=A_0(S),\qquad \varepsilon:A\longrightarrow R
\]
for the ordinary integral Zhu algebra and its action on \(S_0=R\mathbf1\). The vacuum splits \(\varepsilon\). Consequently
\[
A=R\oplus I,\qquad I=\ker\varepsilon.
\tag{1}
\]
The generic target is holomorphic, so
\[
A\otimes_RK=K,\qquad I\otimes_RK=0.
\tag{2}
\]
Thus \(I\) is torsion; it need not have a uniform annihilator or be a finite \(R\)-module. The existing [conformal Zhu obstruction](arithmetic-descent.md#unbounded-conformal-zhu-torsion) forbids discarding this torsion.

The ordinary integral mode quotients and bimodules below use algebraic residue presentations with integer binomial coefficients, as in [Dong–Jiang, arXiv:math/0601626v1, §2](https://arxiv.org/html/math/0601626v1). Flat localization commutes with the spans of these relations. No commutation of localization with an infinite product completion is being presumed. The coordinate action under construction elsewhere is relevant to a later geometric comparison, but the chain complexes here only require their algebraic mode actions.

[Nafcha I, arXiv:2603.30037v2, Theorem 1.3](https://arxiv.org/html/2603.30037v2) proves nodal gluing over a derived chiral Zhu algebra. [Nafcha II, arXiv:2606.13986v1, Theorem 1.1 and §1.1](https://arxiv.org/html/2606.13986v1) works over an algebraically closed characteristic-zero field and identifies **zeroth homology** with ordinary Zhu and mode-transition objects. It does not identify the whole derived chiral Zhu algebra with \(A_0(V)\). The source below is therefore an integral algebraic node candidate, not a claimed mixed-characteristic version of Nafcha’s geometric theorem.

[Griffin, arXiv:2609.38376v1, §2.3 and §9.2](https://arxiv.org/html/2609.38376v1) retains strong mode-transition identities as smoothing hypotheses over algebraically closed fields. Those identities are not presumed here.

## Full puncture bimodule

Set
\[
U_n=A_{n,0}(S),\qquad Q_n=A_{0,n}(S),\qquad P=S_n.
\]
Here \(U_n\) is a right \(A\)-module and \(Q_n\) a left \(A\)-module. They are the full mode quotients, before passing to their physical vacuum images. Actual actions give
\[
U_n\longrightarrow P,\qquad u\longmapsto u\mathbf1,
\]
\[
Q_n\longrightarrow P^*,\qquad
q\longmapsto\bigl(v\mapsto \text{the vacuum coefficient of }qv\bigr).
\tag{3}
\]
Their images are \(P\) and \(\beta(P)\), respectively, where
\[
\beta(v)=B(v,-)\in P^*.
\]
The second assertion retains every divided-\(L_1\) term of the invariant adjoint and was proved using actual words in [modular-mode-transition.md](modular-mode-transition.md).

Composition defines an \(A\)-balanced map
\[
U_n\otimes_AQ_n\longrightarrow E_n:=\operatorname{End}_R(P).
\tag{4}
\]
Its image is exactly
\[
\mathcal J_n=P\otimes_R\beta(P)\subset E_n.
\tag{5}
\]
Both maps in (3) are surjective onto their stated images, and the right and left \(A\)-actions there factor through \(\varepsilon\). Thus the image in (4) is the entire module (5), not just a chosen collection of paths.

## The bar complex with nonflat coefficient algebra

The ordinary two-sided bar expression
\[
U_n\otimes_R A^{\otimes_Rr}\otimes_RQ_n
\]
is a chain complex, but without \(R\)-flatness hypotheses it is not automatically a model for the absolute derived tensor product. In particular, replacing \(A\) by \(R\oplus I\) and using \(I^{\otimes r}\) would retain some torsion while potentially missing its derived tensor contributions.

Choose an augmented semifree differential graded \(R\)-algebra resolution
\[
\mathcal A\twoheadrightarrow A,
\]
with degreewise free \(R\)-modules, and compatible semifree right and left module resolutions
\[
\mathcal U_n\longrightarrow U_n,\qquad
\mathcal Q_n\longrightarrow Q_n.
\]
These can be constructed by adjoining degree-zero generators for mode classes, degree-one generators for their relations, and higher generators for successive cycles. A torsion relation \(\pi^s a=0\) must be represented by a generator with differential \(\pi^s\widetilde a\), rather than by imposing \(a=0\).

The normalized two-sided bar total complex is
\[
C_n=
\operatorname{Tot}
\left(
\bigoplus_{r\ge0}
\mathcal U_n\otimes_R
(\overline{\mathcal A})^{\otimes_Rr}
\otimes_R\mathcal Q_n[r]
\right),
\qquad
\overline{\mathcal A}=\ker(\mathcal A\to R).
\tag{6}
\]
The total degree is internal homological degree plus bar length. Its differential is the sum of the internal differential and the bar differential with the standard Koszul signs. On degree-zero inputs the latter is explicitly
\[
\begin{aligned}
d_{\mathrm b}\bigl(u[a_1|\cdots|a_r]q\bigr)
={}&ua_1[a_2|\cdots|a_r]q\\
&+\sum_{i=1}^{r-1}(-1)^i
u[a_1|\cdots|a_ia_{i+1}|\cdots|a_r]q\\
&+(-1)^r u[a_1|\cdots|a_{r-1}]a_rq.
\end{aligned}
\tag{7}
\]
For example,
\[
d_{\mathrm b}(u[a]q)=ua\otimes q-u\otimes aq.
\tag{8}
\]
This construction computes
\[
C_n\simeq U_n\otimes_A^{\mathbf L}Q_n,\qquad
H_i(C_n)=\operatorname{Tor}_i^A(U_n,Q_n).
\tag{9}
\]
No finite-length or perfectness assertion is made for \(C_n\).

Composition (4), after the resolution augmentations, gives a chain map
\[
\mu:C_n\longrightarrow E_n[0].
\]
It is actual mode composition in degree zero and zero in positive degrees. Equation (8) maps to zero by associativity, while internal relation boundaries map to zero by the quotient definitions.

## Relative cone and exact homology

Define the homological cone
\[
\mathcal D_n=\operatorname{Cone}(\mu).
\tag{10}
\]
Explicitly,
\[
(\mathcal D_n)_0=E_n,\qquad
(\mathcal D_n)_1=(C_n)_0,\qquad
(\mathcal D_n)_i=(C_n)_{i-1}\quad(i\ge2),
\]
with \(d_1=\mu\) and \(d_i=-d_{C_n}\) for \(i\ge2\). Its homology is
\[
\boxed{
H_0(\mathcal D_n)=E_n/\mathcal J_n
\simeq P\otimes_R(P^*/\beta(P)),
}
\tag{11}
\]
\[
\boxed{
H_1(\mathcal D_n)
=\ker\!\left(U_n\otimes_AQ_n\longrightarrow\mathcal J_n\right),
\qquad
H_i(\mathcal D_n)=\operatorname{Tor}_{i-1}^A(U_n,Q_n)
\quad(i\ge2).
}
\tag{12}
\]
In contrast to the physical-image bar construction, \(H_1\) is not discarded. It can retain integral relations among the full puncture modules.

Let
\[
\iota_n=[I_P]\in H_0(\mathcal D_n).
\tag{13}
\]
If \(G_n\) is the original Gram matrix, its exact order exponent is
\[
\min\{s:\pi^s\iota_n=0\}
=\min\{s:\pi^sG_n^{-1}\text{ is integral}\}
=\delta_n.
\tag{14}
\]
The boundary witnessing the upper bound is the actual vacuum-path sum with coefficient matrix \(\pi^{\delta_n}G_n^{-1}\). Adding the higher bar degrees does not change (11) or (14).

## Where holomorphicity enters

Flat localization commutes with the resolved construction (6). For a rational, \(C_2\)-cofinite generic VOA, the full transition decomposition is
\[
(U_n\otimes_AQ_n)\otimes_R\overline K
\simeq
\bigoplus_{M\in\operatorname{Irr}(V_{\overline K})}
\operatorname{End}_{\overline K}(M(n)).
\tag{15}
\]
Here \(M(n)\) is the degree-\(n\) piece relative to the module’s lowest grade. This is the full-module decomposition in [Damiolini–Gibney–Krashen, arXiv:2307.03767v2, Example 3.3.2](https://arxiv.org/html/2307.03767v2). Higher \(\operatorname{Tor}\) vanishes over the semisimple generic Zhu algebra. The map \(\mu\) projects (15) to the vacuum-module summand.

For the holomorphic target, \(A_K=K\) and the vacuum is the only simple channel, so
\[
\boxed{\mathcal D_n\otimes_RK\simeq0.}
\tag{16}
\]
All homology in (11)–(12) is therefore torsion. For a nonholomorphic rational VOA, additional nonzero \(M(n)\) contribute to the generic kernel in degree one. Retaining the full \(U_n,Q_n\) is what preserves this distinction.

If one first replaces the puncture modules by their vacuum images \(P,\beta(P)\), the resulting cone is generically acyclic even for a nonholomorphic rational VOA: its vacuum simple module is already projective over the semisimple generic Zhu algebra. That smaller construction would not retain the required holomorphic input.

Equation (16) does not say that the integral cone is acyclic or perfect. Generic acyclicity alone supplies no particular annihilator of \(\iota_n\) or its trace-state image.

## Actual map to the grade-two discriminant complex

Put \(L=S_2\), and use the finite free complex
\[
\mathcal G_2=\bigl[L\xrightarrow{\beta_2}L^*\bigr],
\qquad
\beta_2(a)=B(a,-),
\tag{17}
\]
in degrees one and zero. Its zeroth homology is the grade-two discriminant
\[
H_0(\mathcal G_2)=L^*/\beta_2(L)\simeq L^\#/L.
\]

For \(X\in E_n\), define
\[
F_0(X)(a)=\operatorname{Tr}_P(Xo(a)),\qquad a\in L.
\tag{18}
\]
This is in \(L^*\), because both matrices preserve \(P\). Let \(\Phi_n(X)\in L^\#\) be its invariant-form representative. For every rank-one physical path \(\Gamma_u\epsilon_v\), \(u,v\in P\), the complete formula is
\[
\Phi_n(\Gamma_u\epsilon_v)
=(-1)^n\sum_{j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u\bigr)_{2n-j-k-3}L_1^{[j]}v
\in L.
\tag{19}
\]
No descendant term is removed. Consequently
\[
F_1(c)=\Phi_n(\mu(c))\in L,\qquad c\in(C_n)_0,
\tag{20}
\]
and \(F_i=0\) for \(i\ge2\), define a chain map
\[
\boxed{F:\mathcal D_n\longrightarrow\mathcal G_2.}
\tag{21}
\]
Indeed \(\beta_2F_1=F_0\mu\), and \(F_1d_{C_n}=0\) because \(\mu d_{C_n}=0\).

The marked class is preserved exactly:
\[
\boxed{
H_0(F)(\iota_n)
=t_n=[\tau_n],
\qquad
\tau_n=\frac{\dim V_n}{12}\omega.
}
\tag{22}
\]
Thus a genuine integral derived relative source for the original marked trace has been constructed. It is a relative cone class in degree zero, rather than an unqualified positive \(\operatorname{Tor}\) class.

## Secondary pairing

The integral two-term complex (17) gives the nonsingular \(K/R\)-valued linking form on its zeroth homology. Pulling it back along (21) yields the well-defined, possibly degenerate pairing
\[
\ell_{\mathrm{node}}([X],[Y])
=B(\Phi_n(X),\Phi_n(Y))\bmod R
\quad\text{on }H_0(\mathcal D_n).
\tag{23}
\]
Changing \(X\) by a boundary \(\mu(c)\) changes the right side by a pairing of an element of \(L\) with one of \(L^\#\), hence by an element of \(R\). This proves independence of the representative using the actual integral map (20).

After the source-preserving even seed replacement from [discriminant-quadratic.md](discriminant-quadratic.md), the same construction gives
\[
q_{\mathrm{node}}([X])
=\frac12B(\Phi_n(X),\Phi_n(X))\bmod R.
\tag{24}
\]
Its marked values are
\[
\ell_{\mathrm{node}}(\iota_n,\iota_n)
=\frac{nD^2}{12}\bmod R,\qquad
nq_{\mathrm{node}}(\iota_n)
=\frac{n^2D^2}{24}\bmod R.
\tag{25}
\]
These are secondary values defined from an integral complex, not an assertion that their chosen rational representatives lie in \(R\). The existing valuation theorem identifies vanishing of the second value with the local target. No self-duality or finite perfect pairing on the whole unbounded complex \(\mathcal D_n\) is claimed.

## The conformal bar boundary cancels its energy shifts

There is a precise identity involving the unavoidable Zhu torsion. Write
\[
w=[\omega]\in A,\qquad w_n=[\omega]\in A_n(S).
\]
For the full puncture bimodules, the mode commutator with \(L_0\) gives
\[
w_nu-uw=nu,\qquad
wq-qw_n=-nq.
\tag{26}
\]
Hence the ordinary bar differential is
\[
\begin{aligned}
d_{\mathrm b}(u[w]q)
&=uw\otimes q-u\otimes wq\\
&=(w_nu)\otimes q-u\otimes(qw_n).
\end{aligned}
\tag{27}
\]
The two scalar terms \(nu\otimes q\) cancel. Under actual composition, (27) is
\[
[L_0,\mu(u\otimes q)]=0
\quad\text{on }V_n.
\tag{28}
\]
Equation (27) is an identity in the ordinary bar row. In the fully resolved model, lifting relations in (26) retains their module-relation homotopies; it does not replace the canceled pair by \(n(u\otimes q)\).

By (2), \(w\) is torsion. A chosen finite relation \(\pi^s w=0\) is retained by a degree-one algebra cell \(h\) with \(dh=\pi^s\widetilde w\). Its bar contribution includes the corresponding internal and endpoint terms. Neither (27) nor the existence of \(h\) gives a boundary for \(n\iota_n\) or for the marked value in (25).

## Remaining comparison

The full cone (10), chain map (21), and pairing (23) retain three features simultaneously: the original physical discriminant, the full generic simple-module decomposition, and nonflat integral Zhu torsion. The construction avoids the loss of holomorphicity caused by projecting to the vacuum augmentation too early.

What is still missing is an additional VOA or geometric relation giving a null-homotopy of the **marked image** \(nt_n\), or a quadratic relation forcing \(nq_{\mathrm{node}}(\iota_n)=0\). Higher bar terms alone leave its degree-zero class unchanged. Nafcha’s characteristic-zero gluing does not provide that integral relation, and identifying its derived chiral algebra with the ordinary algebra \(A_0\) would require an additional comparison or formality theorem. The selected scalar integrality remains unresolved.
