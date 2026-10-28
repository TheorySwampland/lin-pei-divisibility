# Twisted fusion normalization and the critical coefficient

The magnetic order-three permutation orbifold has an actual involution exchanging its two charged sectors. Together with the quantum order-three symmetry, this gives an actual \(S_3\) action. Fixing that involution and the opposite-charge pairings removes the arbitrary valuation shift between the two same-charge fusion intertwiners. It does not make their finite OPE coefficients integral. The distinction is explicit below, including an exact criterion for simultaneous integrality of two finite coefficient tensors before imposing the involution.

These are author derivations about a universal permutation construction and its normalization. They do not prove the selected cubic scalar integral and do not settle Lin–Pei.

## Actual magnetic extension and its involution

Let \(V\) be any VOA in the specified class, with \(c=24n\). Set

\[
A=V^{\otimes3},\qquad
g=(123),\qquad r=(12),\qquad U=A^{\langle g\rangle}.
\tag{1}
\]

The unique \(g\)-twisted and \(g^{-1}\)-twisted modules have energy operator

\[
L_0^{\mathrm{tw}}=\frac13L_0^V+\frac{8n}{3}.
\tag{2}
\]

Their cyclic type is zero because \(9(8n/3)=24n\equiv0\pmod3\), and their lowest weights are positive. The cyclic extension theorem therefore gives an actual strongly rational holomorphic magnetic extension

\[
W=U\oplus X_1\oplus X_2,
\qquad X_a\boxtimes_U X_b\simeq X_{a+b},
\tag{3}
\]

