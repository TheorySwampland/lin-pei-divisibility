# Chiral cyclotomic comparison and the ramified stress contact

The full integral derived current source has an actual external permutation-Tate operation, with its original normalized evaluator and a canonical derived comparison toward Tate coinvariants. Its difference from geometric inverse Cartier is an explicit local collision class. The ordinary Hopf-cyclic circle structure is also available, but automatically lifts fractional invariant traces and therefore supplies no selected saturation by itself.

The ramified multiplicative cover fixes the selected arithmetic precisely: preservation of the original critical dual state's vacuum lattice under degree two or three is equivalent to the corresponding local Lin–Pei assertion. The smallest cover-stable enlargement adds exactly the unresolved vacuum fraction.

These are author derivations awaiting independent review. This note retains the full integral current source of [the Tate evaluator](integral-chiral-evaluation.md), the actual holomorphic state relation, and the original conformal normalization. No VOA-to-TMF map, topological realization of a VOA, or integral cyclotomic structure is assumed. The universal proposition remains unresolved.

## Full source and normalization

Let \(R\) be a characteristic-zero DVR above \(p=2\) or \(3\), with fraction field \(K\). Use the character-preserving arithmetic representative and the integral coordinate-stable seed

\[
S=\bigoplus_{m\ge0}S_m,\qquad S_0=R\mathbf1,\qquad c=24n,\qquad D=\operatorname{rank}_R S_n.
\]

The source at finite Tate order \(N\) is the genuine derived current coinvariant

\[
A_N=R[q]/(q^{N+1}),\qquad
\mathsf C_N=A_N\otimes^{\mathbf L}_{U_{A_N}(\mathfrak l_N)}(S\otimes_R A_N).
\tag{1}
\]

Here \(\mathfrak l_N\) is the full Hasse current algebra on \(xy=q\), with the opposite-mode node frames. In particular, (1) is not a finite quotient of the vacuum mode matrices. The integral trace evaluator

\[
\pi_N(a)=P(q)^{-1}\sum_{m=0}^N\operatorname{Tr}_{S_m}o(a)q^m,
\qquad P(q)=\sum_{m\ge0}\operatorname{rank}_R(S_m)q^m
\tag{2}
\]

sends the original vacuum to one. The full generic holomorphic comparison gives

\[
H_0(\mathsf C_N)=A_N[\mathbf1]\oplus\operatorname{tors}_R H_0(\mathsf C_N).
\tag{3}
\]

The literal holomorphic relation is retained as

\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad0\ne\alpha\in R.
\tag{4}
\]

Its state equality, rather than just its action in a finite vacuum window, must survive any comparison out of (1). The actual trace insertion is

\[
\tau_n=\frac D{12}\omega,\qquad
\pi_N(\tau_n)=\frac D{12}\frac{qP'(q)}{P(q)}.
\tag{5}
\]

The invariant-form dual containing \(\tau_n\) is not replaced by a perfect primal lattice.

## Ramified node cover

For an integer \(r\ge1\), the multiplicative map on the node is

\[
(x,y,q)\longmapsto (X=x^r,Y=y^r,Q=q^r),\qquad XY=Q.
\tag{6}
\]

At the identity \(x=1\), the source and target centered coordinates satisfy

\[
Z=f_r(z)=(1+z)^r-1.
\tag{7}
\]

Its derivative is \(r\); when \(p\mid r\), (7) is not an \(R\)-valued point of the formal-coordinate group. The established integral \(\operatorname{Aut}\mathcal O\) action therefore cannot simply be applied to it. Over \(K\), the action is defined and its first three coefficients are

\[
a_1=r,\qquad a_2=\frac{r(r-1)}2,\qquad a_3=\frac{r(r-1)(r-2)}6.
\]

Using the accepted conformal-coordinate normalization

\[
U(f)\omega=a_1^2\omega+
\frac c2\left(\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}\right)\mathbf1
\]

gives

\[
\boxed{
U(f_r)\omega=r^2\omega-n(r^2-1)\mathbf1,
\qquad
U(f_r)(\omega-n\mathbf1)=r^2(\omega-n\mathbf1).
}
\tag{8}
\]

Thus the rank-two original stress lattice \(R\mathbf1+R\omega\) does admit an integral extension to every map (7), even though a full state-lattice extension is not supplied by coordinate descent. Its central normalization is exactly \(c=24n\), and its cylinder shift is exactly \(-n\mathbf1\).

The operators in (8) compose honestly: since \(f_r\circ f_s=f_{rs}\),

