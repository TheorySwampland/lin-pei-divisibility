# Positive coupon selection

Research date: 2026-10-27. This note isolates a concrete obstruction and a constructive repair for the auxiliary lifting tensors in the [reflection-positive character construction](reflection-positive-character-realization.md). The obstruction occurs for the actual lifting maps of any already unitary target: redundant word sources allow valid lifts with a negative degree-two invariant. The repair proves that equivariant rational coupons inherit reflection positivity from the original OPE tensors whenever their invariant denominators do not vanish. A bilinear spectral inverse supplies such coupons on an explicit selected range.

The deductions below concern the actual finite tensor systems used in that construction. They neither prove positivity of the original OPE contractions nor assert that a nonunitary VOA counterexample exists.

## Tensor convention

Let \(x\in T_{\mathbb C}\) be a finite package of actual OPE tensors, vacuum, and conformal vector in the convention of the preceding note. The real space \(T\) is a tensor representation of a compact product \(K\) of real orthogonal groups, with complexification \(G\). Write

\[
 \mathcal R(f)(x)=\int_K f(kx)\,dk.
 \tag{1}
\]

The unaugmented reflection-positivity condition is

\[
 \mathcal R(f^2)(x)\in\mathbb R_{\geq0}
 \quad\text{for every }f\in\mathbb R[T].
 \tag{2}
\]

Every real invariant polynomial has a real value under (2): apply (2) to \(f=p+s\) for arbitrary real \(s\), where \(p\) is invariant.

A word source \(P\) is a finite direct sum of tensor products of graded state spaces. It carries the positive reference real tensor-product form. Its evaluation

\[
 A(x):P_{\mathbb C}\longrightarrow Q_{\mathbb C}
 \tag{3}
\]

is linear on \(P_{\mathbb C}\), polynomial in \(x\), and \(G\)-equivariant. Here \(Q\) is a finite direct sum of graded state spaces. The map to be lifted is another polynomial equivariant map

\[
 F(x):D_{\mathbb C}\longrightarrow Q_{\mathbb C}.
 \tag{4}
\]

Thus a lifting coupon is a tensor \(R:D_{\mathbb C}\to P_{\mathbb C}\) satisfying

\[
 A(x)R=F(x).
 \tag{5}
\]

This covers the singular OPE, \(C_2\), and Zhu lifting maps. For the latter two, \(A\) need only cover the particular image of \(F\), rather than all of \(Q\).

All transposes below use the complex bilinear extensions of the reference real forms. They are written \(t\), and do not use complex conjugation.

## Redundant source obstruction

**Proposition 1.** The lifting equation (5), together with the unaugmented VOA tensors and all of their sewing identities, does not force reflection positivity for every allowed choice of lifting coupon. A redundant copy of a word source already gives a degree-two obstruction.

**Proof.** Replace \(P\) by \(P\oplus P\) and define

\[
 A'(u,v)=A(u)+A(v).
 \tag{6}
\]

This simply lists each allowed word twice. Given any solution \(R\) of (5), any map \(S:D_{\mathbb C}\to P_{\mathbb C}\), and any real \(t\), put

\[
 R_t=
 \left(\frac12R+itS,\ \frac12R-itS\right).
 \tag{7}
\]

Then

\[
 A'R_t=AR=F
 \tag{8}
\]

for every \(t\). The original VOA tensors have not changed.

For a coupon \(C:D_{\mathbb C}\to P_{\mathbb C}\), its full bilinear contraction is

\[
 q(C)=\operatorname{Tr}_D(C^tC).
 \tag{9}
\]

This is a \(G\)-invariant polynomial. In real orthonormal coordinates it is the sum of the squares of all coupon entries. Consequently it is also a sum of Reynolds-averaged squares of real linear coordinate functions, and augmented reflection positivity requires \(q(C)\geq0\).

The two cross terms in (7) cancel, giving the exact invariant identity

\[
 q(R_t)=\frac12q(R)-2t^2q(S).
 \tag{10}
\]

Choose a nonzero map \(S\) with real coordinates, so \(q(S)>0\). If \(q(R)\) is nonreal, (10) is nonreal for every \(t\). If \(q(R)\) is real, (10) is negative for all sufficiently large real \(t\). Either case violates augmented reflection positivity while preserving (8). \(\square\)

There is a particularly direct instance inside an already unitary target. Choose real coordinates and a nonzero real lift \(R\). Such a nonzero lift is required, for example, by a nonzero singular OPE map involving the conformal vector when \(c>0\). Set \(S=R\) and \(t=1\). Equation (10) becomes

\[
 q(R_1)=-\frac32q(R)<0.
 \tag{11}
\]

All unaugmented contractions still come from the original unitary VOA. Thus the obstruction is present even when genuine positive Gram data for the original VOA are already available.

The proposition addresses arbitrary chosen coupons. It does not obstruct existence of some good choice, as required by the earlier conditional construction. It shows that a proof must select the lift, constrain its kernel component, or show that its contractions are already controlled by the original tensor functional.

