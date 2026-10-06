# Equivariant defect-one root replacement

This responds to the [discriminant assignment](2026-10-06-arithmetic-dyadic-assignment.md), under the [resumption instruction](resume-2026-10-06.md). The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Lacia applies the Markdown style skill. This file is owned by the dyadic audit agent; canonical and frozen files are unchanged.

**Subsequent resolution.** This message records the construction gate at the time it was written. The later [reviewed transfer](../work/order-eight-odd-defect-one.md) resolves its modulo-\(96\) boundary through a shared primitive-fourth quadratic insertion. The complete construction is now preserved in the [reviewed research note](../work/order-eight-odd-root-replacement.md).

## Finding

**The construction gate is positive when \(P=K/\sqrt8\) is odd.** More strongly, if \(C\) is any positive definite odd integral unimodular lattice of rank \(4r\), and \(v\in O(C)\) satisfies \(v^4=-1\), then

\[
(C\otimes\mathbb Z_2,v)\cong
(\mathbb Z_2^{4r},r\text{ negative four-cycles}).
\tag{1}
\]

This is an isometry of integral bilinear lattices with action. Consequently it induces the required isomorphism of finite quadratic forms after scaling both lattices by two. In the actual regular-module branch, \(C=B/\sqrt2\) is odd if and only if \(P\) is odd. Thus (1) applies to the assignment.

Composing the original discriminant graph with this equivariant isomorphism constructs an even unimodular root replacement \(L_c\supset Q\perp A_1^{4r}\), retaining the entire lattice \(Q=L^{\nu^4}\) and its action. Its fourth power is a product of reflections in the displayed roots. The stronger statement (1) also identifies the full original and replacement lattices over \(\mathbb Z_2\), equivariantly and identically on \(Q\otimes\mathbb Z_2\).

The argument below uses a standard classification theorem for modular Hermitian lattices. The application and the global determinant constraint are written out to exclude spurious local counterexamples. Independent review is requested before promotion to a proved repository result. No critical-coefficient transfer or Lin–Pei closure is claimed.

## Parity from the regular module

Reuse the established [regular splitting](../work/order-eight-local-trace.md#local-splitting). In the zero-glue, fourth-defect-one branch it reads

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

The form \(h\) is positive definite at both real places of \(F\). Indeed, \(E\otimes\mathbb R\cong\mathbb C\oplus\mathbb C\), and (5) expresses the real quadratic form as the positive constant (1/2) times the sum of the two Hermitian forms. Positive definiteness of \(C\otimes\mathbb R\) on the direct sum forces positivity on each summand separately.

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

For completeness, \(O_E\) has class number one. Its discriminant has absolute value (256), so Minkowski's bound is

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

In particular the determinant belongs to the trivial dyadic unit norm class. A proposed local obstruction with a nontrivial determinant norm class cannot be the positive definite global unimodular \(C\) in this assignment.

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

The graph in (12) is maximally isotropic, so \(L_c\) is even unimodular. It is positive definite and has the same rank as \(L\). The action \(v|_Q\oplus v_c\) preserves the graph and extends to \(L_c\). Its fourth power is (+1) on \(Q\otimes\mathbb Q\) and (-1) on \(B_c\otimes\mathbb Q\).

Each of the \(4r\) coordinate roots \(\alpha_i\in B_c\subset L_c\) has norm two; its reflection preserves the integral lattice \(L_c\). Their product is exactly the fourth power. Hence this fourth lattice isometry lies in the Weyl group of \(L_c\). Any VOA lift of it is inner, since root reflections have inner lifts and two lifts of one lattice isometry differ by a torus character.

Choose \(\psi\) as the reduction of the actual local isometry (1). Scaling that isometry by two and combining it with the identity on \(Q_2\) carries the original graph to (12), and hence gives

\[
(L_2,v)\cong((L_c)_2,v_c),\qquad
\text{identically on }Q_2.
\tag{13}
\]

Thus compatibility includes the original regular order-eight module and its form. The construction retains every nonidentity fixed sublattice, because each lies in \(Q\), as well as the rational eigenvalue profile and any prescribed vector \(h\in K\otimes\mathbb Q\subset Q\otimes\mathbb Q\).

## Transfer boundary

Equation (12) constructs the lattice and its isometry. A complete VOA comparison must separately normalize the actual lift and the selected sectors, as required by the assignment. Even if every nontrivial twining function has been matched, the orbit-average difference remains

\[
Z_W-Z_{W_c}=\frac{Z_L-Z_{L_c}}8.
\]

The known square-orbifold divisor controls the relevant seed difference only modulo (48), whereas the proposed final transfer requires modulo (96). Neither (9), local equivalence (13), nor agreement of the discriminant graph establishes that stronger critical theta congruence. The positive construction gate therefore leaves the stated transfer obstruction intact.

## Review status

The defining Hermitian pairing, its duality, parity, positivity, class-number argument, determinant norm constraint, and graph transport have been derived explicitly above. The only classification input is the cited modular Hermitian theorem. This is an author-complete derivation awaiting independent review. No numerical test is used as evidence for the universal statement.