where indices are modulo three, \(X_0=U\), and \(X_1,X_2\) are the integral-weight parts of the two twisted modules. The ingredients and normalization are [Barron–Dong–Mason, the twisted \(L_0\) formula](https://arxiv.org/abs/math/9803118), and [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/orbifolds.pdf). The full twisted conformal-block and sewing interpretation is supplied by [Gui, arXiv:2111.04662v3, §§2.2, 3.2 and 4](https://arxiv.org/abs/2111.04662).

**Proposition.** The transposition \(r\), acting on \(U\), lifts to an involutive automorphism \(\widetilde r\) of \(W\) that exchanges \(X_1\) and \(X_2\). Together with the quantum grading automorphism

\[
q|_{X_a}=\zeta_3^aI,
\]

it satisfies

\[
\widetilde r^2=1,
\qquad \widetilde r q\widetilde r^{-1}=q^{-1}.
\tag{4}
\]

**Proof.** Conjugation by the actual tensor permutation takes the \(g^a\)-twisted module to the \(g^{-a}\)-twisted module. It preserves conformal weights, hence takes the unique integral-weight constituent \(X_a\) to \(X_{-a}\). It therefore transports (3) to an extension with the same support. Each of the relevant fusion spaces is one-dimensional. Two associative multiplication systems on this cyclic support differ by a normalized two-cocycle on \(C_3\) with values in \(\mathbb C^\times\). Every such cocycle is a coboundary, since a required cube root exists in \(\mathbb C^\times\). Thus the transported extension is isomorphic to (3), by an isomorphism that is the identity on \(U\). Composing gives a lift \(\widetilde r\).

Its square fixes \(U\) and preserves each simple summand, so Schur's lemma makes it a scalar on each summand. Preservation of multiplication makes these scalars a character of \(C_3\). Thus \(\widetilde r^2=q^k\) for some \(k\). Since \(\widetilde r\) reverses the grading, the second relation in (4) holds. Conjugating \(\widetilde r^2=q^k\) by \(\widetilde r\) gives both \(q^k\) and \(q^{-k}\). Hence \(2k=0\pmod3\), so \(k=0\). ∎

This construction needs no VOA unitarity. It is one general normalizer argument, not a family verification.

## The genuine critical representation

Put \(H_a=(X_a)_{3n}\) for \(a=1,2\), and \(D=\dim V_n\). Equation (2) gives

\[
\dim H_1=\dim H_2=D.
\tag{5}
\]

On \(H_1\oplus H_2\), the quantum symmetry has eigenvalues \(\zeta_3,\zeta_3^{-1}\), and \(\widetilde r\) exchanges the two eigenspaces. Consequently this is exactly \(D\) copies of the two-dimensional standard representation of \(S_3\). Its actual character on the three conjugacy classes is

\[
\boxed{\chi(1)=2D,\qquad \chi((12))=0,\qquad \chi((123))=-D.}
\tag{6}
\]

The normalized invariant form of \(W\) pairs \(H_1\) perfectly with \(H_2\), and vanishes on either summand paired with itself. Transporting the opposite pairing by \(\widetilde r\) gives a nondegenerate symmetric form on \(H_1\):

\[
b(x,y)=B_W(x,\widetilde r y)=b(y,x).
\tag{7}
\]

The symmetry follows because \(\widetilde r\) is an involutive isometry of the symmetric invariant form. Thus this actual symmetry does not supply a symplectic parity constraint on \(D\). Ordinary character integrality in (6) also imposes no divisor on \(D\). A useful trace argument must retain actual OPE maps on this representation, rather than only its \(S_3\) isomorphism class.

## Fusion data leave a reciprocal scalar

Choose nonzero multiplication intertwiners

\[
Y_{a,b}:X_a\boxtimes X_b\longrightarrow X_{a+b}.
\]

Keep all unit maps and both opposite-charge maps \(Y_{1,2},Y_{2,1}\) fixed. For any \(u\in\mathbb C^\times\), make the change

\[
\boxed{
Y_{1,1}\longmapsto uY_{1,1},\qquad
Y_{2,2}\longmapsto u^{-1}Y_{2,2}.}
\tag{8}
\]

The multiplier is a normalized two-cocycle on \(C_3\): its only potentially nontrivial entries are \(a(1,1)=u\), \(a(2,2)=u^{-1}\), while \(a(1,2)=a(2,1)=1\). Substitution into the cocycle equation verifies it directly. Therefore (8) leaves the associator matrices unchanged. It also leaves the commutativity data unchanged because \(a(a,b)=a(b,a)\), and it preserves the fixed opposite-charge pairings. Over \(\mathbb C\) it is a coboundary: choose \(s^3=u\) and set the sector rescalings to \((1,s,s^{-1})\).

In particular, integral or root-of-unity \(F\)-symbols and formal codegrees alone do not normalize the same-charge OPE coefficients. If the data are considered over a valued field \(K\), (8) can transfer any integer valuation from one intertwiner to the other while keeping all those categorical data fixed. The transformations are changes of multiplication presentation, not changes of the intrinsic neutral VOA coefficient \(D\).

## Fixing the actual inverter fixes the valuation scale

Now also keep the particular maps \(\widetilde r:X_1\leftrightarrow X_2\) fixed and require multiplication to remain \(\widetilde r\)-equivariant. Since \(\widetilde r\) exchanges \(Y_{1,1}\) with \(Y_{2,2}\), (8) is compatible with this requirement exactly when

\[
u=u^{-1},\qquad\text{or equivalently }u^2=1.
\tag{9}
\]

Every remaining scalar has valuation zero. Equivalently, if the sector change is written with \(s\), the remaining freedom is \(s^6=1\).

This is a useful distinction: the full actual inverter can remove an artificial normalization denominator that the pointed fusion category leaves free. It does not bound a denominator already present in the inverter-normalized coefficient tensors. Replacing the inverter along with the intertwiners restores the larger freedom; the fixed marking in (9) is essential.

The same argument can be stated only in valuations, relative to supplied generators of the one-dimensional fusion lines whose composition comparisons are units. If the fixed opposite products have valuation zero and the associator comparison has unit valuation, associativity forces

\[
v(Y_{1,1})+v(Y_{2,2})=0.
\]

The fixed inverter makes the two valuations equal. They must therefore both vanish. This controls the one-dimensional multiplication-line normalization, not the evaluation of a line on chosen finite conformal-energy spaces.

## Exact finite coefficient criterion

Let \(R\) be a DVR with fraction field \(K\), and retain fixed lattices in finite input and output energy spaces. This paragraph is conditional on these finitely many tensors and markings being defined over \(K\); no universal arithmetic form of \(V\) is assumed. Choose finite sets of actual OPE coefficient maps from \(Y_{1,1}\) and \(Y_{2,2}\), retaining any required descendants, and write their coefficient vectors as \(J_+\) and \(J_-\). Put

\[
a=\min_i v((J_+)_i),\qquad
b=\min_j v((J_-)_j),
\tag{10}
\]

assuming both vectors are nonzero. Under (8), these become \(a+v(u)\) and \(b-v(u)\). Therefore

\[
\boxed{
\exists u\in K^\times:\ uJ_+\text{ and }u^{-1}J_-\text{ are integral}
\quad\Longleftrightarrow\quad a+b\ge0.}
\tag{11}
\]

Indeed one needs an integer \(v(u)\) in the interval \([-a,b]\), which exists exactly under the displayed condition. Equivalently, every entry of the outer product \(J_+\otimes J_-\) must be integral. This is an exact criterion for the specified finite coefficient lists, not an estimate from separately chosen lattices. If one vector is zero, the nonzero list alone can be cleared by a scalar; that degenerate case carries no nonzero paired contraction.

If the fixed lattices are transported by the actual inverter, the two lists can be chosen so that \(a=b\). In the inverter-normalized presentation (9), rescaling then cannot improve either minimum. Their simultaneous integrality requires \(a\ge0\). The numerical value of \(a\) is still an actual OPE question.

Finally, any closed contraction using one \(J_+\), one \(J_-\), and the original inverse-Gram coevaluations is unchanged by (8):

\[
(uJ_+)^{\mathsf T}\,Q\,(u^{-1}J_-)
=J_+^{\mathsf T}QJ_-.
\tag{12}
\]

Here \(Q\) is the complete original contraction matrix, including every inverse Gram factor and coordinate correction. Making the two intertwiner lines individually look integral cannot change the selected scalar or erase a denominator in \(Q\). Conversely, the scalar in (12) can be integral through cancellation even when the stronger coefficientwise condition (11) fails.

## Remaining arithmetic input

The selected target is

\[
\mathcal T_3=\frac{n^2D^3}{144},
\qquad
\mathcal I_n=\frac{n^2(D-24S)^3}{144},
\]

with their actual complete OPE realizations in [the triangle comparison](triangle-sewing.md). Nothing in (4), (6), or (9) identifies either scalar with the trace of a finite-order operator. The categorical data fix fusion lines and, after the inverter marking, their reciprocal scale. The missing statement is integrality of a specified closed coefficient contraction such as (12), with the full descendants, coevaluations, and Hodge correction retained.

The actual \(S_3\) normalizer is therefore useful for fixing the normalization of a proposed twisted-sewing calculation. Its existence is not by itself an arithmetic proof. An argument using it must exhibit the additional relation among the actual marked coefficient tensors that controls the complete contraction, rather than infer integrality from the fusion category or from the finite group character (6).

## Order four holonomy and half period descent

This focused continuation uses the standard type-zero cyclic-orbifold conformal-block model, with the block normalized by collision to the ordinary torus character. It answers a representation-theoretic question about two order-four permutation twists. It does not assert integrality of their OPE coefficients.

Let \(g=(1234)\) act on \(V^{\otimes4}\). The bare twisted ground vector has weight

\[
h=\frac{15n}{4}.
\tag{13}
\]

The cyclic orbifold has pointed metric group

\[
\mathcal D=(\mathbb Z/4)^2,
\qquad q(a,j)=\frac{aj}{4}\pmod1.
\]

The ground vector belongs to the simple sector

\[
A=(1,-n),\qquad \theta_A=e^{2\pi ih}=i^{-n}.
\tag{14}
\]

Fix the opposite-sector two-point normalization to have vacuum coefficient one. Write the torus two-point block traced through sector \(x=(a,j)\) as \(F_x(\tau,z)\), and use the prime form normalized by \(E(\tau,z)=z+O(z^3)\). The corrected block is

\[
\Phi_x(\tau,z)=E(\tau,z)^{2h}F_x(\tau,z),
\qquad \Phi_x(\tau,0)=\operatorname{ch}_x(\tau).
\tag{15}
\]

The finite transport operators below belong to \(\Phi\), not to the bare block \(F\).

### Prime form convention and finite Heisenberg action

For the \(a\)-cycle, the left \(A\)-intertwiner maps \(M_{x-A}\) to \(M_x\). Its cylindrical monodromy is

\[
\frac{\theta_x}{\theta_{x-A}}
=\theta_A^{-1}e^{2\pi i B(A,x)},
\qquad
B(A,(a,j))=\frac{j-na}{4}.
\tag{16}
\]

This follows directly from the intertwiner's weight exponent, including the cylindrical factor \(e^{2\pi izL_0}\). Meanwhile continuation of \(E^{2h}\) along \(z\mapsto z+1\) contributes \(\theta_A\). These factors cancel. Trace cyclicity along the other handle gives fusion translation by \(A\), with the prime form supplying the usual index factor. Thus, in this collision-normalized pointed basis, the corrected finite operators can be chosen as

\[
(P\Phi)_{a,j}=i^{j-na}\Phi_{a,j},
\qquad
(Q\Phi)_{a,j}=\Phi_{a+1,j-n},
\tag{17}
\]

with elliptic laws

\[
\Phi(\tau,z+1)=P\Phi(\tau,z),
\qquad
\Phi(\tau,z+\tau)
=e^{-2\pi ih(\tau+2z)}Q\Phi(\tau,z).
\tag{18}
\]

Changing the orientation of either handle inverts the corresponding operator and does not change any squared-eigenvalue conclusion below. The commutator is

\[
PQ=(-1)^nQP.
\tag{19}
\]

In particular, one must not multiply (17) by the prime-form phase a second time. Before the correction, the extra factor \(\theta_A^{-1}\) in (16) squares to \((-1)^n\); the prime-form contribution along two periods also equals \((-1)^n\), and the two cancel.

Pass to flat holonomy coordinates

\[
Z_{a,b}=\sum_{j\bmod4}i^{jb}\Phi_{a,j}.
\]

The exact formulas become

\[
\boxed{
(PZ)_{a,b}=i^{-na}Z_{a,b+1},\qquad
(QZ)_{a,b}=i^{nb}Z_{a+1,b},
}
\tag{20}
\]

and therefore

\[
P^2Z_{a,b}=(-1)^{na}Z_{a,b+2},
\qquad
Q^2Z_{a,b}=(-1)^{nb}Z_{a+2,b}.
\tag{21}
\]

The type-zero modular matrices in this flat basis are

\[
(SZ)_{a,b}=Z_{b,-a},
\qquad
(TZ)_{a,b}=Z_{a,a+b}.
\tag{22}
\]

Equivalently these are the ordinary metric-group Fourier matrix and diagonal twist matrix before the finite Fourier change of basis. The collision factorization fixes their normalization. A relevant check, retaining the puncture twist, is

\[
TQT^{-1}=i^{-n}QP^{-1},
\qquad
TQ^2T^{-1}=Q^2P^{-2}.
\tag{23}
\]

The scalar \(i^{-n}\) in the first identity cancels the Heisenberg sign when the operator is squared. Consequently the simultaneous \(+1,+1\) eigenspace of \(P^2,Q^2\) is modularly stable. Omitting that scalar would give a different and incorrect conclusion about the half-period eigenspace.

### The primitive collision has no scalar half period component

Pullback \(z\mapsto2z\) changes the index to \(4h=15n\). A scalar combination with trivial elliptic multiplier must therefore be invariant under \(P^2,Q^2\). For odd \(n\), write

\[
a=\epsilon+2r,\quad b=\delta+2s,
\qquad \epsilon,\delta,r,s\in\{0,1\}.
\]

An invariant linear functional on each parity class has coefficient vector proportional to

\[
v_{\epsilon\delta}(a,b)=(-1)^{\epsilon s+\delta r}.
\tag{24}
\]

The vector is zero off its indicated parity class. The primitive holonomies are precisely the three classes \((\epsilon,\delta)\ne(0,0)\). Every corresponding vector in (24) has coefficient sum zero. Hence every half-period invariant functional supported on primitive holonomies has zero connected-collision constant term: each primitive covering character has constant coefficient \(D\), so its contribution is \(D\sum_{a,b}v(a,b)=0\).

The modular constraint is stronger. On these four functionals, (22) gives

\[
\begin{array}{c|cccc}
&v_{00}&v_{10}&v_{01}&v_{11}\\\hline
S&v_{00}&v_{01}&v_{10}&-v_{11}\\
T&v_{00}&v_{11}&v_{01}&-v_{10}
\end{array}
\tag{25}
\]

The primitive three-dimensional summand has no one-dimensional modular subrepresentation, even with a nontrivial character. Indeed its \(T\)-eigenvalues are \(1,i,-i\). The eigenline for \(1\) is \(\mathbb Cv_{01}\), which \(S\) moves to \(\mathbb Cv_{10}\). Each of the other two eigenlines lies in \(\operatorname{span}(v_{10},v_{11})\), while its \(S\)-image has a nonzero \(v_{01}\) component. Only \(\mathbb Cv_{00}\) is scalar.

Thus for odd \(n\), the primitive cyclic holonomy sum cannot descend under the half-period pullback to a scalar Jacobi object retaining a nonzero multiple of \(D\). In particular, the unweighted sum of twelve primitive blocks divided by four, whose collision would have constant \(3D\), is not invariant under (21).

The earlier suggested coefficient \(7D\) belongs to the full degree-four Hecke correspondence, not to this cyclic family. There are six connected cyclic degree-four isogenies: the twelve primitive \(C_4\) holonomy pairs are identified in pairs by \(\operatorname{Aut}(C_4)\). The seventh Hecke isogeny has quotient \(C_2\times C_2\). It requires holonomy outside a fixed cyclic \(C_4\). The conclusion above does not rule out a construction using the full \(S_4\) Hurwitz representation and that additional monodromy.

### The surviving nonlinear collision retains the odd-parameter dyadic test

The surviving scalar line is supported on \(a,b\) both even. Its normalized collision is the actual orbifold by the subgroup \(\langle g^2\rangle\), namely

\[
\boxed{
f_H(\tau)=\frac12\left(
f(\tau)^4+f(2\tau)^2+f(\tau/2)^2+f((\tau+1)/2)^2
\right),\qquad f=Z_V.
}
\tag{26}
\]

Categorically, the corresponding Lagrangian subgroup of \(\mathcal D\) is

\[
H=2\mathcal D=\{(0,0),(2,0),(0,2),(2,2)\}.
\]

For odd \(n\), it is the unique Lagrangian containing \(2A=(2,2)\). Its branching row \(\sum_{x\in H}\operatorname{ch}_x\) is \(\tfrac12v_{00}\) after the finite Fourier transform. This also identifies the normalization in (26).

Let \(C=\operatorname{CT}f_H\). Then

\[
C=\frac{\operatorname{CT}f^4+3\operatorname{CT}f^2}{2}.
\tag{27}
\]

The inherited character-polynomial congruence gives \(\operatorname{CT}f^r\equiv D^r\pmod{24}\). Consequently

\[
\boxed{
C\equiv\frac{D^4+3D^2}{2}\pmod4,
\qquad
4\mid C\ \Longleftrightarrow\ 4\mid D.
}
\tag{28}
\]

For \(D\) odd, the right side of the congruence is two modulo four; for \(D\equiv2\pmod4\), it is again two; for \(4\mid D\), it is zero. Division by two is legitimate because the numerator comparison is modulo 24 before division.

Therefore the primitive linear collision is lost, but the scalar nonlinear collision still detects the full dyadic target for odd \(n\). If the surviving index-\(15n\) scalar has integral nonzero-charge zero-\(q\) coefficients, the [Jacobi moment identity](jacobi-extraction.md#the-selected-jacobi-moment) forces \(4\mid C\), hence \(4\mid D\) by (28). That coefficient integrality is not proved by the finite Heisenberg calculation, by the factor \(1/2\) in the branching row, or by existence of the actual subgroup-orbifold endpoint. Its coefficients retain actual two-point OPE contractions. This is the precise remaining arithmetic premise of this half-period construction.

### The propagating module and the retained OPE source

The scalar combination has the exact module trace presentation

\[
\Psi_n(\tau,z)=\sum_{x\in H}\Phi_x(\tau,2z),
\tag{29}
\]

where each bare block is the trace through the pair of actual intertwiner spaces

\[
M_x\xrightarrow{\ Y_{A^*,x}^{x-A}(v,0)\ }M_{x-A}
\xrightarrow{\ Y_{A,x-A}^{x}(u,z)\ }M_x.
\tag{30}
\]

The trace includes \(q^{L_0-4n}\). The fields in (30) are in cylindrical local coordinates, including their coordinate Jacobians; their paired normalization is fixed by
\(F_x(\tau,z)\sim z^{-2h}\operatorname{ch}_x(\tau)\).
Thus (29) has collision (26), without a remaining arbitrary scalar for each trace channel. The individual reciprocal normalization of the two maps in (30) cancels in the trace.

For odd \(n\), the exact lowest weights of the four trace sectors are

\[
\begin{array}{c|cccc}
x&(0,0)&(0,2)&(2,0)&(2,2)\\\hline
\rho_x&0&\begin{cases}1,&V_1\ne0,\\2,&V_1=0\end{cases}&3n+1&3n
\end{array}
\tag{31}
\]

The intermediate sectors \(x-A\) have respective lowest weights

\[
h,\quad h+\tfrac12,\quad h+\tfrac12,\quad h.
\tag{32}
\]

For (31), the electric sector \((0,2)\) is the \(-1\)-eigenspace of the tensor four-cycle. It has a weight-one state exactly when \(V_1\ne0\); otherwise the four copies of the conformal vector supply its first state at weight two. The flux-two twisted module has energy

\[
\frac{L_0\otimes I+I\otimes L_0}{2}+3n.
\]

Its canonical inserted traces are

\[
Z_{2,0}(\tau,0)=f(\tau/2)^2,\quad
Z_{2,2}(\tau,0)=f((\tau+1)/2)^2,\quad
Z_{2,1}(\tau,0)=Z_{2,3}(\tau,0)=f(\tau+1/2).
\tag{33}
\]

The last expression has leading insertion eigenvalue \((-1)^n\). Hence for odd \(n\) the twisted ground belongs to \((2,2)\). The first coefficient of \((2,0)\) occurs one grade later and equals

\[
d_2+\binom{d_1+1}{2}>0.
\]

This proves the last two entries of (31). Equation (32) follows from the residue classes of the original seed grade in the order-four twisted module. The coset \(A+H=-A+H\) induces a self-contragredient order-two-twisted module for the subgroup-orbifold endpoint in (26); its two ground vectors are the two opposite bare twist fields. This interpretation does not give those fields an \(N=1\) superconformal algebra.

The first OPE-sensitive source is already visible in a nodal degeneration of the base torus. In flux \(a=0\), the normalization of the cover is a sphere with four pairs of points to be sewn. The global zero-\(q\) term therefore uses seed grades

\[
r_1+r_2+r_3+r_4=4n,
\tag{34}
\]

and actual sphere eight-point functions contracted with the four original grade-\(r_i\) coevaluations. For flux \(a=2\), the normalized covering of the nodal base sphere has cycle profile \((4,4,2,2)\). It is connected, and Riemann–Hurwitz gives

\[
2g-2=-8+(3+3+2+2)=2,
\qquad g=2.
\]

Two node pairs are then sewn to give the genus-four cover. The flux-two ground coefficient, at power \(q^{-n}\), already involves the actual genus-two seed vacuum block as a function of the branch position. Its zero-\(q\) coefficient uses two propagating seed grades with sum \(2n\), together with their original pairings. These are statements about the full flux-two block before the final electric projections; (33) identifies the projected ground sector at collision.

Consequently the finite-group projection in (29) does not turn the charged zero-\(q\) coefficients into dimensions of finite spaces. They remain complete OPE contractions, with coordinate transport and prime-form factors. Cancellation between the four projected channels is possible and would be useful, but no such cancellation is established by the holonomy calculation alone.
