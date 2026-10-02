# Order-nine shift at smaller defect

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note strengthens the fixed-rank-excess case of the [shifted quadratic theorem](lattice-order-nine-shift-quadratic.md). Type zero constrains the norm of the actual shift and permits a better choice of quadratic insertion. All statements concern actual lattice orbifolds.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$. Let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,
\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s,
\qquad D=3^e
\]

for the rational profile and the primitive twisted defect. Let $d_0$ be the rank modulo three of a Gram matrix of $K$. Then the canonical holomorphic orbifold $W$ satisfies

\[
\boxed{24\mid\dim W_n\quad\text{if }D\ge27.}
\tag{1}
\]

There is a stronger conclusion when the fixed Gram matrix has a unit part:

\[
\boxed{24\mid\dim W_n\quad\text{if }d_0\ge1\text{ and }D\ge9.}
\tag{2}
\]

For $d_0\ge3$, the earlier fixed-current argument already gives this conclusion without a defect lower bound. Thus the new cases in (2) have $d_0=1$ or $2$. No vanishing assumption on the shift, and no conformal-weight cutoff, is needed.

## Norm of the shift

Put $R=\mathbb Z_{(3)}$ and $v=9h$. The odd-order standard-lift convention gives $v\in K$. The fixed discriminant group $A_K=K^*/K$ has exponent dividing nine. In particular

\[
9Q(\lambda)\in\mathbb Z\qquad(\lambda\in K^*),
\quad Q(x)=\tfrac12B(x,x).
\tag{3}
\]

For example, $9B(\lambda,\lambda)$ and $81Q(\lambda)$ are integral, which implies (3), since nine is odd. The primitive twisted momenta lie in $K^*+h$, up to the harmless choice of sign for $h$. Therefore

\[
9\bigl(Q(\lambda+h)-Q(h)\bigr)
=9Q(\lambda)+B(v,\lambda)\in\mathbb Z.
\tag{4}
\]

The primitive oscillator minimum is $(3s+7t)/27$. Consequently the actual lowest conformal weight satisfies

\[
9\rho_g\equiv \frac{3s+7t}{3}+\frac{Q(v)}9\pmod{\mathbb Z}.
\]

Type zero means $9\rho_g\in\mathbb Z$, so

\[
\boxed{Q(v)\equiv-3t\pmod9,\qquad Q(v)\in3\mathbb Z.}
\tag{5}
\]

