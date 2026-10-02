# Order-nine defect one with a fixed unit plane

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note proves an additional defect-one case by a direct root companion. The fixed unit plane provides one quadratic insertion shared by the two actual lattices. The proof transfers their primitive critical traces and controls the cube traces by the finite multiplicity theorem. No predecessor note is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,
\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine. Here $\widehat\nu$ is a standard lift and $\nu\in O(L)$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s,
\qquad A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b.
\]

Let $D$ be the primitive twisted defect, $d_0$ the fixed Gram rank modulo three, and $W=V_L^{\operatorname{orb}(g)}$. Then

\[
\boxed{D=1,\qquad d_0=2,\qquad
k:=t-b\text{ odd},\qquad k\ge7
\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{1}
\]

All actual allowed fixed shifts are included. The arithmetic below forces $k\equiv1\pmod6$ in this odd branch. The endpoint $k=1$ is not covered by this companion transfer.

The [fixed unit correction](order-nine-fixed-unit-correction.md#result) already proves the conclusion whenever $3h\in K^*$. The rest of the proof assumes

\[
v=9h\in K,\qquad 3h\notin K^*.
\tag{2}
\]

## Fixed arithmetic and finite form

Put $R=\mathbb Z_{(3)}$ and $Q(x)=B(x,x)/2$. The fixed discriminant has only prime divisor three. Since $D=1$ and $d_0=2$,

\[
a_1=r-2-b,\qquad \det K=3^{r-2+b},
\qquad s+t=r-2+b.
\]

Consequently

\[
k=t-b=r-s-2,
\qquad 3r+4k+6b=24n+4,
\qquad k\equiv1\pmod3.
\tag{3}
\]

The [partial regular splitting](order-nine-even-cube-companion.md#partial-regular-splitting), whose argument needs no defect assumption, gives $r,s,t\ge b$. Hence $k\ge0$; (3) then gives $k\ge1$. Odd $k>1$ is therefore exactly the range $k\equiv1\pmod6$, $k\ge7$ used in (1).

Type zero gives $Q(v)+3t\equiv0\pmod9$, so $Q(v)\in3\mathbb Z$. Assumption (2) makes the image of $v$ in the nondegenerate rank-two quotient of the reduced fixed Gram form nonzero. That vector is isotropic, so the quotient is hyperbolic.

Over $\mathbb Z_3$, write

\[
\operatorname{Gram}(K\otimes\mathbb Z_3)
=G_U\perp3C_1\perp9C_2,
\tag{4}
\]

with unit blocks of ranks $2,a_1,b$. Let $\varepsilon_U,\varepsilon_1,\varepsilon_2$ be their determinant square classes in $\mathbb F_3^\times$, written as signs. Then

\[
\varepsilon_U=-1,
\qquad \varepsilon_U\varepsilon_1\varepsilon_2=1.
\tag{5}
\]

Use the normalized finite quadratic form $q(x)=B(x,x)/2\bmod\mathbb Z$. The order-three part of $q_K$ has coefficient matrix $\tfrac12C_1^{-1}$; its normalized Gauss sum is $(-i)^{a_1}\varepsilon_1$. Each order-nine cyclic factor has normalized Gauss sum one. Milgram's formula therefore gives

\[
e^{\pi i r/4}=(-i)^{a_1}\varepsilon_1,
\qquad
\varepsilon_1=(-1)^{(3r-2b-4)/4}=(-1)^k.
\tag{6}
\]

The final equality uses (3). The normalization and one-dimensional Gauss sums are derived in [the even companion's discriminant calculation](order-nine-even-cube-companion.md#discriminant-sign), with primary Milgram source [Brandon Williams, Proposition 4, printed page 6](https://math.berkeley.edu/~btw/thesis.pdf#page=15).

Negating the finite form replaces the scalar $1/2$ by $-1/2$, a square modulo three. Thus its normalized coefficient determinant signs are

\[
\delta_3(-q_K)=\varepsilon_1=-1,
\qquad
\delta_9(-q_K)=\varepsilon_2=1,
\tag{7}
\]

where (5) and odd $k$ were used. An empty order-nine part has determinant sign one, consistent with (7).

## Actual direct companion

Set

\[
C=A_8^b\perp A_2^{s-b}\perp E_6^k.
\tag{8}
\]

Use the Coxeter nine-cycle on each $A_8$, the order-three Coxeter element on each $A_2$, and the fixed-point-free order-nine Weyl element on each $E_6$. The latter is the action from [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13), described explicitly in [the root companion](order-nine-root-companion.md#weyl-action). Their product $\mu$ has characteristic polynomial $\Phi_3^s\Phi_9^t$ and is trivial on the discriminant.

The discriminant generators of $A_8,A_2,E_6$ have quadratic values $4/9,1/3,-1/3$. Therefore $q_C$ has order-three rank $(s-b)+k=a_1$ with determinant sign $(-1)^k=-1$, and order-nine rank $b$ with determinant sign one. These match (7). Also

\[
\det C=3^{2b+s-b+k}=3^{r-2+b}=\det K.
\tag{9}
\]

The classification at the two odd-primary Jordan levels supplies an isometry to the opposite discriminant form,

\[
\psi:(A_K,q_K)\longrightarrow(A_C,-q_C),
\qquad q_C(\psi x)=-q_K(x).
\]

No intermediate isotropic extension of $C$ is needed. Glue directly along this graph:

\[
L_{\mathrm a}=\{(x,y)\in K^*\perp C^*:[y]=\psi([x])\},
\qquad \nu_{\mathrm a}=1_K\perp\mu.
\tag{10}
\]

This gives an actual positive-definite even unimodular lattice of rank $r+2s+6t=24n$. The action extends because $\mu$ is trivial on the discriminant. Its exact order, profile, fixed lattice, and primitive defect are respectively nine, $(r,s,t)$, $K$, and one.

Take the original shift and a standard lift:

\[
g_{\mathrm a}=\widehat\nu_{\mathrm a}e^{2\pi i h_0},
\qquad W_{\mathrm a}=V_{L_{\mathrm a}}^{\operatorname{orb}(g_{\mathrm a})}.
\tag{11}
\]

Since $9h=v\in K$, this has actual order nine. Its complete primitive conformal spectrum agrees with that of $g$, because the fixed lattice, shift, oscillator profile, and defect agree. It consequently has type zero. Every nonidentity power has positive moving oscillator minimum, so (11) is an actual canonical holomorphic orbifold.

The root action and torus shift are inner. Finite-order inner conjugacy, as in [Höhn–Möller, Proposition 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm12), and the [integral-current inner comparison](order-nine-root-companion.md#inner-comparison) give

\[
24\mid\dim(W_{\mathrm a})_n.
\tag{12}
\]

## Common fixed insertion

Choose a rational unimodular plane $U_R\subset K\otimes R$ splitting off its unit part, and let $P_U$ be its orthogonal projection. Put $v_U=P_Uv$. Under (2), $v_U\notin3U_R$ and $Q(v_U)\in3R$. Choose $w\in U_R$ with $B(v_U,w)\in R^\times$, and define

\[
T(x)=B(x,w)w,
\qquad \gamma=-\frac{Q(v_U)}{3q_T(v)}\in R,
\qquad S=P_U+3\gamma T,
\qquad q_S(x)=\tfrac12B(x,Sx).
\tag{13}
\]

Extend $S$ by zero on the moving space of either rational lattice. This is the [common fixed operator](order-nine-root-companion.md#common-quadratic-operator); its construction has no defect hypothesis. It gives

\[
S^*=S,\qquad q_S(v)=0,
\qquad\operatorname{Tr}S\equiv2\pmod{3R},
\qquad S(K^*\otimes R)\subset K\otimes R.
\tag{14}
\]

The last inclusion makes $S$ integral on both unimodular completions, independently of the graph isometry. It commutes with the respective isometry, and its Heisenberg quadratic state is fixed by the torus shift.

For each primitive residue $j\bmod9$, the two complete ordinary inserted characters agree exactly. Both have defect one, momentum coset $K^*-jh$, the same oscillator product, and the same weighted momentum series. Because $S$ is fixed-supported, its moving anomaly is zero and its oscillator insertion is simply $\operatorname{Tr}S\,\mathcal L(q)$, where $\mathcal L(q)=\sum_{m\ge1}\sigma_1(m)q^m$. This is the [primitive comparison formula](order-nine-root-companion.md#equality-of-primitive-insertion) with its common defect factor changed from three to one.

For a primitive type-zero twist, the full integer-weight subspace is its canonical selected constituent. Hence the sum $P$ of the six selected primitive critical insertion traces is shared exactly, with no averaging denominator. Equality of their untwisted or cube characters is not required.

## Integral remainder and transfer

Let $\mathcal O_R$ be the integral closure of $R$ in a common number field containing the finite sector eigenvalues and the eigenvalues of $S$. The untwisted invariant insertion traces belong to $\mathcal O_R$ in both orbifolds by the stable integral-lattice argument.

For a cube twist, indexed by $j=3$ or $6$, write its momentum as $\beta=\pi_F\lambda-jv/9$. Since $S\pi_F=S$ and $q_S(v)=0$,

\[
q_S(\beta)=q_S(\lambda)-\frac j9B(\lambda,Sv)\in\tfrac13R.
\tag{15}
\]

Its nonzero oscillator insertion has integer frequencies and the anomaly vanishes. In both lattices the fixed dimension on the finite cube label space is $k=t-b$. By [the selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity), each selected defect eigenspace at fixed momentum has dimension divisible by

\[
3^{\lceil k/2\rceil-1}\ge27,
\tag{16}
\]

using $k\ge7$. Nonfixed momentum orbits retain the full defect, of dimension at least $3^{\lceil k/2\rceil}\ge81$. These factors clear (15). Both selected cube insertion traces therefore belong to $\mathcal O_R$.

Write $I,I_{\mathrm a}\in\mathcal O_R$ for the respective sums of the untwisted and cube traces. The quadratic primary identity gives

\[
\frac{\operatorname{Tr}S}{24}\dim W_n=I+P,
\qquad
\frac{\operatorname{Tr}S}{24}\dim(W_{\mathrm a})_n=I_{\mathrm a}+P.
\tag{17}
\]

By (12), the second left side belongs to $R$, so $P\in\mathcal O_R$. The first left side is then integral over $R$ and rational, hence belongs to $R$. Its trace is a unit by (14), yielding $3\mid\dim W_n$. Combining this with the [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) proves (1).

## Scope and review

The result covers every shift under (1): the fixed unit correction handles $3h\in K^*$, and the companion above handles (2). The comparison would clear its cube denominator whenever $k\ge3$; in this odd arithmetic branch the next value after one is seven. At $k=1$, the general selected-multiplicity bound need not supply a factor three. The note makes no conclusion for that endpoint beyond the separately cited criteria. It also makes no claim for even $k$ in the fixed-plane defect-one setting.

The author, supervising literature agent, rank-120 reviewer, and root-comparison reviewer passed the complete saved note, including every displayed equation. Their reviews checked the exact rank relation, hyperbolic unit-plane implication, normalized Milgram signs, direct finite-form match and actual graph gluing, common fixed insertion, primitive equality at defect one, and selected cube denominator clearing. The good-shift dependency was independently read in full. Final review status: **PASS**. The note is frozen with the stated odd $k\ge7$ scope; $b=0$ and $s=b$ remain included, while $k=1$ and even $k$ remain outside this theorem. The proof is algebraic and requires no numerical certificate.