## Rational propagation

**Proposition 2.** Let \(C:T_{\mathbb C}\dashrightarrow U_{\mathbb C}\) be a \(G\)-equivariant rational map, where \(U\) is another real tensor representation. Suppose \(C\) has real coefficients and a common denominator \(\delta\in\mathbb R[T]^G\), with \(\delta(x)\ne0\). If \(x\) satisfies (2), then the augmented point \((x,C(x))\) satisfies reflection positivity.

The same conclusion holds for any finite collection of such coupons.

**Proof.** The invariant value \(\delta(x)\) is real and nonzero by (2). For a real polynomial \(f\) on \(T\oplus U\), clear denominators to obtain

\[
 f(t,C(t))=\frac{h(t)}{\delta(t)^N},
 \qquad h\in\mathbb R[T],
 \tag{12}
\]

for some \(N\geq0\). Equivariance of \(C\) and invariance of \(\delta\) give

\[
 \begin{aligned}
 \mathcal R_{\mathrm{aug}}(f^2)(x,C(x))
 &=\int_K f(kx,kC(x))^2\,dk\\
 &=\delta(x)^{-2N}\int_K h(kx)^2\,dk\\
 &=\delta(x)^{-2N}\mathcal R(h^2)(x)\geq0.
 \end{aligned}
 \tag{13}
\]

For finitely many coupons, use a product of their invariant denominators. \(\square\)

This is a direct transfer of the positive cone. It does not first assume that \(x\) is real or reconstruct a real VOA. In particular, coupons of the indicated form require no separate augmented positivity assumption.

## Surjective evaluation

Form the bilinear Gram operator

\[
 M=A A^t\in\operatorname{End}(Q_{\mathbb C}).
 \tag{14}
\]

It transforms by orthogonal conjugation on \(Q\). Hence

\[
 \Delta=\det M
 \tag{15}
\]

is a real-coefficient polynomial invariant in the original OPE data.

If \(\Delta(x)\ne0\), then

\[
 R_{\mathrm{can}}=A^tM^{-1}F
 \tag{16}
\]

is a \(G\)-equivariant rational coupon with real coefficients and invariant denominator \(\Delta\), and

\[
 A R_{\mathrm{can}}=F.
 \tag{17}
\]

Proposition 2 therefore transfers unaugmented positivity to this lift. At a real representative of the invariant fiber, (16) is the usual least-norm lift.

