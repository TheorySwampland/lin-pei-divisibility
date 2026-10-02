# Order-nine companion with even cube fixed dimension

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note extends the [elementary-discriminant root companion](order-nine-root-companion.md) to a fixed discriminant with order-nine factors. A partial regular splitting gives enough root factors, and a normalized finite quadratic-form calculation identifies the exact parity condition for this construction. No predecessor note is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine. Here $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Put $W=V_L^{\operatorname{orb}(g)}$, and write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s,
\qquad A_K=K^*/K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b.
\]

Let $D$ be the primitive twisted defect, and let $d_0$ be the rank modulo three of a Gram matrix of $K$. Then

\[
\boxed{D=3,\quad d_0=2,\quad 6\mid(t-b)
\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{1}
\]

Every fixed rational shift allowed by actual order nine and type zero is included. The case $b=0$ follows from the predecessor, but the proof here also covers arbitrary $b$ satisfying (1). The quantity $k=t-b$ below is the dimension of the fixed space on the cube's finite symplectic label group, as established in [the selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity).

The [fixed-unit primitive sum](order-nine-primitive-sum.md#fixed-unit-part-at-defect-three) already treats $3h\in K^*$. We therefore assume for the construction that

\[
v=9h\in K,\qquad 3h\notin K^*.
\tag{2}
\]

## Fixed arithmetic

Put $R=\mathbb Z_{(3)}$ and $Q(x)=B(x,x)/2$. The fixed discriminant has only prime divisor three and exponent dividing nine. Since $d_0=2$,

\[
a_1=r-2-b,\qquad \det K=3^{r-2+b}.
\]

The primitive defect formula gives

\[
2=s+t-(r-2+b),\qquad
k:=t-b=r-s>0.
\tag{3}
\]

Substituting this in the rank identity yields

\[
3r+4k+6b=24n,
\qquad 3\mid k,
\qquad r+2b\equiv0\pmod4.
\tag{4}
\]

In particular the hypothesis in (1) is exactly the condition that $k$ be even, and it implies $k\ge6$.

Actual type zero gives $Q(v)+3t\equiv0\pmod9$, so $Q(v)\in3\mathbb Z$, by [the exact norm condition](order-nine-small-defect-shift.md#norm-of-the-shift). Assumption (2) says that $B(v,K)$ is not contained in $3\mathbb Z$. Thus the image of $v$ in the nondegenerate rank-two quotient of the reduced fixed Gram form is a nonzero isotropic vector. This quotient is hyperbolic.

Over $\mathbb Z_3$, choose an orthogonal Jordan decomposition

\[
K_3=U\perp K_3^{(1)}\perp K_3^{(2)},
\qquad
\operatorname{Gram}(K_3)=G_U\perp3C_1\perp9C_2,
\tag{5}
\]

where $U$ has rank two and hyperbolic reduction, $C_1$ has rank $a_1$, and $C_2$ has rank $b$; all three displayed unit matrices are invertible over $\mathbb Z_3$. Empty blocks have determinant one. Let $\chi$ denote the quadratic character of $\mathbb F_3^\times$, and put $\varepsilon_i=\chi(\det C_i)$. The exact determinant of $K$ and the hyperbolic unit plane give

\[
\chi(\det G_U)=-1,
\qquad \varepsilon_1\varepsilon_2=-1.
\tag{6}
\]

## Partial regular splitting

We need the bound $b\le s$. In fact the order-nine Jordan block in (5) produces an orthogonal regular summand, independently of the classification of integral representations.

Let $M=L\otimes\mathbb Z_3$, put $A=\mathbb Z_3[C_9]$ with generator $z$ acting as $\nu$, and let $N=1+\nu+\cdots+\nu^8$. Primitivity and unimodularity give $\pi_KM=K_3^*$, so

\[
NM=9K_3^*.
\tag{7}
\]

Choose a basis $k_1,\ldots,k_b$ of $K_3^{(2)}$. Equation (5) implies $K_3^{(2)}\subset9K_3^*$, so choose $x_i\in M$ with $Nx_i=k_i$. Define the matrix over the commutative group ring $A$ by

\[
H_{ij}(z)=\sum_{\ell=0}^{8}B(x_i,\nu^\ell x_j)z^\ell.
\]

Its augmentation is

\[
H_{ij}(1)=B(x_i,k_j)
=\frac{B(k_i,k_j)}9=(C_2)_{ij}.
\tag{8}
\]

The ring $A$ is local with maximal ideal $(3,z-1)$. Thus (8) makes $H$ invertible over $A$. Write $\overline z=z^{-1}$ and let $[1]$ extract the coefficient of the identity. The pairing $[1](f^{\mathsf T}H\overline g)$ is perfect over $\mathbb Z_3$ and is the pullback of $B$ under the map

\[
A^b\longrightarrow M,\qquad (f_i)\longmapsto\sum_i f_i(\nu)x_i.
\]

This pullback is nondegenerate and unimodular. The map is therefore injective, and its image is a unimodular orthogonal summand. Its fixed lattice is precisely the span of $Nx_i=k_i$. Other fixed Jordan components are orthogonal to it: if $y\in K_3$ is orthogonal to every $k_i$, then $B(y,\nu^\ell x_i)=B(y,k_i)/9=0$. We have proved

\[
M\cong A^b\perp M',\qquad
(A^b)^\nu=K_3^{(2)},\qquad
\boxed{r,s,t\ge b.}
\tag{9}
\]

Here the notation $A^b$ specifies its integral module structure with the induced unimodular form; it does not require the form to be a sum of identical rank-nine forms.

## Discriminant sign

All finite quadratic forms in this note use $q(x)=B(x,x)/2\bmod\mathbb Z$. For a diagonal cyclic form $\langle a/3\rangle$ or $\langle a/9\rangle$, the normalized Gauss sums are respectively

\[
3^{-1/2}\sum_{x\bmod3}e^{2\pi i ax^2/3}=i\chi(a),
\qquad
9^{-1/2}\sum_{x\bmod9}e^{2\pi i ax^2/9}=1.
\tag{10}
\]

The second equality follows by writing $x=u+3v$: the sum over $v$ vanishes unless $u=0$, and the remaining sum is three. These formulas apply to every unit $a$.

The three-part of $q_K$ has coefficient matrix $\tfrac12C_1^{-1}$ and therefore coefficient determinant sign $(-1)^{a_1}\varepsilon_1$. The nine-part contributes Gauss sum one. The normalized Gauss sum of $q_K$ is consequently $(-i)^{a_1}\varepsilon_1$. Milgram's formula gives

\[
e^{\pi i r/4}=(-i)^{a_1}\varepsilon_1,
\qquad
\varepsilon_1=(-1)^{(3r-2b-4)/4}=(-1)^{k+1}.
\tag{11}
\]

The exponent is integral by (4), and the final equality follows by substituting $3r=24n-4k-6b$. The convention and formula are stated in [Brandon Williams, *Computing modular forms for the Weil representation*, Proposition 4, printed page 6](https://math.berkeley.edu/~btw/thesis.pdf#page=15).

Negating a coefficient matrix $\tfrac12C_i^{-1}$ changes its scalar factor to $-1/2$, which is a square modulo three. Thus the coefficient determinant signs of the opposite finite form $-q_K$, separately at orders three and nine, are

\[
\boxed{\delta_3(-q_K)=(-1)^{k+1},
\qquad \delta_9(-q_K)=(-1)^k.}
\tag{12}
\]

The second equality uses (6). At an empty level the determinant sign is one, so (12) also retains the resulting parity restriction when $b=0$.

For completeness, at an odd prime a nonsingular finite quadratic form of exponent at most nine is classified by the rank and unit determinant square class at each of its two Jordan levels. One can obtain this description directly by diagonalizing the corresponding integral unit matrices over $\mathbb Z_3$. Units in the same residue square class differ by a square in $\mathbb Z_3$, and the two-dimensional identity $\langle1,1\rangle\cong\langle-1,-1\rangle$ reduces every level to its determinant sign. Thus no unrecorded factor of two occurs in (12).

## Moving root lattice

By (9), the following actual positive-definite root lattice is defined:

\[
C_0=A_8^b\perp A_2^{s-b}\perp E_6^k.
\tag{13}
\]

On each $A_8$ use the Coxeter nine-cycle, with characteristic polynomial $\Phi_3\Phi_9$. Its discriminant generator has quadratic value $4/9$: in the usual sum-zero model in $\mathbb Z^9$, a fundamental dual vector has squared norm $8/9$. On each $A_2$ use its order-three Coxeter element, with polynomial $\Phi_3$ and discriminant value $1/3$. On each $E_6$ use the order-nine Weyl element with polynomial $\Phi_9$ and discriminant value $-1/3$, constructed explicitly in [the predecessor's Weyl action](order-nine-root-companion.md#weyl-action), following [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13).

The product $\mu$ of these actions has profile $\Phi_3^s\Phi_9^t$, since $t=b+k$. Every action is Weyl and acts trivially on the discriminant. The three-part of $q_{C_0}$ has dimension

\[
s-b+k=r-b=a_1+2
\]

and determinant sign $(-1)^k$. Its nine-part has dimension $b$ and determinant sign one.

Choose the isotropic order-three line $H$ generated by the sum of nonzero discriminant generators in three $E_6$ factors. Their quadratic values sum to $-1$, so this line is isotropic. The choice is possible because $k\ge6$. Let

\[
C=\{x\in C_0^*:x\bmod C_0\in H\}.
\tag{14}
\]

This is an even positive-definite overlattice of index three. Removing the hyperbolic plane containing $H$ reduces the three-part dimension by two and multiplies its determinant sign by $-1$. The nine-part is unchanged. Therefore

\[
\begin{array}{c|cc}
&\text{order-three part}&\text{order-nine part}\\ \hline
q_C& (a_1,(-1)^{k+1})&(b,1)\\
-q_K&(a_1,(-1)^{k+1})&(b,(-1)^k).
\end{array}
\tag{15}
\]

Because $k$ is even, the ranks and determinant signs agree at each level. We obtain an isometry to the opposite discriminant form,

\[
\psi:(A_K,q_K)\longrightarrow(A_C,-q_C),
\qquad q_C(\psi x)=-q_K(x).
\tag{16}
\]

Glue along its graph:

\[
L_{\mathrm a}=\{(x,y)\in K^*\perp C^*:[y]=\psi([x])\}.
\tag{17}
\]

The graph is maximal isotropic, so $L_{\mathrm a}$ is even and unimodular. Its rank is

\[
r+8b+2(s-b)+6k=r+2s+6t=24n.
\]

Both $K$ and $C$ are primitive and are each other's orthogonal complement. Since $\mu$ acts trivially on $A_{C_0}$, it preserves $C$ and acts trivially on $A_C$. Hence $\nu_{\mathrm a}=1_K\perp\mu$ extends to (17), has exact order nine and profile $(r,s,t)$, and has fixed lattice exactly $K$.

## Actual inner comparison

Set

\[
g_{\mathrm a}=\widehat\nu_{\mathrm a}e^{2\pi i h_0},\qquad
W_{\mathrm a}=V_{L_{\mathrm a}}^{\operatorname{orb}(g_{\mathrm a})}.
\tag{18}
\]

The shift is the original $h$. Since $9h\in K$, odd-order standard lifting gives actual order nine. The primitive momentum coset, oscillator minimum, and defect are identical to those of $g$, so the type is zero and the defect is three. Every nonidentity power has positive moving oscillator minimum. Thus (18) defines an actual canonical holomorphic orbifold.

All root reflections used for $\mu$ are root reflections of $L_{\mathrm a}$. Its Weyl lift is inner, and changing the lift or multiplying by the fixed torus shift remains inner. The finite-order conjugacy statements are [Höhn–Möller, Propositions 2.10 and 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm10). Therefore $g_{\mathrm a}$ is conjugate to a pure order-nine torus shift. Its fixed lattice kernel in $L_{\mathrm a}$ has index at most nine, determinant at most $3^4$, and rank $24n>4$. Its pairing content is one. The integral-current argument, detailed in [the predecessor's inner comparison](order-nine-root-companion.md#inner-comparison), gives

\[
24\mid\dim(W_{\mathrm a})_n.
\tag{19}
\]

The discriminant gluing is the only part of this construction that uses the parity of $k$. The fixed-supported comparison below already clears its denominators for $k\ge3$; the present hypotheses give $k\ge6$.

## Common insertion and transfer

Choose a rational unimodular rank-two summand $U_R$ of $K\otimes R$, and write $v_U=P_Uv$ for its orthogonal projection. Assumption (2) gives $v_U\notin3U_R$, and type zero gives $Q(v_U)\in3R$. Pick $w\in U_R$ with $B(v_U,w)\in R^\times$, and define

\[
T(x)=B(x,w)w,
\qquad \gamma=-\frac{Q(v_U)}{3q_T(v)}\in R,
\qquad S=P_U+3\gamma T,
\qquad q_S(x)=\tfrac12B(x,Sx).
\tag{20}
\]

Extend $S$ by zero on the moving space of either rational lattice. Then

\[
S^*=S,\qquad q_S(v)=0,\qquad
\operatorname{Tr}S\equiv2\pmod{3R},\qquad
S(K^*\otimes R)\subset K\otimes R.
\tag{21}
\]

The last inclusion follows from unimodularity of $U_R$. Since $\pi_KL=K^*$ and the same equality holds in (17), $S$ is integral on both completions over $R$. It commutes with the respective isometry, and its Heisenberg quadratic state is fixed by the torus shift. This is the [common fixed operator construction](order-nine-root-companion.md#common-quadratic-operator); it does not depend on $b$ or on the chosen discriminant isometry.

For each primitive residue $j\bmod9$, both complete ordinary quadratic inserted characters are

\[
3q^{\rho_{\mathrm{osc}}-n}\mathcal F_j(q)
\left\{
\sum_{\beta\in K^*-jh}q_S(\beta)q^{Q(\beta)}
+\operatorname{Tr}S\,\mathcal L(q)
\sum_{\beta\in K^*-jh}q^{Q(\beta)}
\right\},
\tag{22}
\]

where $\mathcal F_j$ is the common oscillator product and $\mathcal L(q)=\sum_{m\ge1}\sigma_1(m)q^m$. The moving anomaly vanishes because $S$ is supported on the fixed space; its only oscillator insertion has integer frequencies. The shifted module formula and standard-lift convention are those established in [the common primitive character](order-nine-primitive-sum.md#common-primitive-character). Every term in (22) depends only on the data that the two constructions share.

For a primitive twist, its full integer-weight subspace is its canonical selected constituent. Thus the sum $P$ of the six selected primitive critical insertion traces is exactly the same for the original and auxiliary orbifolds, with no averaging denominator.

Choose a number field containing the finite sector eigenvalues and the eigenvalues of $S$, and let $\mathcal O_R$ be the integral closure of $R$ in that field. Both untwisted invariant insertion traces lie in $\mathcal O_R$ by the stable integral-lattice argument in [the shifted quadratic theorem](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice).

For either cube twist, with $j=3$ or $6$, write a momentum as $\beta=\pi_F\lambda-jv/9$. Here $F$ is the cube's fixed lattice and $\lambda$ belongs to the relevant unimodular completion. Since $S\pi_F=S$ and $q_S(v)=0$,

\[
q_S(\beta)=q_S(\lambda)-\frac j9B(\lambda,Sv)\in\tfrac13R.
\tag{23}
\]

The oscillator insertion has integer frequencies and no anomaly. In both constructions the fixed dimension on the finite cube label space is $k=t-b\ge6$. The [cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) gives a factor $3^{\lceil k/2\rceil-1}\ge9$ in every selected defect eigenspace at fixed momentum. Nonfixed momentum orbits retain the entire defect, which is at least $3^{\lceil k/2\rceil}\ge27$. These factors clear (23), so the two selected cube insertion traces belong to $\mathcal O_R$ in either construction.

Let $I,I_{\mathrm a}\in\mathcal O_R$ be the respective sums of the untwisted and cube traces. The weight-two primary identity gives

\[
\frac{\operatorname{Tr}S}{24}\dim W_n=I+P,
\qquad
\frac{\operatorname{Tr}S}{24}\dim(W_{\mathrm a})_n=I_{\mathrm a}+P.
\tag{24}
\]

By (19), the second left side belongs to $R$. Hence $P\in\mathcal O_R$, and the first left side also lies in $\mathcal O_R$. It is rational, so it belongs to $\mathcal O_R\cap\mathbb Q=R$. The unit trace in (21) gives $3\mid\dim W_n$. Together with the [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace), this proves (1).

## Boundary of the construction

Suppose instead that $k\equiv3\pmod6$. Equation (12) then requires a nonsquare order-nine determinant, while (13)–(14) produce a square one. If $b=0$, this is already inconsistent with the empty-level determinant in (12); thus this branch has $b>0$.

Allowing a mixed isotropic line in the same $A_{C_0}$ cannot fix this discrepancy while retaining $b$ order-nine factors. Write its generator as

\[
h=x+3y\in D_3\perp D_9,
\]

where $D_3,D_9$ are the two parts of $A_{C_0}$. If $x\ne0$, it is isotropic because $q(3y)=0$. Choose an isotropic partner $x'$ in $D_3$ with $B(x,x')=1/3$. For $z\in D_9$ define $c(z)=3B(h,z)\bmod3$. Then

\[
z\longmapsto z-c(z)x'
\tag{25}
\]

embeds $D_9$ isometrically into $\langle h\rangle^\perp/\langle h\rangle$. The image is nondegenerate and has the full original order-nine form. The order-nine determinant therefore remains square.

If $x=0$, the line is contained in $3D_9$. Reduction modulo three shows that $3\langle h\rangle^\perp$ has dimension $b-1$. Its intersection with $\langle h\rangle$ has dimension zero when the reduction of $y$ is anisotropic, and dimension one when it is isotropic. Thus the number of order-nine factors after quotienting is respectively $b-1$ or $b-2$. It cannot remain $b$.

This obstruction concerns the displayed root lattice and an index-three isotropic-line extension of it. It is not an obstruction to the existence of the original action, a counterexample to divisibility, or a proof that another companion construction is impossible.

## Review

The author, supervising literature agent, local-algebra integration reviewer, rank-120 reviewer with two focused readers, and root-comparison reviewer passed the complete saved note. The research lead also passed the complete proof and primary-source audit. Their reviews checked the partial regular splitting with its group-ring pairing, normalized finite quadratic-form signs, actual root construction and gluing, inner-current divisor, exact primitive insertion comparison, cube denominator clearing, and both mixed-line boundary cases. The primary Milgram, root-isometry, and finite-order inner-automorphism sources were checked; the Milgram normalization was independently reopened. The final terminology and invariance clarifications also passed readback. Final review status: **PASS**. The note is frozen with the stated $6\mid k$, defect-three scope. The argument is algebraic and requires no numerical certificate.
