# A cyclic Jordan criterion for the pairing transfer

Date: 2026-10-07. This bounded argument explains the [Fibonacci row certificate](2026-10-07-nonpointed-transfer-gate.md) and determines exactly when its scalar-multiplier generalization can work. It is a theorem about a finite linear-algebra mechanism, with a conditional application to actual VOA branching data. It supplies neither universal common-subalgebra existence nor a VOA counterexample. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) retain the full research objective.

## Exact criterion

Let \(k\) be a field of characteristic three, \(H\) a finite-dimensional vector space, and \(U\in\operatorname{GL}(H)\) satisfy \(U^3=I\). Let \(J_s\), for \(1\le s\le3\), denote the unipotent Jordan block of size \(s\). Write

\[
H\cong J_1^{\,a}\oplus J_2^{\,b}\oplus J_3^{\,c},
\qquad r=\dim_k H=a+2b+3c.
\tag{1}
\]

On \(E=H\otimes H\), put \(N=U\otimes U\), and let \(P\) be the flip \(v\otimes w\mapsto w\otimes v\). Define the conjugation difference

\[
D:\operatorname{End}_k(E)\longrightarrow\operatorname{End}_k(E),
\qquad D(X)=NXN^{-1}-X.
\tag{2}
\]

For a scalar \(t\in k\), the complete criterion is

\[
\{t\in k:tP-I\in\operatorname{im}D\}
=
\begin{cases}
k,&a+b=0,\\
\{1\},&a=1,\ b=0,\\
\{-1\},&a=0,\ b=1,\\
\varnothing,&a+b\ge2.
\end{cases}
\tag{3}
\]

The right side records the allowed set of scalars in each case. In particular, if there is exactly one nonprojective Jordan block, \(t=r\pmod3\) works. If every block has size three, both \(I\) and \(P\) separately lie in \(\operatorname{im}D\). The criterion is valid over every field of characteristic three; there is no algebraic-closure assumption.

## Projective part

Regard \(H\) as a module for the cyclic group \(C_3\), with its generator acting by \(U\). Its projective modules are sums of \(J_3\). Tensoring a projective module with any finite module is projective: for a free summand \(kC_3\otimes W\), the change \(g\otimes w\mapsto g\otimes g^{-1}w\) converts the diagonal action into the regular action on the first factor.

If \(Q\) is projective, its endomorphism module for conjugation is \(Q\otimes Q^*\), also projective. On a regular \(C_3\)-module, every invariant is in the image of the norm \(1+g+g^2=(g-1)^2\). Thus

\[
\operatorname{End}(Q)^{C_3}
\subseteq(g-1)\operatorname{End}(Q).
\tag{4}
\]

If \(a+b=0\), then \(E\) is projective. Both \(I\) and \(P\) commute with \(N\), so (4) proves the first case in (3).

If \(a+b=1\), write \(H=L\oplus Q\), with \(L=J_1\) or \(J_2\) and \(Q\) projective. Then

\[
E=(L\otimes L)\oplus
\bigl((L\otimes Q)\oplus(Q\otimes L)\oplus(Q\otimes Q)\bigr).
\tag{5}
\]

The second parenthesis is projective and stable under both \(N\) and \(P\). Its contribution to \(tP-I\) lies in the conjugation-difference image by (4). It remains to examine \(L\otimes L\).

## Single residual block

For \(L=J_1\), the flip acts as the identity on the one-dimensional \(L\otimes L\). Its contribution is \((t-1)I\), giving \(t=1\).

For \(L=J_2\), two is invertible in \(k\), so

\[
L\otimes L=\operatorname{Sym}^2L\oplus\Lambda^2L
\cong J_3\oplus J_1,
\qquad
P|_{\operatorname{Sym}^2L}=1,\quad
P|_{\Lambda^2L}=-1.
\tag{6}
\]

To check the Jordan assertion directly, choose \(u,v\) with \(Uu=u\), \(Uv=v+u\). On the symmetric square, the nilpotent difference satisfies \((U-I)^2v^2=2u^2\ne0\), so its dimension-three block is \(J_3\). The exterior square is fixed. The \(J_3\) part vanishes in the quotient by conjugation differences, while the \(J_1\) part of \(tP-I\) is \((-t-1)I\). This gives \(t=-1\).

Necessity of these scalar values can be read without assuming that a solution respects the splitting: pair with the invariant projector onto the residual \(J_1\). The trace pairing annihilates every conjugation difference and evaluates the stated scalar on that line.

## More than one residual block

