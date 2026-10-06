# Odd primitive-eighth root replacement

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result, and the Markdown style skill is applied. This note constructs a root replacement in the odd fixed-form, zero-glue, fourth-defect-one order-eight branch. It retains the entire fourth fixed lattice and its action. The [companion transfer theorem](order-eight-odd-defect-one.md) constructs the compatible actual lift and proves the resulting Lin–Pei conclusion.

## Result

Let \(L\) be a positive definite even unimodular lattice of rank \(24n\), where \(n\) is odd. Let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order eight and type zero, with \(\widehat\nu\) a standard lift, \(\nu\) of order eight, and \(h\) fixed by \(\nu\). Assume that

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

both have full bilinear pairing content eight. Put

\[
r=\operatorname{rk}K,\qquad Q=L^{\nu^4},\qquad
B=L\cap\ker(\nu^4+1),\qquad
e=\log_2|Q^*/Q|-4r.
\]

Assume \(e=0\), the fourth twisted defect is \(D_4=1\), and \(P=K/\sqrt8\) is odd. The [zero-glue structure and defect formula](order-eight-even-zero-glue.md#local-structure-and-type) give

\[
\operatorname{rk}B=4r,\qquad B=\sqrt2C,
\]

where \(C\) is integral unimodular. Indeed, the elementary two-group \(B^*/B\) has order \(2^{4r}\), so all \(4r\) Smith factors of the Gram matrix of \(B\) are two. Thus \(B^*=\tfrac12B\), and dividing its pairing by two gives an integral unimodular form. Then \(C\) is odd, and its order-eight action has the stronger local classification

\[
(C\otimes\mathbb Z_2,\nu)\cong
(\mathbb Z_2^{4r},r\text{ negative four-cycles}).
\tag{1}
\]

Consequently the equivariant discriminant form of \(B\) is that of \(B_c=A_1^{4r}\) with \(r\) negative four-cycles. Transporting the existing graph produces a positive definite even unimodular lattice \(L_c\supset Q\perp B_c\) of rank \(24n\) and an order-eight isometry \(\nu_c\) such that:

* The entire lattice \(Q\) and its action are unchanged.
* Every nonidentity fixed sublattice and the full rational eigenvalue profile are unchanged.
* The two complete lattices with action are isometric over \(\mathbb Z_2\), identically on \(Q\otimes\mathbb Z_2\).
* The fourth power \(\nu_c^4\) is a product of reflections in the displayed \(A_1\)-roots, so every VOA lift of that fourth power is inner.

The local classification (1) holds more generally for every positive definite odd integral unimodular lattice \(C\) of rank \(4r\) with an isometry \(\nu\) satisfying \(\nu^4=-1\). The surrounding order-eight hypotheses are used to obtain this \(C\), prove its parity from \(P\), and transport the graph.

## Parity from the regular module

Reuse the established [regular splitting](order-eight-local-trace.md#local-splitting). In the zero-glue, fourth-defect-one branch it reads

\[
L_2=M\perp T_4,\qquad M\cong\mathbb Z_2[C_8]^r,
\]

where \(T_4\) has only primitive fourth-root constituents. Write \(v=\nu\), choose regular generators \(x_1,\ldots,x_r\) for \(M\), and put

\[
k_i=(1+v+\cdots+v^7)x_i,\qquad b_i=(1-v^4)x_i.
\]

The \(k_i\) form a basis of \(K_2\), and the \(v^j b_i\), \(0\le j\le3\), form a basis of \(B_2\). In this paragraph, \(C_2\) means the same underlying module as \(B_2\), with pairing divided by two. Set \(a_j=(x_i,v^jx_i)_L\). Symmetry gives \(a_{8-j}=a_j\). Then

\[
(k_i,k_i)_L/8
=a_0+a_4+2(a_1+a_2+a_3),
\]

\[
(b_i,b_i)_C
=(b_i,b_i)_L/2=a_0-a_4.
\tag{2}
\]

These two diagonal entries have the same parity, and every \(v^jb_i\) has the same norm as \(b_i\). Therefore

\[
P\text{ is odd}\quad\Longleftrightarrow\quad C\text{ is odd}.
\tag{3}
\]

This does not infer oddness from rank or from the ordinary discriminant genus. It uses the actual regular order-eight module. The established defect-one structure gives integrality and unimodularity of \(C\); the odd part of its parity is the only extra hypothesis needed below.

## Integral Hermitian form

Let

\[
E=\mathbb Q(\zeta),\qquad \zeta=\zeta_8,\qquad
F=\mathbb Q(\sqrt2),\qquad
\sqrt2=\zeta-\zeta^3.
\]

The action \(\zeta x=vx\) makes \(C\) a torsion-free module of rank \(r\) over \(O_E=\mathbb Z[\zeta]\). Define

\[
h(x,y)=\sum_{j=0}^3 (x,v^jy)_C\zeta^j.
\tag{4}
\]

Since \(v^4=-1\) and \(v\) is an isometry,

\[
h(vx,y)=\zeta h(x,y),\qquad
h(x,vy)=\bar\zeta h(x,y),\qquad
h(y,x)=\overline{h(x,y)}.
\]

Thus (4) is an \(O_E\)-valued Hermitian form. Its constant coefficient is the original pairing:

\[
(x,y)_C=\operatorname{coeff}_0h(x,y)
=\tfrac14\operatorname{Tr}_{E/\mathbb Q}h(x,y).
\tag{5}
\]

On \(O_E\), the coefficient pairing

\[
(a,b)\longmapsto\operatorname{coeff}_0(a\bar b)
\]

has Gram matrix \(I_4\) in \(1,\zeta,\zeta^2,\zeta^3\). In particular it is perfect. Equivalently, for \(z\in C\otimes\mathbb Q\),

\[
h(z,C)\subset O_E
\quad\Longleftrightarrow\quad
(z,C)_C\subset\mathbb Z.
\tag{6}
\]

For the reverse implication, all four coefficients in (4) are integral because \(v^jC=C\). Since \(C\) is unimodular, (6) proves that its Hermitian lattice is unimodular.

The form \(h\) is positive definite at both real places of \(F\). Indeed, \(E\otimes\mathbb R\cong\mathbb C\oplus\mathbb C\), and (5) expresses the real quadratic form as the positive constant \(1/2\) times the sum of the two Hermitian forms. Positive definiteness of \(C\otimes\mathbb R\) on the direct sum forces positivity on each summand separately.

For every \(x\), orthogonality and \(v^4=-1\) give

\[
(x,v^2x)_C=0,\qquad (x,v^3x)_C=-(x,vx)_C.
\]

Hence

\[
h(x,x)=(x,x)_C+\sqrt2(x,vx)_C\in O_F.
\tag{7}
\]

If \((x,x)_C\) is odd, this Hermitian norm is a unit at the unique prime above two. Therefore the dyadic Hermitian norm ideal is the full ring \(O_{E,2}\). This is the normal, unimodular case of the local classification.

## Determinant constraint

For completeness, \(O_E\) has class number one. Its discriminant has absolute value \(256\), so Minkowski's bound is

\[
\frac{4!}{4^4}\left(\frac4\pi\right)^2\sqrt{256}
=\frac{24}{\pi^2}<3.
\]

Every ideal class therefore contains an integral ideal of norm one or two. There is a unique prime above two, and it is generated by \(1-\zeta\), whose norm is two. Every class is principal. The ring of integers is \(\mathbb Z[\zeta]\): the discriminant excludes odd index, and the shifted polynomial \((X+1)^4+1\) is Eisenstein at two, giving the full local ring of integers there.

Thus \(C\) is free over \(O_E\). In an \(O_E\)-basis let \(H\) be its Hermitian Gram matrix. By unimodularity,

\[
\delta=\det H\in O_F^\times.
\]

By positivity at both real places, \(\delta\) is totally positive. The units of \(\mathbb Z[\sqrt2]\) are

\[
\{\pm(1+\sqrt2)^m:m\in\mathbb Z\}.
\]

Total positivity forces the positive sign and even exponent. Consequently

\[
\delta=(1+\sqrt2)^{2k}
=N_{E/F}\bigl((1+\sqrt2)^k\bigr).
\tag{8}
\]

In particular the determinant belongs to the trivial dyadic unit norm class. A proposed local obstruction with a nontrivial determinant norm class cannot be the positive definite global unimodular \(C\) in this branch.

## Dyadic classification

The extension \(E_2/F_2=\mathbb Q_2(\zeta_8)/\mathbb Q_2(\sqrt2)\) is ramified quadratic. The modular-lattice classification states that two modular Hermitian lattices of the same scale are isometric precisely when their ranks, norm ideals, and determinant norm classes agree. The form needed here is [Yu, Theorem 2.14, page 7 of the preprint](https://arxiv.org/pdf/1005.4825), reproducing Jacobowitz, Proposition 10.4; the determinant convention is defined on page 4. The [published version](https://intlpress.com/site/pub/files/_fulltext/journals/pamq/2012/0008/0004/PAMQ-2012-0008-0004-a014.pdf) places the statement on page 1127.

Compare \((C_2,h)\) to \(O_{E,2}^r\) with Hermitian matrix \(I_r\). Both are unimodular of rank \(r\). Equation (7) and oddness give the full norm ideal for \(C_2\), matching \(I_r\), and (8) gives the same determinant norm class. The classification yields

\[
(C_2,h)\cong(O_{E,2}^r,I_r).
\tag{9}
\]

Taking the constant-coefficient pairing recovers a \(\mathbb Z_2\)-isometry commuting with \(v\). On each copy of \(O_{E,2}\), the basis \(1,\zeta,\zeta^2,\zeta^3\) is orthonormal and multiplication by \(\zeta\) is

\[
(x_0,x_1,x_2,x_3)\longmapsto(-x_3,x_0,x_1,x_2).
\]

This proves (1). The proof did not require \(r\equiv0\pmod4\); that congruence belongs to the original order-eight branch, not to this stronger local isometry statement.

## Discriminant graph

Use the convention \(q_D(x+D)=(x,x)\bmod2\mathbb Z\). Since \(B\) has pairing \(2C\) on the same underlying module and \(C=C^*\),

\[
A_B=B^*/B\cong C/2C,\qquad
q_B(c\bmod2C)=\frac{(c,c)_C}{2}\bmod2\mathbb Z.
\tag{10}
\]

The isometry (1) preserves this quadratic refinement, including norms modulo four, and the action of \(v\). For \(B_c=A_1^{4r}\cong\sqrt2\mathbb Z^{4r}\) with negative four-cycles \(v_c\), it therefore gives

\[
\psi:(A_B,q_B,v)\xrightarrow{\sim}(A_{B_c},q_{B_c},v_c).
\tag{11}
\]

The orthogonal eigensublattices \(Q=L^{v^4}\) and \(B=L\cap\ker(v^4+1)\) are primitive. Since \(L\) is unimodular, its overlattice graph is an anti-isometry

\[
\phi:(A_Q,q_Q)\longrightarrow(A_B,q_B).
\]

It intertwines the induced actions because \(vL=L\). Define

\[
L_c=\{(x,y)\in Q^*\oplus B_c^*:[y]=\psi\phi([x])\}.
\tag{12}
\]

The graph in (12) is maximally isotropic, so \(L_c\) is even unimodular. It is positive definite and has the same rank as \(L\). The action \(v|_Q\oplus v_c\) preserves the graph and extends to \(L_c\). Its fourth power is \(+1\) on \(Q\otimes\mathbb Q\) and \(-1\) on \(B_c\otimes\mathbb Q\).

Each of the \(4r\) coordinate roots \(\alpha_i\in B_c\subset L_c\) has norm two; its reflection preserves the integral lattice \(L_c\). Their product is exactly the fourth power. Hence this fourth lattice isometry lies in the Weyl group of \(L_c\). Any VOA lift of it is inner, since root reflections have inner lifts and two lifts of one lattice isometry differ by a torus character.

Choose \(\psi\) as the reduction of the actual local isometry (1). Scaling that isometry by two and combining it with the identity on \(Q_2\) carries the original graph to (12), and hence gives

\[
(L_2,v)\cong((L_c)_2,v_c),\qquad
\text{identically on }Q_2.
\tag{13}
\]

Thus compatibility includes the original regular order-eight module and its form. The construction retains every nonidentity fixed sublattice, because each lies in \(Q\), as well as the rational eigenvalue profile and any prescribed vector \(h\in K\otimes\mathbb Q\subset Q\otimes\mathbb Q\).

## Arithmetic consequence

The [companion transfer theorem](order-eight-odd-defect-one.md) uses the same characteristic fixed shift, aligns the actions on \(V_Q\) by a rational torus conjugation, and matches every nonzero canonical trace pair. A shared rational quadratic operator on the primitive-fourth space proves that the critical seed difference is divisible by \(96\). The resulting companion comparison establishes

\[
12\mid\dim\bigl(V_L^{\operatorname{orb}(g)}\bigr)_n
\]

under the odd-\(P\) hypotheses above. This statement uses that linked transfer proof; local equivalence of lattices alone is not being substituted for a theta-series congruence. No even-\(P\) construction or conclusion is asserted here.

## Review

The defining Hermitian pairing, its integral duality, the regular-module parity comparison, global positivity, class-number argument, determinant norm constraint, and graph transport were derived explicitly. The supervising arithmetic reviewer, transfer author, and research lead independently checked the construction and the cited modular Hermitian classification, including its determinant convention and exact theorem location; the [root review](../msg/root-order-eight-transfer-review-2026-10-06.md) records the lead's mathematical and source checks.

After assembly, the author, transfer author, and supervising arithmetic reviewer freshly read the complete saved construction. The two authors cross-read the complete saved construction and transfer, and the supervisor read both. The [construction readback](../msg/2026-10-06-root-transfer-extension-review.md#saved-construction-readback) and [transfer readback](../msg/2026-10-06-dyadic-root-transfer-review.md#saved-transfer-readback) record those checks. They passed without a mathematical correction. The note retains the odd-form hypothesis and makes no even-\(P\) claim. Final saved-file review status: **PASS**.
