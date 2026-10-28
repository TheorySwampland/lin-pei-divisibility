# A selected hyperelliptic jet and its arithmetic descent

The actual genus-three vacuum form admits a second finite scalar moment, obtained from the difference of fourth-order jets on two hyperelliptic branches. Its integrality is exactly equivalent to Lin–Pei divisibility. Thus eight transposition twists can see the selected obstruction even though double covers do not dominate the genus-three moduli space. The precise normalization is \(n/8\); it does not disappear under the cover correspondence.

This note proves the complex jet identity and its arithmetic equivalence. It does not prove that the selected cover moment is integral. The Hodge determinant, coordinate transport, and inverse invariant Gram tensors remain in the required comparison with an actual twisted block. These are author derivations awaiting independent review, developed jointly with the [permutation-operation branch](permutation-operation.md).

## Setup

Keep the notation of the [genus-three derivation](genus-three-arithmetic.md). For a strongly rational holomorphic complex VOA of central charge \(24n\), write

\[
Z_V(q)=\sum_{m\geq0}d_mq^{m-n},\qquad
D=d_n,\qquad
f=\Delta^nZ_V,
\]

\[
S=\sum_{r=1}^{n}\sigma_1(r)d_{n-r},\qquad
S_{\mathrm{even}}=\sum_{r=1}^{\lfloor n/2\rfloor}\sigma_1(r)d_{n-2r},
\]

\[
\beta=D-24S,\qquad
E=D+24S-48S_{\mathrm{even}}=\beta+48(S-S_{\mathrm{even}}).
\tag{1}
\]

Both \(\beta\) and \(E\) are integers congruent to \(D\) modulo 24. The name \(E\) in this note denotes this scalar, not a modular form or an elliptic curve.

Let \(F=F_{V,3}\) be the Hodge-normalized Siegel form of weight \(k=12n\), and put

\[
\mathscr D_n=\prod_{i=1}^{3}\Delta(\tau_i)^n,
\qquad
w_{ij}=2\pi i z_{ij}.
\]

For a general even-weight scalar Siegel form, write

\[
F=F_0+Q_{12}w_{12}^2+Q_{13}w_{13}^2+Q_{23}w_{23}^2
+Cw_{12}w_{13}w_{23}+O(w^4).
\tag{2}
\]

All brackets below extract coefficients, with no factorial. For the actual VOA form, \(F_0=f(\tau_1)f(\tau_2)f(\tau_3)\).

## A local hyperelliptic branch