\[
A_rA_s=A_{rs},\qquad
A_r=\begin{pmatrix}1&-n(r^2-1)\\0&r^2\end{pmatrix}
\tag{9}
\]

in the ordered basis \((\mathbf1,\omega)\). In particular, Frobenius iteration introduces no freedom to change the vacuum contact.

## Exact dual-lattice obstruction

Write

\[
\mu=\frac{nD}{12},\qquad
\Lambda_\tau=R\mathbf1+R\tau_n\subset K\mathbf1+K\omega.
\]

For \(D\ne0\), this is a free rank-two lattice. The original physical vacuum fixes its first summand. Formula (8) gives

\[
\boxed{U(f_r)\tau_n=r^2\tau_n-(r^2-1)\mu\mathbf1.}
\tag{10}
\]

For \(r=p\), the factor \(p^2-1\) is an \(R\)-unit, and hence

\[
\boxed{
U(f_p)\Lambda_\tau\subseteq\Lambda_\tau
\quad\Longleftrightarrow\quad
\frac{nD}{12}\in R.
}
\tag{11}
\]

The same equivalence holds for preservation of the graded physical-dual lattice \(R\mathbf1\oplus S_2^\#\) on the single input \(\tau_n\): its degree-two term in (10) is already integral there, while its vacuum term is integral precisely under (11). If \(D=0\), the mark and target scalar are both zero.

The two local contacts are particularly simple:

\[
U(f_2)\tau_n=4\tau_n-\frac{nD}{4}\mathbf1,
\qquad
U(f_3)\tau_n=9\tau_n-\frac{2nD}{3}\mathbf1.
\tag{12}
\]

This is a source-level calculation before applying any trace. Applying the normalized vacuum evaluator after a successful extension would retain these exact contacts, because \(\pi_N(\mathbf1)=1\). Replacing the cylinder stress by the ordinary stress, or dropping the central term of the ramified cover, would remove precisely the sought arithmetic.

There is also an exact description of the smallest cover-stable enlargement. Let \(\Lambda_\tau^{\mathrm{cov}}\) be the \(R\)-span of \(U(f_p)^j\Lambda_\tau\) for \(j\ge0\). Since \(p^2-1\) is a unit and the cover composition law is (9),

\[
\boxed{
\Lambda_\tau^{\mathrm{cov}}
=R\tau_n+(R+R\mu)\mathbf1.
}
\tag{12a}
\]

Indeed, the first iterate supplies \(\mu\mathbf1\), and every later iterate has contact \(-(p^{2j}-1)\mu\mathbf1\). Thus no further denominator appears after this first enlargement. Its added vacuum quotient has exact length

\[
\operatorname{length}_R(\Lambda_\tau^{\mathrm{cov}}/\Lambda_\tau)
=\max(0,-v_R(\mu)).
\tag{12b}
\]

Consequently requiring compatibility for an entire Frobenius tower does not improve this arithmetic by formal iteration: the tower already acts on a minimal lattice whose vacuum has precisely the unresolved denominator.

## Scope of a cyclotomic comparison

A cyclotomic spectrum requires a circle action and circle-equivariant maps \(\varphi_p:X\to X^{tC_p}\). For \(\mathrm{THH}\), these arise from the cyclic bar construction and the spectral Tate diagonal; see [Nikolaus–Scholze, *On topological cyclic homology*, §II.1 and §§III.1–2](https://people.mpim-bonn.mpg.de/scholze/CyclotomicSpectra.pdf). A permutation Tate operation on a chain complex alone does not specify that structure.

The present source (1) is a one-sided derived bar: its left coefficient is the full state module and its right coefficient is the augmentation module. Its cocommutative enveloping Hopf algebra does give a coefficient-specific cyclic bar, despite the absence of an ordinary Hochschild cyclic rotation. The companion [current-bar calculation](current-bar-circle.md) constructs its actual operators. This is an integral relative bar construction; identifying it with (1) without flatness requires a compatible derived Hopf resolution. An arbitrary associative semifree replacement does not preserve that extra structure automatically.

The explicit Hopf-cyclic structure has normalized Connes operator \(B_0=0\). Therefore every degree-zero state class admits a negative-cyclic lift in this relative bar. Every Ward-invariant functional extends to a cyclic morphism by

\[
f_r(m;h_1,\ldots,h_r)=f(m)\prod_i\epsilon(h_i).
\tag{12c}
\]

This works for fractional invariant values as well as integral ones. For the actual stable state-module enlargement generated by \(b=\omega/12\), the exact scalar image is \(A_N+A_N\pi_N(b)\). Thus the negative-cyclic lift retains the specified dual trace and its full holomorphic relation without making it integral. The companion note gives the complete cyclic identities and a flat Hopf-module example distinguishing this limitation from an unproved flatness assumption.

Even an actual cyclotomic enhancement would still need a comparison identifying its cover operation with (6)–(10) on the selected physical dual. The finite-group Tate target becomes trivial after inverting \(p\) in an algebraic complex, so an unqualified characteristic-zero formula for a Tate-valued Frobenius cannot replace the required integral comparison. Any \(p\)-complete periodic or negative-cyclic realization must specify its lattice and its map to the normalized chiral evaluator.

The known chiral-to-Hochschild degeneration theorem is also narrower: van Ekeren–Heluani identify a nodal limit of first chiral homology under a singular-support hypothesis, over characteristic zero. It is not an integral cyclotomic comparison preserving (5); see [*Chiral Homology of Elliptic Curves and Zhu’s Algebra*, Theorem 1.2 and §15](https://arxiv.org/html/1804.00017v3). No such strengthening is imported here.

## An actual external permutation-Tate map on the full derived source

There is a canonical tensor operation on (1) without a flatness assumption on the current Lie algebra. For \(r\) copies, the state embeddings

\[
\iota_i:S\longrightarrow S^{\otimes r},\qquad
a\longmapsto\mathbf1\otimes\cdots\otimes a\otimes\cdots\otimes\mathbf1
\]

preserve every mode, Hasse translation, and coordinate transformation. Their current images commute for distinct \(i\): all nonnegative products between states on distinct factors vanish. Thus they induce actual Lie and augmented algebra maps

\[
\mathfrak l_N(S)^{\oplus r}\longrightarrow\mathfrak l_N(S^{\otimes r}),
\qquad
U_N(S)^{\otimes_{A_N}r}\longrightarrow U_N(S^{\otimes r}).
\tag{13}
\]

The tensor products of the coefficient modules identify with the state module of \(S^{\otimes r}\). All state modules are \(A_N\)-flat, since the original grades are finite free. Using the canonical map from derived to ordinary algebra tensor product, followed by (13), and associativity of derived relative tensor products gives

\[
\boxed{
\mu_{r,N}:\mathsf C_N(S)^{\otimes^{\mathbf L}_{A_N}r}
\longrightarrow\mathsf C_N(S^{\otimes r}).
}
\tag{14}
\]

For clarity, the source of (14) is canonically

\[
A_N\otimes^{\mathbf L}_{U_N(S)^{\otimes^{\mathbf L}_{A_N}r}}
(S\otimes_R A_N)^{\otimes^{\mathbf L}_{A_N}r},
\]

and (14) is the usual change-of-algebra map for (13). This construction uses the derived algebra tensor product throughout, so it does not infer that an ordinary bar is a flat resolution. It is equivariant for permutation of the factors and retains the entire state relation (4) on each factor.

On state insertions, the normalized evaluators are multiplicative:

\[
\pi_N^{S^{\otimes r}}(a_1\otimes\cdots\otimes a_r)
=\prod_{i=1}^r\pi_N^S(a_i).
\tag{15}
\]

Indeed, in the trace on each tensor multigrade, only the summand of the tensor-state zero mode preserving every individual grade can contribute. It is the tensor of the individual zero modes. Consequently the unnormalized series multiply, as do the vacuum normalizations \(P(q)^r\). At the bar level, (15) is the commutativity of the actual invariant functionals, hence also of their derived maps.

Let \(H\) denote passage from chain complexes to Eilenberg–MacLane module spectra. The spectral Tate diagonal, the quotient from absolute to \(HA_N\)-relative tensor product, and (14) give an actual spectrum map

\[
\boxed{
\mathfrak F_{p,N}:
H\mathsf C_N(S)
\longrightarrow
\bigl(H\mathsf C_N(S^{\otimes p})\bigr)^{tC_p}.
}
\tag{16}
\]

The action on the target in (16) is the permutation of the \(p\) VOA factors. The map is semilinear with respect to the Tate-valued Frobenius of the coefficient ring; ordinary \(A_N\)-linearity is not asserted. Naturality of the Tate diagonal and (15) identify its scalar evaluation with the Tate-valued Frobenius of \(HA_N\). Its ordinary degree-zero scalar Tate component is

\[
\pi_N(a)^p\bmod pA_N.
\tag{17}
\]

The spectral qualification is essential. [Nikolaus–Scholze, Theorem III.1.10](https://people.mpim-bonn.mpg.de/scholze/CyclotomicSpectra.pdf) shows that a natural Tate diagonal inside the derived category of ordinary integral complexes induces zero on homology; a nonzero monoidal such diagonal does not exist there. Formula (16) is a map of underlying spectra, using the spectral Frobenius of \(HA_N\). It is not being claimed to be an \(R\)-linear chain map or an ordinary coefficientwise Frobenius lift. Thus it supplies actual higher stable coherence without silently inventing an integral chain diagonal.

Thus (16) is a full-source refinement of the ordinary characteristic-\(p\) tensor Frobenius, not just a finite matrix-trace construction. It keeps the literal holomorphic state row and all current relations. However, it is an **external** permutation-Tate map: its target is the current source for \(S^{\otimes p}\), and its cyclic group is not yet identified with the subgroup of a geometric circle action on \(\mathsf C_N(S)\). Those identifications are the extra steps required for a cyclotomic structure on a single chiral source.

## The physical dual and its relative obstruction

The same construction retains the actual physical dual. Let

\[
S^\#=\bigoplus_{m\ge0}S_m^\#\subset S_K.
\]

The opposite-mode formula and divided Möbius stability make this an integral module for \(S\), with its original physical identification to the literal linear dual. Define

\[
\mathsf C_N^\#=
A_N\otimes^{\mathbf L}_{U_N(S)}(S^\#\otimes_R A_N).
\tag{18}
\]

The original state inclusion gives \(\mathsf C_N\to\mathsf C_N^\#\), while characteristic-zero trace invariance gives an actual map

\[
\pi_N^\#:\mathsf C_N^\#\longrightarrow K_N,
\qquad K_N=K[q]/(q^{N+1}).
\tag{19}
\]

Its restriction to \(\mathsf C_N\) is the integral evaluator (2). Therefore there is a map of exact triangles and a specified relative evaluation

\[
\boxed{
\operatorname{cofib}(\mathsf C_N\to\mathsf C_N^\#)
\longrightarrow K_N/A_N.
}
\tag{20}
\]

On degree-two insertions this recovers the fractional trace ideal determined by the actual Gram matrix in [the integral evaluator note](integral-chiral-evaluation.md#the-actual-finite-ideal-of-dual-trace-values). Equation (20) is built on the full current source, so passing to it has not replaced holomorphicity by finite vacuum observations.

All constructions in (13)–(16) also apply with state coefficients \(S^\#\). The tensor coefficient remains \((S^\#)^{\otimes p}\); it is not silently replaced by \(S^{\otimes p}\). The evaluator comparison then lands in the Tate construction of \(K_N\), which vanishes because \(p\) is invertible there. This does **not** imply that (20) is zero. Applying the exact Tate functor to

\[
HA_N\longrightarrow HK_N\longrightarrow H(K_N/A_N)
\]

with trivial \(C_p\)-action gives

\[
\boxed{
H(K_N/A_N)^{tC_p}\simeq\Sigma(HA_N)^{tC_p}.
}
\tag{21}
\]

For example, its ordinary Tate-cohomology groups have

\[
\widehat H^0(C_p,K_N/A_N)=0,
\qquad
\widehat H^{-1}(C_p,K_N/A_N)
=(K_N/A_N)[p]\simeq A_N/pA_N.
\tag{22}
\]

The isomorphism sends the class of \(a/p\) to \(a\bmod pA_N\). The second group is the shifted denominator obstruction. Rational trace values disappear from the unshifted Tate target while their integral failure remains in this connecting group. Accordingly, an argument using only the vanishing of the rational target discards the relevant class rather than proving it zero.

For the complete selected scalar, use \(C_3\) at three and \(C_4\) at two. In general,

\[
\widehat H^{-1}(C_m,K/R)=(K/R)[m]\xrightarrow{\ \bar x\mapsto mx\ }R/mR.
\tag{23}
\]

The original class \(\bar\mu=nD/12\bmod R\) is killed by three at the ternary prime and by four at the dyadic prime. Under (23), its two complete labels are

\[
\boxed{
\bar\mu\longmapsto\frac{nD}{4}\bmod3R,
\qquad
\bar\mu\longmapsto\frac{nD}{3}\bmod4R.
}
\tag{24}
\]

The denominators on the right are units at their respective primes. Hence these shifted Tate classes recover exactly \(3\mid nD\) and \(4\mid nD\), including the order-four extension at two. A degree-zero scalar Tate quotient sees neither of these classes, and an order-two quotient alone does not retain the full dyadic denominator.

## A canonical derived comparison in the required direction

The passage from Tate currents to Tate coinvariants has one unconditional spectral construction. Set

\[
\mathcal A=HA_N,\qquad
\mathcal U=H U_N(S^{\otimes p}),\qquad
\mathcal M=H(S^{\otimes p}\otimes_R A_N),
\]

with the permutation \(C_p\)-action, and write \(T=(-)^{tC_p}\). The Tate functor is lax symmetric monoidal. Thus \(T\mathcal U\) is an augmented associative algebra over \(T\mathcal A\), and \(T\mathcal M\) is its module. There is a canonical map

\[
\boxed{
\beta_{p,N}:
T\mathcal A\otimes^{\mathbf L}_{T\mathcal U}T\mathcal M
\longrightarrow
T(\mathcal A\otimes^{\mathbf L}_{\mathcal U}\mathcal M)
=T(H\mathsf C_N(S^{\otimes p})).
}
\tag{25}
\]

To construct it, use the two-sided derived bar. In each simplicial degree, lax monoidality gives the map from the bar tensor of the Tate objects to the Tate construction of the original bar tensor. These maps respect both action faces, multiplication faces and unit degeneracies. They give a simplicial comparison. The maps from every original bar term to its realization, followed by \(T\), then give a map from the realization of the first bar to the Tate construction of the second realization. This proves (25); no interchange of Tate fixed points with an infinite realization, and no equivalence assertion, is used. The relevant lax monoidality is [Nikolaus–Scholze, §I.3](https://people.mpim-bonn.mpg.de/scholze/CyclotomicSpectra.pdf).

The external construction also gives full algebra and module maps. Applying the monoidal spectral Tate diagonal to \(H U_N(S)\), followed by the sheet-current algebra map (13), gives

\[
\varphi_U:H U_N(S)\longrightarrow T(H U_N(S^{\otimes p})),
\qquad
\varphi_M:H(S\otimes_R A_N)\longrightarrow T\mathcal M.
\tag{25a}
\]

They are compatible with the original action and augmentation. Composing their relative tensor map with (25) recovers (16). Thus a full Tate lift of the **external** operation is available. What remains is its identification with the geometric current operation, rather than an arbitrary lift from degree-zero classes.

The [ternary inverse Cartier calculation](ternary-chiral-frobenius.md) supplies an actual map of ordinary Hasse-current Lie algebras and state modules after passing to the degree-zero permutation Tate vertex algebra. Its local formula is

\[
a\otimes F(z)\,dz\longmapsto
\Gamma(a)\otimes z^2F(z)^3\,dz.
\tag{26}
\]

To use (25) geometrically, that degree-zero map must lift compatibly to the **full** Tate algebra and coefficient module \(T\mathcal U,T\mathcal M\), with their higher Tate classes, multiplication homotopies, augmentation, and evaluation. Formula (25a) does not identify the lift on a current generator with (26): one is a product of separate-sheet currents, while the other is a single current of a composite state. The precise local difference is calculated below. Conversely, (25) does not prove that the full Tate algebra equals the enveloping algebra of the degree-zero Tate currents.

The same construction applies to the physical-dual coefficient \((S^\#)^{\otimes p}\), while the current algebra remains the original primal one. Its evaluation square retains the connecting target (21). Consequently a successful lift must control that relative class as well as (26). Replacing \(T\mathcal U\) by its degree-zero Tate cohomology before making this comparison would remove precisely the higher source where that control could occur.

## An exact local collision defect

The difference between (25a) and (26) can be isolated before any passage to a finite matrix algebra. Work at one punctured formal coordinate, initially with a Laurent polynomial \(F(z)\), and let

\[
X=\operatorname{Res}_z F(z)Y(a,z)\,dz,
\qquad a\in S.
\]

Let \(X_i\) denote the corresponding generator of the local current enveloping algebra for the \(i\)-th sheet in \(S^{\otimes p}\). Write \(J_p(a,F)\) for its single composite-state current

\[
J_p(a,F)=
\operatorname{Res}_z z^{p-1}F(z)^pY(a^{\otimes p},z)\,dz.
\tag{27}
\]

Both \(J_p(a,F)\) and \(X_1\cdots X_p\) are invariant under cyclic sheet rotation. They give the actual local Tate-algebra class

\[
\boxed{
\mathfrak d_p(a,F)
=[J_p(a,F)]-[X_1\cdots X_p]
\in\widehat H^0(C_p,U_{\mathrm{loc}}(S^{\otimes p})).
}
\tag{28}
\]

The class (28) acts trivially in the degree-zero Tate quotient of the full coefficient representation. This statement has a direct operator proof. Write

\[
F(z)Y(a,z)=\sum_{k\in\mathbb Z}A_kz^k,
\qquad X=A_{-1}.
\]

Then the action of (27) on \(S^{\otimes p}\), or on \((S^\#)^{\otimes p}\), is

\[
\sum_{k_1+\cdots+k_p=-p}
A_{k_1}\otimes\cdots\otimes A_{k_p}.
\tag{29}
\]

On each fixed input this is a finite sum, by lower truncation of every field. The only fixed index tuple under \(C_p\) is \((-1,\ldots,-1)\), whose operator is the action of \(X_1\cdots X_p\). Every other tuple belongs to a length-\(p\) orbit. Choosing one representative of every such orbit defines a locally finite integral operator \(K_p(a,F)\), with

\[
\boxed{
\rho(J_p(a,F)-X_1\cdots X_p)
=\sum_{j=0}^{p-1}g^jK_p(a,F)g^{-j}.
}
\tag{30}
\]

This proves the claimed kernel-of-action statement for (28). It does not identify (28) with zero in the full enveloping Tate algebra. The latter algebra imposes the current Lie brackets; a normally ordered product identity for a composite vertex state is extra information in the enveloping algebra, even though it already holds in its state-module action.

There is an explicit finite Tate-bar cycle recording the same difference. For any invariant coefficient \(m\), for example a diagonal tensor in \((S^\#)^{\otimes p}\), put

\[
d_p=J_p(a,F)-X_1\cdots X_p,
\qquad
Z_p(a,F;m)=(d_p\mid m)-K_p(a,F)m.
\tag{31}
\]

The first summand has bar degree one and Tate group degree zero; the second has bar degree zero and Tate group degree \(-1\). Use the bar convention \(b(d_p\mid m)=d_pm\), valid here because \(\epsilon(d_p)=0\), and the periodic group differential that is the norm from degree \(-1\) to zero. Equation (30), together with invariance of \(d_p,m\), gives

\[
\boxed{DZ_p(a,F;m)=0.}
\tag{32}
\]

Changing an orbit representative changes \(K_p(a,F)m\) by a \((g-1)\)-multiple. It therefore changes (31) by a Tate boundary from group degree \(-2\). The class of this local cycle is independent of the orbit representatives. This is a complete local source cycle with the original state-module action; it is not a nullhomotopy.

Globalizing (28) or (31) is an additional step. The available inverse Cartier map lands in currents of the degree-zero Tate state sheaf; it does not yet lift to an invariant integral global section of the original \(\mathfrak l_N(S^{\otimes p})\). On the node, its old variables satisfy \(X=x^p\), \(Y=y^p\), \(Q=q^p\), and the map is not flat at the singular point. Thus taking global current quotients, taking Tate cohomology, and making this variable change cannot be interchanged without their comparison cone.

Separate-sheet fields have regular mutual OPE, so local Cauchy collision kernels can realize the normal product appearing in (27). The [ternary local collision](ternary-chiral-frobenius.md#local-normal-product-collision) gives the complete residue formula with its four endpoint sums, and its next section retains the elliptic kernel period \(-1\) and node return \(d_qh_n=c_n-Dq^nc_0\). A genuine global chiral collision must keep these terms. The local operator identity (30) explains why passing only to the coefficient action loses that remaining collision class. The cycle (31) gives a concrete place where the extra chiral relation must enter.

## Remaining comparison

The concrete missing assertion is (11) for a cover map derived from the full state/current source, with (4), the physical dual, and the vacuum normalization preserved. The degree-two and degree-three cover formulas are coherent and integral on the original stress lattice; their extension to the marked dual lattice is exactly the unresolved local divisibility.

The external operation (16), the actual Hopf-cyclic relative bar, the derived comparison (25), and the inverse Cartier current map give four genuine pieces of such a comparison. They do not yet identify the geometric circle subgroup with tensor permutation, fill the complete local collision cycle (31) after globalization, or extend the physical-dual evaluator across the ramified cover. Any of those steps must retain the node comparison cone and the shifted fractional class (21), not just the degree-zero primal evaluation (17).
