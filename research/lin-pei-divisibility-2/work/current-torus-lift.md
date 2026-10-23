# Current image and torus lifting

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This note isolates the algebraic-group step needed after the [critical conformal deformation](holomorphic-vacuum-regularity.md#the-socle-current-and-its-missing-limit). It proves that a rational semisimple conformal derivation with nonzero socle character exists, and states exactly what is needed to represent it by a weight-one current. The current representation is not proved. A finite-dimensional obstruction model shows that equivariance, the Frobenius pairing and Jordan closure alone do not supply it. The entry was read in full; no family divisibility scan or independent audit is undertaken.

## Setup

Let \(H=\bigoplus_{n\geq0}H_n\) be simple, rational, self-contragredient, \(C_2\)-cofinite and holomorphic. Use the critical conformal structure from the cited note, so there is a current \(u\in H_1\) with

\[
L_1u=1,\qquad D=u_0,\qquad D\omega=0,\qquad Db=-b,
\tag{1}
\]

where \(b\) generates the socle of the nontrivial local Frobenius algebra \(B=H_0\). Normalize its Frobenius functional by \(\lambda(b)=1\). At this conformal structure \(\lambda(1)=0\).

Let \(F\) be the nondegenerate invariant bilinear form associated with \(\lambda\), and let \(G=\operatorname{Aut}(H,\omega)\). Finite generation makes \(G\) an affine algebraic group, and its action on every finite-dimensional grade is rational. The relevant theorem is [Dong–Griess, Theorem 2.4](https://arxiv.org/html/math/0106051v1); this theorem does not impose CFT type. One may also obtain the algebraic realization directly by restricting to a finite homogeneous generating space and imposing all product and vacuum/conformal-vector relations as polynomial equations.

## The socle character

Since the invariant-form space of a simple self-contragredient VOA is one-dimensional, there is an algebraic character \(\chi:G\to\mathbb C^\times\) satisfying

\[
F(gx,gy)=\chi(g)F(x,y).
\tag{2}
\]

Its algebraicity can be seen entirely in degree zero. Automorphisms preserve the one-dimensional socle, and

\[
gb=\chi(g)b,
\tag{3}
\]

because \(\lambda(gb)=F(gb,1)=\chi(g)\lambda(b)\). Thus \(\chi\) is the ordinary character on a one-dimensional algebraic subrepresentation of \(B\).

For a weight-one current \(v\) with \(L_1v=a1\), invariance gives

\[
(v_0)^\dagger=-v_0-a\operatorname{id}.
\tag{4}
\]

Consequently, whenever \(v_0\) is a conformal derivation,

\[
d\chi(v_0)=-a.
\tag{5}
\]

In particular \(d\chi(D)=-1\), and \(\chi(e^{zD})=e^{-z}\). This sign agrees with \(Db=-b\) and \(\operatorname{Tr}_{H_n}D=-\frac12\dim H_n\).

## An integral torus derivation exists

Let \(A\) be the Zariski closure in \(G\) of \(\{e^{zD}:z\in\mathbb C\}\). It is a connected commutative algebraic group. Over \(\mathbb C\), it is the product of a torus and a connected unipotent group,

\[
A=T\times U.
\tag{6}
\]

Algebraic characters are trivial on \(U\). Since \(\chi|_A\) is nontrivial, its restriction to \(T\) is nontrivial. Choose a cocharacter \(\mu:\mathbb C^\times\to T\) with

\[
\chi(\mu(z))=z^m,\qquad m\in\mathbb Z\setminus\{0\}.
\tag{7}
\]

Put \(E=d\mu(1)\). The torus action on every \(H_n\) is a direct sum of algebraic characters, so \(E\) is semisimple on all of \(H\) and has integral eigenvalues. It is a conformal derivation and obeys

\[
Eb=mb,\qquad d\chi(E)=m.
\tag{8}
\]

Hence

\[
\widehat D=-E/m
\tag{9}
\]

is a rational semisimple conformal derivation with \(\widehat Db=-b\). Its rational spectrum has one uniform denominator, namely a divisor of \(|m|\).

This construction does not claim \(\widehat D=v_0\) for any \(v\in H_1\).

## The exact current condition

Define

\[
P=\{v\in H_1:L_1v\in\mathbb C1\},\qquad
I=\{v_0:v\in P\}\subseteq\operatorname{Lie}G.
\tag{10}
\]

These are precisely the weight-one currents whose zero modes preserve the conformal vector. Indeed, skew symmetry gives

\[
v_0\omega=-\tfrac12T^2L_1v,
\tag{11}
\]

and \(\ker(T^2|_B)=\mathbb C1\). The latter follows from \(\ker T=\mathbb C1\) for a simple VOA and the grading. The map \(P\to I\), \(v\mapsto v_0\), is \(G\)-equivariant, and \(I\) is a Lie ideal in \(\operatorname{Lie}G\).

The anomaly \(a\) in \(L_1v=a1\) depends only on \(v_0\): if \(v_0=0\), equation (4) forces \(a=0\). Thus (5) identifies the anomaly functional on \(I\) with \(-d\chi|_I\).

Write

\[
\mathfrak t_{\mathbb Q}=X_*(T)\otimes_{\mathbb Z}\mathbb Q
\subseteq\operatorname{Lie}T.
\tag{12}
\]

For the torus just constructed, the desired current exists if

\[
\boxed{\quad
(I\cap\mathfrak t_{\mathbb Q})\not\subseteq\ker d\chi.
\quad}
\tag{13}
\]

This is the precise rational lifting condition. Given such an element, rescale it rationally so that \(d\chi=-1\), lift it through \(P\to I\), and obtain a current \(v\) with \(L_1v=1\) and rational semisimple zero mode. The [scalar-level normalization](holomorphic-vacuum-regularity.md#the-scalar-level-normalization-problem) then replaces \(v\) by \(v+Tf\) without changing its zero mode or anomaly and makes \(v_1v\) scalar. The [spectral-flow obstruction](background-current-spectral-flow.md) gives the contradiction.

One sufficient hypothesis is that \(I\) is the Lie algebra of an algebraic subgroup of \(G\). Such a subgroup contains \(e^{zD}\), hence its Zariski closure \(A\), so \(\operatorname{Lie}T\subseteq I\) and (13) follows. Therefore the current-image algebraicity statement would imply the desired CFT-type conclusion in this situation.

Two weaker assertions do not suffice. Algebraicity of \(G\) only places the Jordan components and the cocharacters in \(\operatorname{Lie}G\). Even if \(I\) were closed under Jordan decomposition, a semisimple complex subspace of a torus Lie algebra can miss every nonzero rational cocharacter.

## A finite-dimensional obstruction model

The failure of the last implication persists in the presence of the exact Frobenius/similitude constraints. This is a model of the algebraic-group data, not an actual VOA and not a counterexample to the research target.

Let \(G_0=(\mathbb C^\times)^2\) with coordinates \((s,t)\). On

\[
B_0=\mathbb C[x]/(x^2),\qquad \lambda_0(1)=0,\quad\lambda_0(x)=1,
\tag{14}
\]

let \((s,t)x=s^{-1}x\). The Frobenius pairing \(\lambda_0(ab)\) has multiplier \(\chi_0(s,t)=s^{-1}\), and the socle has precisely that character.

Add a paired two-dimensional representation \(W=\mathbb Cy\oplus\mathbb Cz\) with

\[
(s,t)y=ty,\qquad (s,t)z=s^{-1}t^{-1}z,
\qquad F(y,z)=F(z,y)=1.
\tag{15}
\]

Together with \(F(1,x)=F(x,1)=1\), and all other basis pairings zero, this gives a nondegenerate symmetric form on \(B_0\oplus W\) with the same multiplier \(\chi_0\). Let \(H_s,H_t\) be the integral torus generators and set

\[
D_0=H_s+\sqrt2H_t,\qquad I_0=\mathbb CD_0.
\tag{16}
\]

The subspace \(I_0\) is a torus-stable Lie ideal, is the image of an equivariant map from a one-dimensional trivial representation, and is closed under Jordan decomposition. Its distinguished element is semisimple and satisfies

\[
D_0x=-x,\qquad D_0^\dagger=-D_0-\operatorname{id},
\qquad d\chi_0(D_0)=-1.
\tag{17}
\]

Nevertheless no nonzero \(aD_0\) has rational spectrum: the eigenvalues on \(x,y\) are \(-a,a\sqrt2\). If both were rational and \(a\neq0\), their ratio would make \(\sqrt2\) rational. Equivalently,

\[
I_0\cap(X_*(G_0)\otimes\mathbb Q)=0.
\tag{18}
\]

The Zariski closure of \(e^{\mathbb CD_0}\) is the whole two-dimensional torus. Thus passing to the algebraic closure creates exactly the missing integral directions; equivariance of the original image does not bring those directions back into that image. Any proof for \(H\) must use a further VOA constraint, beyond the displayed algebraic-group and pairing information.

## Literature boundary

[Han, Theorem 2.7](https://arxiv.org/html/2606.05854v5), states that all derivations are weight-one zero modes for simple rational VOAs of CFT type. It does not state the needed theorem for nontrivial \(H_0\). It cannot be used here by omitting that hypothesis.

A possible alternative is to use the original strongly rational CFT-type conformal base \(U\subset H\), before the critical conformal deformation. If every grading-preserving module-valued derivation \(U\to H\) were a zero-mode derivation, a current could be subtracted from \(E\) so that the remainder annihilates \(U\); one would then try to use the separability of the extension algebra to kill that remainder. The needed coefficient theorem is not supplied by Han's scalar-coefficient statement. [Qi, arXiv:2108.06566](https://arxiv.org/abs/2108.06566), proves the coefficient statement for positive-integral affine, Virasoro minimal-model and positive-definite lattice VOAs, for arbitrary \(\mathbb N\)-graded coefficient modules. Its abstract identifies the general assertion with the earlier Huang–Qi conjecture. This does not cover an arbitrary conformal base in the present universal problem.

A directly relevant recent source is [Yamskulna, arXiv:2609.22780v1, Section 4.1 and Proposition 4.10](https://arxiv.org/html/2609.22780v1#S4.SS1). It explicitly avoids assuming that the Heisenberg current image is algebraic, and proves that the Jordan parts are derivations without asserting that they are current zero modes. For regular non-CFT VOAs with local Gorenstein \(V_0\), its lattice construction separately requires semisimplicity of the relevant Heisenberg zero modes, full-rank integrality and cocycle compatibility. Its Section 5 also gives regular examples with nonsemisimple Heisenberg actions. Those results do not rule out a suitable replacement current, and the non-CFT solvable example does not impose self-contragredience or holomorphicity. They therefore identify the same structural gap rather than resolving the present stronger setting.

The remaining structural statement is therefore (13), or a stronger theorem that implies it. Rationality and holomorphicity may impose it, but the algebraicity of the ambient automorphism group and the existing scalar-coefficient innerness theorem do not establish it.

## Further development

The [relative lifting criterion](relative-current-lift.md) reduces a chosen torus lift to a finite linear system on generators of the original conformal base; separability proves that a solution extends to all of \(H\). The [socle-mode construction](socle-mode-current.md) supplies actual rational semisimple currents from weight-two unit detectors, including a normalization for monogenic \(H_0\). Such a detector is forced by [monogenicity and generation of the Zhu action in weights at most two](weight-two-socle-detector.md#a-monogenic-vacuum-algebra).

The later [Jacobi trace theorem](background-current-jacobi.md#nonscalar-level-extension) strengthens the obstruction: under the standing holomorphic hypotheses, \(L_1u=a1\) and real spectrum of \(u_0\) force \(a=0\), without semisimplicity, rational charges or scalar \(u_1u\). Thus (13) remains sufficient, while a real-spectrum anomalous current would already finish the contradiction. Existence of such a current in the general case remains unproved.

The [finite state compression theorem](finite-current-compression.md) now removes CFT type from the finite-representative step: a conformal derivation equal to one finite state zero mode is an actual current zero mode. More quantitatively, if homogeneous generators have weight at most \(s\), a state of weight at most \(W\) agreeing with the derivation through grade \(N\geq s+W-1\) already gives the lift. Thus a forced outer torus direction requires minimum representative weight at least \(N-s+2\) at every large cutoff. Local higher Zhu density does not supply the bound needed to contradict this alternative.