This uses the minimum of the actual shifted coset only through (4); it does not assume that $h$ itself is a shortest momentum. The standard-lift and character conventions are those in [Gemünden–Keller, Theorems 3.3, 3.7–3.8 and Corollary 3.4](https://arxiv.org/html/1802.10581v1). The shifted momentum coset and its conformal minimum are stated for arbitrary unimodular $L$ in [Möller–Scheithauer, Section 2.2, printed p. 7](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf#page=7).

## Fixed unit part

Choose rational vectors in $K$ whose reductions span a nondegenerate subspace of dimension $d_0$ in the fixed Gram space modulo three. Let $U_R$ be their $R$-span and let $P_U$ be orthogonal projection onto their rational span. Its Gram determinant is a unit of $R$. Hence

\[
P_U(L\otimes R)\subset U_R,
\qquad K\otimes R=U_R\perp K_1,
\qquad B(K_1,K_1)\subset3R.
\tag{6}
\]

The projection is rational, self-adjoint, and commutes with $\nu$, since its image is fixed pointwise. Put $v_U=P_Uv$. Equations (5)–(6) give

\[
Q(v_U)\in3R.
\tag{7}
\]

Suppose $d_0=1$ or $2$. There is a rational self-adjoint operator $S$, supported on $U_R$, with

\[
S(L\otimes R)\subset L\otimes R,
\qquad \operatorname{Tr}S\in R^\times,
\qquad q_S(v):=\tfrac12B(v,Sv)\in9R.
\tag{8}
\]

If $v_U\in3U_R$, take $S=P_U$. Otherwise unimodularity supplies $w\in U_R$ with $B(v_U,w)\in R^\times$. Define

\[
T(x)=B(x,w)w,
\qquad q_T(v)=\frac{B(v_U,w)^2}{2}\in R^\times,
\]

\[
\gamma=-\frac{Q(v_U)}{3q_T(v)}\in R,
\qquad S=P_U+3\gamma T.
\tag{9}
\]

All these data are rational. The operator is integral over $R$, self-adjoint, and supported on the fixed space. Moreover

\[
q_S(v)=0,
\qquad \operatorname{Tr}S\equiv d_0\pmod{3R}.
\tag{10}
\]

This proves (8), including when the primitive reduction of $v_U$ is isotropic. No nonisotropic vector orthogonal to $v_U$ is required.

For comparison, if $d_0=0$, every rational commuting integral operator $S$ satisfies

\[
q_S(v)\in3R,
\tag{11}
\]

because $Sv\in K\otimes R$ and its entire Gram matrix is divisible by three. Since $r\ne s$, the [complete local trace calculation](order-nine-fixed-trace.md#result) supplies such a self-adjoint $S$ with unit trace. The rational realization of that local operator is justified in the same note.

## Defect bound

Write

\[
A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b,
\qquad w=r-s>0.
\]

The fixed Gram matrix has $d_0$ unit elementary divisors, so $a_1+b=r-d_0$. The primitive defect formula and the exact fixed dimension of the cube defect group give

\[
2e=s+t-(a_1+2b),
\qquad k=t-b=2e+w-d_0.
\tag{12}
\]

Here $k$ is the dimension over $\mathbb F_3$ of the fixed space for the induced order-three action on the cube's finite symplectic label group. These formulas and the corresponding selected multiplicities are proved in [the shifted quadratic note](lattice-order-nine-shift-quadratic.md#cube-defect-and-exact-fixed-dimension).

The rank identity $r+2s+6t=24n$ implies $w\in3\mathbb Z_{>0}$. Therefore

\[
\begin{array}{c|c|c}
\text{case}&\text{defect assumption}&\text{consequence}\\ \hline
d_0=0&D\ge27&k\ge9\\
d_0\in\{1,2\}&D\ge9&k\ge5.
\end{array}
\tag{13}
\]

## Quadratic trace

For any of the unit-trace operators above, the invariant Heisenberg quadratic state $a_S$ satisfies

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n.
\tag{14}
\]

This is the primary weight-two identity established in [the shifted quadratic theorem](lattice-order-nine-shift-quadratic.md#actual-sector-and-quadratic-identity). Its untwisted invariant trace is integral over $R$; taking invariants uses a stable integral lattice, so no factor of nine is lost through a formal averaging denominator.

If $d_0=0$ and $D\ge27$, use (11). The first row of that theorem applies: a primitive insertion has denominator at most 27, a cube insertion has denominator at most three, and (13) provides more than the required selected cube multiplicity. Thus the total trace in (14) belongs to $R$.

Now let $d_0=1$ or $2$, $D\ge9$, and use (8). This operator is supported on the fixed space, so every twisted anomaly vanishes and its oscillator modes have integral frequencies. For a twist $g^j$, write its momentum as

\[
\beta=\pi_j\lambda-\frac{jv}{9},\qquad \lambda\in L,
\]

where $\pi_j$ projects onto the fixed space of $\nu^j$. Since $S\pi_j=S$,

\[
q_S(\beta)
=q_S(\lambda)-\frac{j}{9}B(\lambda,Sv)
+\frac{j^2}{81}q_S(v).
\tag{15}
\]

The first two numerators belong to $R$ and $q_S(v)\in9R$. Hence the momentum denominator is at most nine for primitive twists and at most three for the cube twists.

The primitive defect $D\ge9$ clears its denominator. A primitive twist's entire integer-weight part is selected, so no further division occurs. For a cube twist, the selected finite defect eigenspaces are divisible by $3^{\lceil k/2\rceil-1}$; this is at least nine by (13). Nonfixed momentum orbits retain the full cube defect $D_3$. Its symplectic label group has even dimension $2\log_3D_3\ge k\ge5$, so $D_3\ge27$. The selected cube trace is therefore integral as well. These statements hold in the integral closure of $R$ containing the operator and sector eigenvalues, and rationality of (14) brings their sum back to $R$.

In either case, unit trace in (14) implies $3\mid\dim W_n$. Combining this with the established divisor eight proves (1)–(2) for $d_0\le2$.

For completeness, if $d_0\ge3$, the shift-invariant current lattice

\[
K_0=\{x\in K:B(h,x)\in\mathbb Z\}
\]

has cyclic quotient $K/K_0$ of order dividing nine. Its image modulo three has codimension at most one, so restricting the Gram form can lower its rank by at most two. It therefore contains a current of norm a unit at three. The [fixed-current quadratic argument](order-nine-fixed-kernel.md#general-current-criterion) applies without a defect bound. This completes the result.

## Scope and review

These conclusions strengthen the earlier sufficient condition $r>s$, $D\ge81$. They use the norm congruence imposed by actual type zero, rather than an unrestricted rational shift. They leave smaller defects outside the stated criteria to the other available cutoff and fixed-current tests; they do not settle the remaining order-nine class in general.

The author, shifted-quadratic author, local-adjoint reviewer, local-algebra integration reviewer, and research lead passed the complete saved mathematical argument. A further independent whole-note reviewer and two focused readers passed the stable file, including the primary-source bridge. The reviews checked the actual type-zero norm congruence, rational fixed-unit splitting, isotropic-safe rank-one correction, defect bounds, both selected-sector denominators, and the fixed-current case. The corrected source references and the nonfixed cube-defect bound passed final readback. Final review status: **PASS**. The note is frozen. No numerical test is needed for these exact arguments, and no frozen predecessor note is modified.