Suppose \(a+b\ge2\). Choose two distinct nonprojective summands \(L_i,L_j\) of \(H\), each of dimension one or two. Let \(X\) be the projector from \(E\) onto the ordered tensor summand \(L_i\otimes L_j\), along the complete tensor decomposition of (1). It commutes with \(N\). For every \(Y\),

\[
\operatorname{Tr}(XD(Y))
=\operatorname{Tr}\bigl((N^{-1}XN-X)Y\bigr)=0.
\tag{7}
\]

But \(P\) carries this ordered summand to the distinct summand \(L_j\otimes L_i\). Consequently

\[
\operatorname{Tr}(XP)=0,\qquad
\operatorname{Tr}(X)=\dim L_i\,\dim L_j\ne0\quad\text{in }k.
\tag{8}
\]

It follows that \(\operatorname{Tr}(X(tP-I))\ne0\) for every \(t\). This proves the last case of (3), and completes the criterion.

## Conditional modular application

In a paired category \(\mathcal C^2\boxtimes(\mathcal C^{\mathrm{rev}})^2\), the diagonal and crossed branching rows correspond to the two trace functionals

\[
A(Z)=\operatorname{Tr}(Z),\qquad
B(Z)=\operatorname{Tr}(PZ)
\quad\text{on }\operatorname{End}(H\otimes H).
\tag{9}
\]

This statement uses the dual labeling in the reversed factors. Assume the actual character representation and integral coefficient ring meet the local elliptic-integrality hypotheses of the Fibonacci note. For a normalized categorical matrix \(M=ST\), use \(\gamma=(ST)^2\), which still fixes the elliptic point \(\rho\). If \((ST)^3=\xi C\), where \(C\) is charge conjugation, then \(M^6=\xi^2I\). At a prime above three, rescale \(U=M^2\) to have \(U^3=I\), after a residue-field extension if necessary. Scalar factors cancel in its conjugation action.

The reversed factors carry the dual representation, so \(\gamma\) acts on the displayed endomorphism space by conjugation with \(U\otimes U\). Under the nondegenerate trace pairing, a row of the form \(x(\sigma(\gamma)-I)\) corresponds to a conjugation difference with \(N^{-1}\). This has the same image as (2). Therefore (3) exactly characterizes the scalar certificates

\[
tB-A\in\operatorname{row}_k(\sigma(\gamma)-I)
\tag{10}
\]

for this pairing model. It is not a statement about all possible branching algebras.

The same criterion holds for the full elliptic stabilizer, including charge conjugation. Indeed, let \(G\) be conjugation by \(M\otimes M\), so \(G^6=I\), and put \(R=tP-I\). Then \(GR=R\). In characteristic three, the minimal polynomial of \(G\) divides \((X-1)^3(X+1)^3\). The operator \(R\) belongs to its generalized \(+1\) space. On that space \(G+I\) is invertible, so
\[
R\in\operatorname{im}(G-I)
\quad\Longleftrightarrow\quad
R\in\operatorname{im}(G^2-I).
\tag{11}
\]
Both images split over the two generalized eigenspaces, so components in the other space cannot affect this equivalence. Also \(\operatorname{im}(G^3-I)\subseteq\operatorname{im}(G-I)\). Thus adding the charge-conjugation relation to the \(ST\) relation changes no certificate, and (3) gives precisely the allowed scalars for the full stabilizer row image. This statement concerns these modular relations on the full pairing representation; additional linear dependencies specific to actual character functions remain outside the criterion.

If the coefficient ring modulo three is a product of fields, this test is applied at every factor. A certificate at each factor with the same rational scalar \(t\) gives a certificate over that ring, which lifts to an integral relation modulo three. The existing elliptic-integrality argument then gives \(t\,d_W\equiv d_V\pmod3\) for the actual endpoints. A field extension does not alter solvability of this linear system over its original field. Ramified rings require a separate lifting argument; testing only their residue fields is not sufficient.

For Fibonacci, the categorical space has a single size-two Jordan block, so (3) explains the multiplier \(t=-1=2\). This conceptual description avoids a new search through all sixteen row variables. It does not imply that a modular category with global dimension prime to three has the necessary Jordan type. That stronger premise is a separate test, not a consequence of the conductor being prime to three.

## Review and scope

The author checked the complete proof, including the trace obstruction for arbitrary scalars and the charge-conjugation correction using \((ST)^2\). The existing non-pointed transfer reviewer independently read the original ten displays and the complete application: the projective endomorphism argument, invariant projectors, dual labeling, inverse-conjugation pairing, and product-of-fields lifting all pass. No correction was required. The reviewer also independently checked the complete-stabilizer lemma (11), including its image-space decomposition and charge-conjugation consequence. No canonical theorem is inferred from an unverified modular-category premise, and no actual endpoint construction is asserted here.
