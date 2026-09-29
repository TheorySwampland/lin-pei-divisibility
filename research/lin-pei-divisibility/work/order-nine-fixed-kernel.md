# Order-nine fixed kernel

The full [entry](../ENTRY.md) and [order-nine projection note](lattice-order-nine-projection.md) were read. This note first proves a fixed-current criterion for genuine order-nine lattice actions, then restricts the remaining lattice and shift arithmetic when the primitive third-root eigenspace is absent. In that residual case the nonprimitive twists lie above the critical grade.

## General current criterion

Let \(L\) be positive definite, even, and unimodular of rank \(24n\), and let \(g=\widehat\nu e^{2\pi i h_0}\) have actual order nine and type zero, with \(\nu\) of order nine and \(h\in K\otimes\mathbb Q\), \(K=L^\nu\). Write

\[
\operatorname{char}_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r+2s+6t=24n,\qquad t>0.
\]

Let \(A_K=K^*/K\), and write \(\ell(A_K)\) for its minimum number of generators. For every shift satisfying these actual order and type hypotheses,

\[
\boxed{
r>\ell(A_K)+2\quad\Longrightarrow\quad24\mid\dim W_n,
}
\tag{A}
\]

where \(W=V_L^{\operatorname{orb}(g)}\). In particular,

\[
\boxed{r>s+t+2\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{B}
\]

There is also a sufficient quadratic-form condition: if the Gram matrix of \(K\) modulo three has rank two and its nondegenerate quotient is anisotropic, then \(24\mid\dim W_n\).

To prove these statements, put \(K_0=\{k\in K:B(h,k)\in\mathbb Z\}\). Odd-order lifting and \(g^9=1\) give \(9h\in K\), so \(K/K_0\) is cyclic of order dividing nine. If \(B(K_0,K_0)\subset3\mathbb Z\), its image in \(K/3K\) is a totally isotropic subspace of codimension at most one. The reduced Gram matrix therefore has rank at most two. In rank two, its nonsingular quotient must be split. On the other hand, its rank is exactly \(r-\ell(A_K)\), because every nontrivial Smith factor is a power of three. This proves that either hypothesis in (A) or the anisotropic alternative supplies a pairing in \(K_0\) prime to three.

Both \(\det K\) and \(\det K_0\) are powers of three, since \(9K^*\subset K\) and \([K:K_0]\mid9\). Hence the pairing content of \(K_0\) is a power of three; the displayed pairing forces that content to be one. The lattice VOA \(V_{K_0}\) is fixed pointwise by \(g\). Its currents have integral semisimple charges on the actual extension \(W\), by the [surviving-current argument](lattice-shift.md#surviving-integral-current). The [integral-current trace criterion](voa-route.md#integral-charge-torus-criterion) now gives \(24\mid\dim W_n\).

Finally put \(\det K=3^a\). The primitive defect is \(3^{(s+t-a)/2}\), a positive integer by the [twisted-character calculation](lattice-order-nine-projection.md#primitive-character-and-cutoff). Thus \(\ell(A_K)\le a\le s+t\), which proves (B). Equivalently, a residual kernel with all pairings divisible by three would force \(a\ge r-2\), contradicting \(r>s+t+2\).

## Result

Let \(L\) be positive definite, even, and unimodular of rank \(24n\), and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

have actual order nine and type zero. Assume

\[
\operatorname{char}_\nu=\Phi_1^r\Phi_9^t,
\qquad t>0,\qquad r+6t=24n.
\tag{1}
\]

Thus the multiplicity called \(s\) in the projection note is zero. Put \(v=9h\in K\), let

\[
\chi(k)=e^{2\pi i B(v,k)/9},\qquad
K_0=\ker\chi,
\]

and suppose

\[
B(K_0,K_0)\subset3\mathbb Z.
\tag{2}
\]

Write \(\det K=3^a\), and let \(D=3^e\) be the primitive twisted defect. Then

\[
\boxed{
D<9\quad\Longrightarrow\quad
r=t=24k,\quad n=7k\quad(k\ge1),
}
\tag{3}
\]

with exactly two possible Smith patterns:

| Primitive defect | Smith factor of \(K\) | Surviving scaled lattice |
| --- | --- | --- |
| \(D=1\) | All \(r\) factors equal three | \(K/\sqrt3\) is even unimodular |
| \(D=3\) | Two factors equal one, the other \(r-2\) equal three | \((K_0+3K)/\sqrt3\) is even unimodular |

These are necessary patterns, not a classification of actual actions realizing them. Neither pattern forces \(3\mid n\). Throughout the residual case (2), every state in the \(g^3\)- and \(g^6\)-twisted modules has weight greater than \(n\); in particular their selected canonical constituents do not contribute at that grade. Their full defect is also at least \(3^{24}\) in the two small cases, but that divisibility is not used for the cutoff.

If \(K=0\), type zero instead forces \(3\mid n\), so the three-primary Lin–Pei condition is automatic. If \(7\nmid n\), (2) therefore forces \(D\ge9\); this is a defect bound, not a replacement for the missing projection subspace.

## Elementary discriminant

The absence of \(\Phi_3\) gives

\[
K=L^{\nu^3},\qquad
\pi_K=\frac{1+\nu^3+\nu^6}{3}.
\]

Primitivity and unimodularity give \(\pi_KL=K^*\). Consequently

\[
\boxed{3K^*\subset K.}
\tag{4}
\]

Thus the discriminant exponent divides three, improving the exponent-nine bound for general order-nine isometries. Every Smith factor of a Gram matrix of \(K\) is one or three. Let \(d\) be the number equal to one; then

\[
a=r-d.
\tag{5}
\]

If \(\chi\) is trivial, (2) gives \(d=0\). Otherwise its order is three or nine. Since \(K/K_0\) is cyclic, the image of \(K_0\) in \(K/3K\) is a hyperplane. By (2) it is totally isotropic for the reduced bilinear form. An adapted matrix has only its first row and column possibly nonzero, so

\[
\boxed{d\in\{0,1,2\}.}
\tag{6}
\]

When \(d=2\), its nondegenerate two-dimensional quotient is split: the hyperplane projects to an isotropic line.

The primitive defect from the projection note and the defect of the order-three power are

\[
D=3^{(t-a)/2}=3^e,
\qquad
D_3=3^{(3t-a)/2}=3^tD.
\tag{7}
\]

Here \(\nu^3\) has each nontrivial third root with multiplicity \(3t\), and its fixed lattice is still \(K\). These defects are independent of the momentum shift. Their integrality gives \(e\in\mathbb Z_{\ge0}\) and

\[
t=r-d+2e.
\tag{8}
\]

## Exact type condition

Odd-order standard lifts have the same order as their lattice isometry. The fixed shift commutes with the lift, so \(g^9=1\) gives \(v=9h\in K\). The standard-lift power and shifted-momentum normalizations are those checked in the [projection note](lattice-order-nine-projection.md#actual-power-and-sector), using [Gemünden–Keller, Theorems 3.3 and 3.8](https://arxiv.org/html/1802.10581v1) and [EMS, Theorem 5.13](https://arxiv.org/html/1507.08142v3#S5).

Write \(Q(x)=B(x,x)/2\). The primitive oscillator energy is \(7t/27\), and the momentum coset is \(K^*-h\). For \(\alpha\in K^*\),

\[
9\bigl(Q(\alpha-h)-Q(h)\bigr)
=9Q(\alpha)-B(\alpha,v)\in\mathbb Z.
\]

The last integrality follows from (4), evenness, and \(v\in K\). Thus type zero is equivalent to

\[
\frac{7t}{3}+\frac{Q(v)}9\in\mathbb Z,
\qquad\text{or}\qquad
\boxed{Q(v)+3t\equiv0\pmod9.}
\tag{9}
\]

This uses the shifted momentum coset, not the unshifted ground energy. In particular \(Q(v)\equiv0\pmod3\).

For \(K=0\), one has \(v=0\), \(t=4n\), and (9) gives \(3\mid n\), as asserted.

## Smith deficit

### No unit factor

If \(d=0\), the entire Gram matrix is divisible by three. Dividing it by three gives an integral even unimodular lattice \(J=K/\sqrt3\). Evenness survives because three is odd. Hence \(8\mid r\). Equation (1) also gives \(6\mid r\), so write \(r=24k\), with \(k\ge0\).

Equations (1) and (8) then give

\[
\boxed{e=2(n-7k).}
\tag{10}
\]

Thus \(e\) is even. If \(e<2\), it is zero, and \(n=7k\), \(t=r=24k\). Since \(n>0\), this has \(k\ge1\).

The character order is at most three because \(B(K,K)\subset3\mathbb Z\). Under the identification \(v=\sqrt3\,\bar v\) with \(\bar v\in J\), (9) reads \(Q_J(\bar v)+t\equiv0\pmod3\). If the character is trivial, then \(\bar v\in3J\), and therefore \(3\mid t\). No assertion that every permitted norm residue has an actual order-nine realization is needed.

### One unit factor

Suppose \(d=1\). Over \(\mathbb Z_3\), choose a Jordan decomposition with Gram matrix

\[
G=\operatorname{diag}(\varepsilon,3G_1),
\qquad\varepsilon\in\mathbb Z_3^\times,\quad
G_1\in\operatorname{GL}_{r-1}(\mathbb Z_3).
\]

Write \(v=(v_0,v_1)\). Equation (9) modulo three forces \(v_0=3w_0\). The character now has order at most three and is represented modulo three by the linear functional

\[
\ell(x_0,x_1)=\varepsilon w_0x_0+v_1^{\mathsf T}G_1x_1.
\]

It cannot be trivial, since \(d=1\). Its kernel hyperplane must have zero pairing for the form \(\varepsilon x_0y_0\). Thus that hyperplane is exactly \(x_0=0\), forcing \(v_1\in3\mathbb Z_3^{r-1}\). Consequently \(v\in3K\), and the character has exact order three. Equation (9) now gives \(3\mid t\).

Since \(3\mid r\), equation (8) implies

\[
2e=t-r+1\equiv1\pmod3,
\qquad
\boxed{e\equiv2\pmod3,\quad D\ge9.}
\tag{11}
\]

### Two unit factors

Suppose \(d=2\), and put

\[
\widetilde K=K_0+3K.
\]

Its image modulo three is the same isotropic hyperplane as that of \(K_0\). Thus \([K:\widetilde K]=3\) and \(B(\widetilde K,\widetilde K)\subset3\mathbb Z\). From (5),

\[
\det\widetilde K=3^2\det K=3^r.
\]

Therefore \(J=\widetilde K/\sqrt3\) is integral, even, and unimodular. This argument works for either possible character order, three or nine. Again \(r=24k\), and (1), (8) give

\[
\boxed{e=2(n-7k)+1.}
\tag{12}
\]

Thus \(e\) is odd and at least one. If \(e<2\), then \(e=1\), \(n=7k\), and \(r=t=24k\), with \(k\ge1\).

If the character order is three, a local Jordan decomposition \(G=G_0\perp3G_1\), with \(G_0\) of rank two, first forces the unit component of \(v\) to be divisible by three. The kernel hyperplane must contain the radical of the reduced form, so the remaining component is also divisible by three. Hence \(v\in3K\), \(3\mid t\), and \(e\equiv1\pmod3\). For character order nine, \(v\) may be primitive isotropic in the split unit plane; (9) retains its full norm-residue condition, and \(3\mid t\) is not inferred.

Equations (10)–(12) prove (3). They also show that the next possible primitive defects after the two small cases are at least nine in the first and second branches, and at least twenty-seven in the third branch. In the small cases, (7) gives \(D_3=3^{24k}\) or \(3^{24k+1}\).

## Nonprimitive cutoff

The residual inequality (6), together with primitive defect integrality, gives

\[
r\le a+2\le t+2.
\]

Combining this with (1) yields

\[
t\ge\frac{24n-2}{7}>3n\qquad(n\ge1).
\tag{13}
\]

The moving third-root multiplicity of \(\nu^3\) or \(\nu^6\) is \(3t\), so its oscillator vacuum energy is \(3t/9=t/3\). Any shifted momentum adds nonnegative energy. Therefore

\[
\boxed{
(V_L(g^3))_n=(V_L(g^6))_n=0,
\quad\text{hence}\quad
(X_{30})_n=(X_{60})_n=0.
}
\tag{14}
\]

This is a statement about the entire actual twisted module, so no character projection or division by three is involved.

For the canonical tower \(U=V_L^{\operatorname{orb}(g^3)}\), equation (14) further gives

\[
U_n=(V_L{}_n)^{g^3},\qquad
(U^k)_n=(V_L{}_n)^g,
\]

where \(k\) is the specific residual order-three automorphism. The [exact tower criterion](order-nine-elliptic-boundary.md#integer-grade-criterion) becomes

\[
\dim W_n\equiv
4\dim(V_L{}_n)^g-\dim(V_L{}_n)^{g^3}\pmod{24}.
\tag{15}
\]

When \(3\nmid n\), the first lattice order-three step makes the second term divisible by 24. Thus the remaining three-primary condition in this residual \(s=0\) branch is exactly \(3\mid\dim(V_L{}_n)^g\). This is a reduction to the untwisted invariant coefficient, not its proof.

## Actual theta coefficient

The remaining invariant coefficient has an exact expression in the two shift kernels. Put

\[
K_1=\ker\chi^3=\{k\in K:3\mid B(v,k)\},\qquad
E(\tau)=\frac{\eta(3\tau)^t}{\eta(\tau)^r\eta(9\tau)^t},
\qquad
C=\operatorname{CT}_q\bigl((3\theta_{K_0}-\theta_{K_1})E\bigr).
\]

Every primitive power has the same oscillator denominator. The lattice twining formula therefore gives, using the Ramanujan sum explicitly,

\[
\begin{aligned}
\sum_{\substack{j\bmod9\\(j,9)=1}}
\operatorname{Tr}_{V_L}\bigl(g^j q^{L_0-n}\bigr)
&=E\sum_{k\in K}q^{Q(k)}
\sum_{(j,9)=1}e^{2\pi i j B(v,k)/9}\\
&=3(3\theta_{K_0}-\theta_{K_1})E,
\end{aligned}
\tag{16}
\]

because the inner sum is \(9\mathbf1_{9\mid B(v,k)}-3\mathbf1_{3\mid B(v,k)}\). The standard-lift power is trivial on \(K\), as checked in the projection note; no additional phase enters (16). The eta quotient has leading power \(q^{-n}\) and integral subsequent coefficients, so \(C\in\mathbb Z\).

Ordinary cyclic averaging, together with \(d_U=\dim(V_L{}_n)^{g^3}\) from (14), now gives

\[
\boxed{
3\dim(V_L{}_n)^g=d_U+C.
}
\tag{17}
\]

For \(3\nmid n\), the remaining Lin–Pei condition is therefore exactly \(d_U+C\equiv0\pmod9\). Equation (17) retains the actual lattice theta series and shift kernels. No divisibility of this coefficient beyond the identity is asserted.

## Boundary and check

The fixed-current criterion supplies the actual positive branches (A)–(B) and the anisotropic-plane alternative. In the complementary \(s=0\) case, this note leaves two precise small-defect patterns, proves large primitive defect outside them, and removes the nonprimitive critical sectors by (14). The remaining work concerns untwisted and primitive-sector arithmetic, equivalently the invariant coefficient in (15). No prime-to-three projection subspace is constructed inside the absent \(\Phi_3\) component, and no assertion that a large primitive defect alone settles this remaining coefficient is made.

A direct integer enumeration through \(n=120\) checked all 2,703 tuples satisfying the displayed rank, defect, parity, and type-derived restrictions, including \(3\mid n\) when \(r=0\). The 34 tuples with \(e<2\) are exactly the two patterns in (3), for \(k=1,\ldots,17\). This is a check of the arithmetic deductions, not evidence of lattice existence for arbitrary tuples.

The supervising `/root/literature` route and the separate `/root/arithmetic_review/kernel_jump/even_fixed_form_review` reviewer independently passed the complete assembled note, including the current criterion, cyclic-kernel Smith bound, scaled-unimodular arguments, local character restrictions, exact type residue, nonprimitive cutoff, and theta-coefficient identity. The latter reviewer identified the omitted rank-zero type filter in the original enumeration; rerunning with that filter removed 80 tuples and confirmed the count above, with all 34 small-defect tuples unchanged. Final mathematical review status: **PASS**.
