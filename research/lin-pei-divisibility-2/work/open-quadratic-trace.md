# Open quadratic trace

Status: a canonical ring-valued quadratic refinement on the horizontal endomorphism target of the open four-point shape ring. Its marked identity has value \(n\dim V_n/4\), with the full order-four information retained. A scalar value on general shape-dependent classes requires an additional functional. No OPE comparison or vanishing is asserted.

## Domain

Let \(R\) be the supplied characteristic-zero DVR at two, with fraction field \(K\), and let \(M=M_n\) be its finite free grade-\(n\) VOA lattice, of rank \(D=\dim V_n\). Take the homogeneous degree-zero part of the parallelogram collision ring:

\[
S=R[\lambda,\lambda^{-1},(1-\lambda)^{-1},(1+\lambda)^{-1}],
\qquad \lambda=y/x,
\qquad \sigma(\lambda)=-\lambda^{-1}.
\tag{1}
\]

Regard this involution as an action of \(C_4\). Put

\[
H=1+\sigma,\qquad N_4=1+\sigma+\sigma^2+\sigma^3=2H,
\qquad q=\frac1{1-\lambda^2}.
\tag{2}
\]

Put \(A=S^\sigma\). Since \(q+\sigma q=1\), one has \(Hq=1\). Thus \(H:S\to A\) is surjective: \(H(qf)=f\) for \(f\in A\). Consequently

\[
N_4S=2A.
\tag{3}
\]

The horizontal target means exactly

\[
E=\operatorname{End}_R(M)\otimes_R S,
\qquad G=1\otimes\sigma.
\tag{4}
\]

There is no matrix conjugation in this action. It is the coefficient action obtained after the moving-origin gauge, but the calculation below only uses (4). Entrywise application of (3) gives

\[
\widehat H^0(C_4,E)
=E^G/N_4E
\cong\operatorname{End}_A(M\otimes_R A)/2\operatorname{End}_A(M\otimes_R A).
\tag{5}
\]

The module \(E\) is finite free over \(S\), and (5) is finite over \(A\). The shape dependence has not been reduced to a finite module over \(R\).

## Canonical ring-valued refinement

For an invariant endomorphism representative \(X\), define

\[
\boxed{\quad
q_A([X])=\frac n4\operatorname{Tr}_A(X^2)\pmod A
\quad\in\tfrac14A/A.
\quad}
\tag{6}
\]

The trace is the ordinary basis-independent trace on the finite free \(A\)-module \(M\otimes_R A\). A norm changes \(X\) to \(X+2Z\), and

\[
\frac n4\operatorname{Tr}_A\bigl((X+2Z)^2-X^2\bigr)
=n\operatorname{Tr}_A(XZ+Z^2)\in A.
\tag{7}
\]

Thus (6) is well defined on (5). Its polarization is \(n\operatorname{Tr}_A(XY)/2\pmod A\). It is intrinsic to the endomorphism algebra and requires no perfect invariant pairing on the VOA lattice.

The marked identity satisfies

\[
\boxed{\quad q_A([I_M])=\frac{nD}{4}\pmod A.\quad}
\tag{8}
\]

This value is zero exactly when \(4\mid nD\). Indeed, expansion at \(\lambda=0\) embeds \(S\) into \(R((\lambda))\); its constant coefficient gives an \(R\)-linear retraction \(S\to R\). Hence \(4S\cap R=4R\), and therefore \(4A\cap R=4R\). In particular \(R/4R\to A/4A\) is injective. For the integer \(nD\), membership in \(4R\) is equivalent to divisibility by four, including when \(R\) is ramified.

## Scalar functional

An explicit invariant \(R\)-linear functional is obtained from

\[
R'=R[\omega]/(\omega^2+\omega+1),\qquad
e:S\to R',\quad e(\lambda)=\omega,\qquad
\ell(a+b\omega)=a,
\qquad L=\ell\circ e\circ H.
\tag{9}
\]

The extension is finite étale because its discriminant \(-3\) is a unit. Evaluation is defined because \(\omega\), \(1+\omega=-\omega^2\), and \(1-\omega\) are units; the last has norm \(3\). Moreover,

\[
L\sigma=L,\qquad L(1)=2,\qquad
L(f)=2\ell(e(f))\in2R\quad(f\in S^\sigma).
\tag{10}
\]

On \(A\), the functional \(\ell_A=L|_A/2=\ell\circ e|_A\) is integral and sends \(1\) to \(1\). Applying the induced additive map \(\tfrac14A/A\to\tfrac14R/R\) to (6) gives

\[
\mathcal Q_{n,L}([X])
=\frac n8L\bigl(\operatorname{Tr}(X^2)\bigr)\pmod R
\quad\in\tfrac14R/R\subset K/R.
\tag{11}
\]

This scalar refinement is therefore also norm-independent. Its polarization is \(nL(\operatorname{Tr}(XY))/4\pmod R\), and its marked value is

\[
\boxed{\quad\mathcal Q_{n,L}([I_M])=\frac{nD}{4}\pmod R.\quad}
\tag{12}
\]

## Choice and scope

The scalar functional in (9) is additional data; the ring-valued refinement (6) needs no such choice. For comparison, let \(\operatorname{CT}\) take the constant coefficient in the expansion above and put

\[
L_0=\operatorname{CT}\circ H.
\tag{13}
\]

It satisfies \(L_0\sigma=L_0\), \(L_0(1)=2\), and \(L_0(A)\subseteq2R\), and gives the same marked value (12). However, for the invariant shape function

\[
u=\frac{\lambda^2}{(1-\lambda^2)^2},
\qquad \operatorname{CT}(u^2)=0,
\qquad e(u)=-\frac13,
\]

the refinements differ explicitly:

\[
\mathcal Q_{n,L}([uI_M])-\mathcal Q_{n,L_0}([uI_M])
=\frac{nD}{36}\pmod R.
\tag{14}
\]

Thus the scalar identity value is fixed by the normalization \(L(1)=2\), while scalar evaluation of the canonical ring-valued refinement depends on the chosen shape functional. Equation (6) is a quadratic operation on the invariant/norm quotient; it is not asserted to extend to an invariant quadratic function on the whole open module.

The [finite origin pushforward](collision-finite-trace.md) can transport this quadratic function across its connecting isomorphism for the horizontal endomorphism target, carrying the relative identity class \([u_4I_M]\) to \([I_M]\). The [translation-invariant weight-two maps](quadratic-tate-refinement.md#an-actual-translation-invariant-bridge) supply partial bridges with explicit output-weight, normalization and state-domain restrictions. They do not identify the required full VOA collision class with this degree-zero horizontal identity. That comparison and holomorphicity-based vanishing remain unproved.

The subsequent [actual OPE comparison](quadratic-ope-descent.md#the-coefficient-degree-twist-and-the-actual-diagonal-ope) computes the degree-twisted target explicitly and identifies its quadratic Tate quotient with this one. Reflection nevertheless forces the identical-input diagonal OPE, under the specified translation-invariant operator map, to have only odd Laurent shape powers; it cannot be the constant marked identity class. This does not exclude alternating dual-label sewing or a separate shape specialization. The same note gives an actual higher-Zhu quadratic pullback and records its boundary and coordinate-relation defects.