Over \(\mathbb C\), surjectivity of \(A\) alone does not imply \(\Delta\ne0\). The transpose in (14) is bilinear. The familiar unrestricted existence theorem for the Moore–Penrose inverse uses conjugate transpose and the implication \(AA^*=0\Rightarrow A=0\); see [Penrose, A generalized inverse for matrices, Theorem 1 and the preliminary identities](https://faculty.kfupm.edu.sa/math/jaafarm/lec-notes/Moore-Pinrose.pdf). That implication does not hold for \(AA^t\). The distinction is essential before a real representative is known.

## Selected spectral inverse

The maps used for \(C_2\) and Zhu witnesses generally have proper image. Their canonical lift can still be written using an invariant denominator, provided the required image avoids the generalized zero-eigenspace of \(M\).

Let \(N=\dim Q\). At the actual point \(x\), factor

\[
 \chi_M(z)=z^k p(z),\qquad p(0)=\delta\ne0.
 \tag{18}
\]

The degree \(k\) is fixed for this construction. The coefficients of \(p\) are coefficients of the characteristic polynomial of \(M\), hence are polynomial invariants. The condition that the lower \(k\) coefficients vanish is also invariant and is preserved throughout the invariant fiber.

For \(k>0\), let \(q(z)\) be the degree-\(<k\) Taylor truncation of \(1/p(z)\) at zero. For \(k=0\), set \(q=0\). Define

\[
 e(z)=1-p(z)q(z),\qquad
 b(z)=-\frac{p(z)-p(0)}{p(0)z},
 \tag{19}
\]

and

\[
 P_*=e(M),\qquad D_M=e(M)b(M).
 \tag{20}
\]

All coefficients are rational functions of invariant coefficients of \(\chi_M\), with denominators powers of \(\delta\). A common denominator \(\delta^{k+1}\) suffices. Equations (19) make sense also when \(p=1\): then \(P_*=D_M=0\).

**Lemma 3.** The operator \(P_*\) is the spectral projector onto the sum of the nonzero generalized eigenspaces of \(M\), and

\[
 M D_M=D_M M=P_*.
 \tag{21}
\]

The operator \(D_M\) is inverse to \(M\) on that range and is zero on its generalized zero-eigenspace.

**Proof.** By construction, \(e\) is divisible by \(z^k\) and \(e\equiv1\pmod p\). Therefore \(e^2-e\) is divisible by \(z^kp=\chi_M\), giving \(P_*^2=P_*\). The same congruences identify its action on the two primary spectral summands.

Also \(zb(z)=1-p(z)/p(0)\). Since \(e(z)p(z)\) is divisible by \(\chi_M(z)\), Cayley–Hamilton gives

\[
 M e(M)b(M)=e(M).
 \tag{22}
\]

Everything commutes because it is polynomial in \(M\). The spectral description follows. \(\square\)

Thus define the selected coupon

\[
 R_{\mathrm{sel}}=A^tD_M F.
 \tag{23}
\]

Its exact lifting defect is

\[
 F-A R_{\mathrm{sel}}=(1-P_*)F.
 \tag{24}
\]

Consequently the sufficient and necessary condition for this particular canonical coupon to solve (5) is the explicit identity

\[
 \boxed{\quad P_*F=F.\quad}
 \tag{25}
\]

After multiplying by a power of \(\delta\), (25) is a finite equivariant polynomial identity in the original OPE tensors. It is weaker than requiring the whole target \(Q\) to lie in the nonzero spectral range.

Under unaugmented reflection positivity, Proposition 2 applies to (23), because its denominator is invariant and nonzero. At a real representative, \(M=AA^t\) is positive semidefinite, so its zero-eigenspace is semisimple and \(D_M\) is its Moore–Penrose inverse. Then (23), when (25) holds, is the least-norm solution of \(AR=F\). The complex formula selects this real least-norm rule without importing complex conjugation into the original tensor functional.

The exact residual task is therefore finite: for each chosen OPE, \(C_2\), or Zhu evaluation map, establish (25) for its actual required right-hand side. Mere existence of some complex lift proves \(F(D)\subseteq\operatorname{im}A\), which can be strictly weaker.

## Actual image simplification

The \(C_2\) witness admits a useful choice of full target. Let \(N_C\) be the largest weight with \((V/C_2(V))_{N_C}\ne0\), and choose the word length \(K>N_C\). If \(E\) has weights from \(1\) through \(d\), every output of the \(K\)-fold \((-1)\)-product \(F_K\) has weight in \([K,Kd]\). For every such weight,

\[
 C_2(V)_h=V_h.
 \tag{26}
\]

Choose finite word-pair expressions for a basis of each of these entire grades. Their \((-2)\)-product evaluation gives a surjection

\[
 A_C:P_C\twoheadrightarrow
 \bigoplus_{h=K}^{Kd}V_h.
 \tag{27}
\]

Thus this witness may be made a full-target problem for the determinant in (15). Its nonvanishing remains an extra question; ordinary surjectivity does not resolve it.

There is also an exact Zhu-space identity:

\[
 O(V)=V_+:=\bigoplus_{h>0}V_h.
 \tag{28}
\]

Indeed, holomorphy and rationality give \(A(V)=\mathbb C\), and every positive-weight state acts by zero on \(V_0\), so \(V_+\subseteq O(V)\). Conversely, for homogeneous \(a,b\), each term of \(a\circ b\) has weight

\[
 \operatorname{wt}(a)+\operatorname{wt}(b)+1-j
 \geq \operatorname{wt}(b)+1>0,
 \tag{29}
\]

because the binomial coefficient vanishes for \(j>\operatorname{wt}(a)\). Hence \(O(V)\subseteq V_+\). This removes a possible vacuum component from the target of every actual circle evaluation. A chosen finite circle source can still have a proper or degenerate image inside its finite positive-weight target, so (28) does not establish (25).

## Rank boundary

A two-coordinate linear example makes that distinction precise:

\[
 A=\begin{pmatrix}1&i\end{pmatrix},\qquad
 F=1,\qquad AA^t=0.
 \tag{30}
\]

The map \(A:\mathbb C^2\to\mathbb C\) is surjective and \(AR=F\) has solutions, but (25) fails because \(P_*=0\). This example is a statement about the finite linear-algebra step, not a VOA counterexample.

It also shows why positivity of the invariant quotient alone cannot preserve a lift relation that was expressed using an unspecified existential coupon. Under \(O(2,\mathbb C)\) acting on the source, the nonzero isotropic row \(A\) has zero in its orbit closure, while \(F\) is fixed. Every invariant polynomial at \((A,F)\) has the same value as at the real point \((0,1)\), so the unaugmented tensor pair satisfies (2). At that real point the lift equation has no solution. The missing information is precisely retained by (25), rather than by ordinary rank at the original complex point.

## Research consequence

The actual augmented problem can be divided more sharply than before:

* Arbitrary valid lifting maps cannot be assigned positivity from the original sewing data, by Proposition 1.
* Any finite collection of real equivariant rational lifting maps with nonvanishing invariant denominators inherits positivity from the original OPE system, by Proposition 2.
* Equations (16) and (23) provide such maps explicitly. Their extra requirements are the actual Gram determinant or the selected spectral-range identity (25).

The last requirement concerns a concrete finite contraction operator \(AA^t\) built from the actual word evaluations. Its characteristic coefficients are closed OPE contractions. This gives a specific finite invariant target for sewing or trace identities to control. The note proves neither that those identities force (25) for every target nor that they establish unaugmented reflection positivity.