Use elliptic theta constants \(\theta_2,\theta_3,\theta_4\), and let \(o\) denote the odd elliptic characteristic. The even genus-three theta characteristic \((o,o,e)\), for \(e\in\{2,3,4\}\), defines a theta-null branch through the totally decomposable locus. In genus three the branch is a local hyperelliptic branch. The theta-null description and the expansion near diagonal period matrices are treated in [Grushevsky–Salvati Manni, arXiv:2307.05238v2, §3 and §5.1](https://arxiv.org/html/2307.05238v2#S3).

Set

\[
x=w_{13},\qquad z=w_{23},\qquad
h_e(\tau_3)=2D_3\log\theta_e(\tau_3),\qquad
D_3=\frac{1}{2\pi i}\frac{\partial}{\partial\tau_3}.
\tag{3}
\]

Keep all three diagonal entries \(\tau_i\) fixed. Then the branch \(\Theta_{o,o,e}=0\) is an analytic graph

\[
w_{12}=\phi_e(x,z)=-h_e xz+O((x,z)^4).
\tag{4}
\]

Here the remainder has total degree at least four. To check the coefficient and the absence of a cubic term directly, use the theta-series definition. If \(A_{i,r}\) denotes the \(r\)-th moment of the elliptic theta series, then

\[
\Theta_{o,o,e}
=A_{1,1}A_{2,1}A_{3,0}
\left(w_{12}+\frac{A_{3,2}}{A_{3,0}}xz+\cdots\right),
\qquad
\frac{A_{3,2}}{A_{3,0}}=2D_3\log\theta_e=h_e.
\]

The coefficient of \(w_{12}\) is nonzero. The parity of the three elliptic theta series says that a monomial \(w_{12}^{a}x^{b}z^{c}\) can occur only when \(a+b,a+c\) are odd and \(b+c\) is even. The implicit solution consequently is odd in \(x\) and odd in \(z\). Its next possible monomials after \(xz\) have degree four.

Define the fourth jet on the branch by

\[
A_e=[x^2z^2]F(\tau_1,\tau_2,\tau_3;
w_{12}=\phi_e(x,z),w_{13}=x,w_{23}=z),
\tag{5}
\]

and put \(R=[w_{13}^2w_{23}^2]F\). Substitution in (2) gives the exact identity

\[
\boxed{A_e=R-h_eC+h_e^2Q_{12}.}
\tag{6}
\]

The terms in the degree-four remainder of \(\phi_e\) cannot contribute: \(F\) has no term linear in \(w_{12}\), and the first relevant terms are \(Q_{12}w_{12}^2\) and \(Cw_{12}xz\). Higher Taylor terms of \(F\) also cannot decrease degree after the substitution.

For distinct \(i,j\in\{2,3,4\}\), equation (6) yields

\[
\boxed{
C=(h_i+h_j)Q_{12}-\frac{A_i-A_j}{h_i-h_j}.
}
\tag{7}
\]

Two branches suffice if the quadratic jet is retained. Three branches recover \(R,Q_{12},C\) by interpolation. No assertion about arithmetic interpolation is implicit in this complex identity.

The codimension-one hyperelliptic locus therefore does not lose this selected jet. More generally, at a diagonal period matrix there are nine vanishing even theta constants, each with a nonzero linear term in one off-diagonal entry. Their product has leading term proportional to \((w_{12}w_{13}w_{23})^3\), of total degree nine. The individual local branches have to be distinguished; restricting to a single branch and forgetting its quadratic contact term would lose information.

## An integral theta unit

The pair \(e=3,4\) makes every arithmetic factor explicit. Put \(q=q_3\), \(t=q^{1/2}\), and define

\[
U(q)=\sum_{r\geq0}\sigma_1(2r+1)q^r
=1+4q+6q^2+8q^3+13q^4+\cdots.
\tag{8}
\]

Then

\[
U\in\mathbb Z[[q]]^\times,\qquad
U^{-1}\in\mathbb Z[[q]],
\]

\[
\boxed{h_3-h_4=4q^{1/2}U(q),}
\qquad
\boxed{h_3+h_4=-8\sum_{r\geq1}\sigma_1(r)q^r
+8\sum_{r\geq1}\sigma_1(r)q^{2r}.}
\tag{9}
\]

These formulas follow without choosing an arithmetic branch of a fractional theta power. The Jacobi products, in the nome \(t\), are

\[
\theta_3=\prod_{m\geq1}(1-t^{2m})(1+t^{2m-1})^2,
\qquad
\theta_4=\prod_{m\geq1}(1-t^{2m})(1-t^{2m-1})^2.
\]

Since \(h_e=t\,d\log\theta_e/dt\), logarithmic differentiation gives

\[
h_3-h_4=4\sum_{m\geq1}
\frac{(2m-1)t^{2m-1}}{1-t^{4m-2}}.
\]

Dividing by \(4t\), the coefficient of \(q^r\) is the sum of the divisors of \(2r+1\). For the sum, use

\[
\theta_3\theta_4
=\prod_{m\geq1}\frac{(1-q^m)^4}{(1-q^{2m})^2}.
\]

The product conventions are those of [NIST DLMF §20.5, equations 20.5.3 and 20.5.4](https://dlmf.nist.gov/20.5), with DLMF's nome equal to \(t\). Equivalently, the familiar theta identity is \(U=\theta_2^4/(16q^{1/2})\); equation (8) is the integral definition used here.

Substituting (9) into (7) gives

\[
\boxed{
\frac{q_3^{-1/2}}{U(q_3)}(A_3-A_4)
=4\bigl((h_3+h_4)Q_{12}-C\bigr).
}
\tag{10}
\]

In particular, the half-integral exponent disappears before taking the final constant term. The difference \(A_3-A_4\) changes sign under \(q_3^{1/2}\mapsto-q_3^{1/2}\); this is also visible from \(\tau_3\mapsto\tau_3+1\), which interchanges \(\theta_3\) and \(\theta_4\).

## The selected cover moment

Define a scalar of the actual form by

\[
\boxed{
\mathcal K_n(F)=\frac n8
\operatorname{CT}_{q_1,q_2,q_3}
\frac{q_3^{-1/2}U(q_3)^{-1}(A_3-A_4)}{\mathscr D_n}.
}
\tag{11}
\]

This is a finite coefficient functional. In the branch presentation it uses only terms with exponents at most \(n,n,n+\tfrac12\) in \(q_1,q_2,q_3\), respectively. All inverse-series weights from \(U^{-1}\) and \(\Delta^{-n}\) are integers. Equation (10) alternatively expresses it using the finite original quadratic and triangle jets, so no infinite analytic tail is hidden in (11).

**Proposition.** For every VOA in the specified class,

\[
\boxed{
\mathcal K_n(F_{V,3})
=-\frac{n^2\beta^2E}{144},
\qquad
\mathcal K_n(F_{V,3})\in\mathbb Z
\Longleftrightarrow 12\mid nD.
}
\tag{12}
\]

**Proof.** The quadratic Ward identity from the genus-three note is

\[
Q_{12}=H_{12}+\frac1{12n}D_1D_2F_0,
\]

where \(H_{12}\) has weight \(12n+2\) in the first and second variables. After division by \(\Delta_1^n\Delta_2^n\), its constant term in either variable vanishes by the residue theorem for a weakly holomorphic weight-two elliptic form. Thus

\[
\operatorname{CT}_{q_1,q_2}
\frac{Q_{12}}{\Delta_1^n\Delta_2^n}
=\frac{n\beta^2}{12}f(\tau_3).
\tag{13}
\]

The same note gives

\[
\operatorname{CT}\frac C{\mathscr D_n}=\frac{n\beta^3}{72}.
\tag{14}
\]

From (9),

\[
\operatorname{CT}_{q_3}(h_3+h_4)Z_V
=8(S_{\mathrm{even}}-S).
\tag{15}
\]

Using (10), (13), (14), and (15) in (11),

\[
\begin{aligned}
\mathcal K_n
&=\frac n2\operatorname{CT}
\frac{(h_3+h_4)Q_{12}-C}{\mathscr D_n}\\
&=\frac{n^2\beta^2}{3}(S_{\mathrm{even}}-S)
-\frac{n^2\beta^3}{144}\\
&=-\frac{n^2\beta^2E}{144}.
\end{aligned}
\tag{16}
\]

For the arithmetic equivalence, only primes two and three matter. If \(v_2(D)=0\) or \(1\), both \(v_2(\beta)\) and \(v_2(E)\) equal \(v_2(D)\). If \(v_2(D)\geq2\), both \(\beta,E\) are divisible by four, so the dyadic denominator in (12) is automatically removed. In the remaining cases, dyadic integrality is precisely

\[
2v_2(n)+3v_2(D)\geq4
\quad\Longleftrightarrow\quad
v_2(n)+v_2(D)\geq2.
\]

At three, if \(3\nmid D\) then \(3\nmid\beta E\), and integrality requires \(3\mid n\). If \(3\mid D\), then both \(\beta,E\) are divisible by three and the denominator is removed. Zero values cause no exception: \(\beta=0\) or \(E=0\) implies \(24\mid D\) by (1). This proves (12). ∎

The comparison with the original moment is exact:

\[
\boxed{
\mathcal K_n+\mathcal I_n
=\frac{n^2\beta^2}{3}(S_{\mathrm{even}}-S).
}
\tag{17}
\]

The right side is always integral at two. It is an integer whenever \(3\mid nD\), in particular under the selected genus-two condition \(nD^2/12\in\mathbb Z\). Hence on that branch, \(-\mathcal K_n\) and \(\mathcal I_n\) have the same remaining half-integral obstruction.

The scalar \(E\) also has the level-two expression

\[
E=\operatorname{CT}\bigl((2E_2(2\tau)-E_2(\tau))Z_V(\tau)\bigr).
\tag{18}
\]

This is a useful normalization check; it supplies no extra integrality beyond the explicit integer in (1).

## What a cover comparison must retain

A genus-three hyperelliptic curve is a double cover of the sphere with eight branch points. [Gui, arXiv:2111.04662v3, Theorem 2.2.6 and §3.2](https://arxiv.org/html/2111.04662v3#S2.SS2) identifies the corresponding permutation-twisted sphere block with the untwisted block on the cover and intertwines sewing. The theorem is over \(\mathbb C\). It does not assert that normalized coefficients belong to a local integer ring.

For the canonical section, [Carpi–Codogni, arXiv:2605.26972v1, Theorem 1.1](https://arxiv.org/html/2605.26972v1#S1) uses the quotient by the rank-one Heisenberg partition function to the central-charge power. Therefore a cover sewing function \(\mathscr Z_e(p)\), in sewing coordinates \(p\), enters (5) only after the following full conversion:

\[
A_e=[x^2z^2]
\left(
\mathscr H_e(p_e(x,z))\,
\mathscr Z_e(p_e(x,z))
\right).
\tag{19}
\]

Here \(p_e(x,z)\) is the actual conversion to the fixed-diagonal period chart, and \(\mathscr H_e\) includes both the Heisenberg quotient and the Hodge-frame conversion. For example, if \(\eta_1,\eta_2,\eta_3\) is a chosen algebraic Hodge frame and \(\nu_1,\nu_2,\nu_3\) is the normalized period frame, with

\[
\eta_1\wedge\eta_2\wedge\eta_3
=\det(M)\,\nu_1\wedge\nu_2\wedge\nu_3,
\]

then conversion of the coefficient of a section of \(\lambda^{12n}\) to the period frame multiplies it by \(\det(M)^{12n}\). In this convention the factor in (19) contains

\[
\det(M)^{12n}\,\mathscr Z_{M(1)}^{-24n}.
\tag{20}
\]

Neither the determinant nor its fourth jet may be replaced by its value at the nodal fiber. Products with lower jets contribute to the selected fourth-order coefficient. Coordinate transport can also change the diagonal entries before they are re-expressed in the fixed-\(\tau_i\) chart. Formula (19) records these contributions rather than declaring an unnormalized sewing coefficient equal to \(A_e\).

The twisted/untwisted correspondence transports the actual sewing tensors. If a sewing edge carries weight \(r\), its insertion in a basis of \(V_r\) is

\[
\operatorname{coev}_{r}
=\sum_{a,b}(G_r^{-1})_{ab}\,u_a\otimes u_b,
\tag{21}
\]

with \(G_r\) the original invariant Gram matrix. The complex block isomorphism does not replace (21) by an integral tensor. The corrected cubic representation of \(\mathcal I_n\) in [triangle-sewing.md](triangle-sewing.md) retains three grade-\(n\) copies of (21); (17) does not eliminate those copies or their descendant corrections.

The required arithmetic statement can consequently be made exact:

\[
\boxed{
n\operatorname{CT}
\frac{q_3^{-1/2}U(q_3)^{-1}(A_3-A_4)}{\mathscr D_n}
\in8\mathbb Z.
}
\tag{22}
\]

Equation (22) is equivalent to the target and concerns a difference of normalized cover jets. Even if the two branch expansions were individually integral, the involution \(q_3^{1/2}\mapsto-q_3^{1/2}\) would supply only a factor of two in their difference. It does not by itself give the factor of eight in (22). The missing factor must come from a further identity for the actual normalized block.

## Local arithmetic boundary

The separate [admissible-cover calculation](cover-admissible-local.md) identifies several geometric issues precisely.

* An admissible node with local ramification index \(e\) has target smoothing parameter \(t=s^e\). Pullback of formal power series along this substitution is coefficient-saturated over every base ring. The logarithmic differential relation \(d\log t=e\,d\log s\), however, has an actual \(e\)-torsion cokernel. Dividing a derivative by \(e\) is an additional operation, not a consequence of coefficient descent.
* For a rational spine with three elliptic tails, the leading period monomials are \(w_{ij}=u_{ij}t_it_j+\cdots\). Although the Jacobian determinant of the monomial map has a factor of two, the monomial substitution is coefficient-saturated. The selected triangle pulls back to the uniquely selected monomial \(t_1^2t_2^2t_3^2\). One must subtract the determinant and lower-jet contacts, not divide by the Jacobian determinant.
* Tame genus-three covers in residue characteristic two have odd ramification indices. A Hurwitz family that dominates all of \(\mathcal M_3\) needs degree at least seven by Riemann–Hurwitz and the branch-parameter count. This is a limitation on dominant families. Equations (6)–(12) show that dominance is unnecessary for this particular selected moment.
* The order of a cover or its deck group is not by itself an integrality obstruction. Faithfully flat coefficient descent and diagonalizable-group invariants must be distinguished from division by a constant-group averaging operator.

These points rule out two misleading shortcuts: neither a factor of two in a period-map Jacobian nor the codimension of the hyperelliptic locus alone excludes the selected cover approach. The surviving issue is arithmetic control of (19) and (21) in the exact difference (22).

## Research consequence

Eight-swap blocks provide a sufficiently rich geometric source for the selected genus-three obstruction. The useful next statement is the finite divisibility (22), with the full determinant, Heisenberg factor, coordinate map, and Gram coevaluation retained. Generic tame descent, monodromy integrality, or a complex one-dimensional block identification does not establish that statement.

This route therefore gives a new actual normalized scalar with the exact arithmetic strength of Lin–Pei, and a concrete two-branch interface for permutation OPE work. It does not yet settle the universal proposition.
