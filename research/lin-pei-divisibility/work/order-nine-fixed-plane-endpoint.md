# Order-nine fixed-plane endpoint

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note treats the endpoint omitted from the frozen [fixed-plane defect-one comparison](order-nine-fixed-plane-defect-one.md). A choice of the companion's graph matches the fixed cube momenta. Modular covariance then compares the selected cube traces without requiring their individual integrality.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,
\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, with $\widehat\nu$ a standard lift and $\nu\in O(L)$ of exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s,
\qquad A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b.
\]

Let $D$ be the primitive twisted defect and $d_0$ the fixed Gram rank modulo three. Then

\[
\boxed{D=1,\qquad d_0=2,\qquad t-b=1
\quad\Longrightarrow\quad
24\mid\dim\bigl(V_L^{\operatorname{orb}(g)}\bigr)_n.}
\tag{1}
\]

This includes every allowed fixed shift and every $b\ge0$. Together with the predecessor, it covers all odd $k=t-b$ in the fixed-plane defect-one branch. The predecessor remains unchanged.

Put $R=\mathbb Z_{(3)}$, $Q(x)=B(x,x)/2$, and $v=9h\in K$. The [fixed unit correction](order-nine-fixed-unit-correction.md#result) proves (1) if $3h\in K^*$. Henceforth assume

\[
3h\notin K^*.
\tag{2}
\]

## Fixed arithmetic and cube defect

The [fixed arithmetic and finite-form calculation](order-nine-fixed-plane-defect-one.md#fixed-arithmetic-and-finite-form) applies at $k=1$. It gives

\[
r=s+3,\qquad t=b+1,\qquad
a_1=s-b+1,\qquad
s+2b+3=8n.
\tag{3}
\]

The partial regular splitting gives $s\ge b$. Write $u=s-b\ge0$. Over $\mathbb Z_3$ the fixed Gram form is

\[
G_U\perp3C_1\perp9C_2,
\qquad
\operatorname{rank}G_U=2,\quad
\operatorname{rank}C_1=u+1,\quad
\operatorname{rank}C_2=b.
\tag{4}
\]

The unit plane is hyperbolic modulo three by (2) and type zero. If $\chi$ is the quadratic character of $\mathbb F_3^\times$, the determinant signs are

\[
\chi(\det G_U)=-1,\qquad
\chi(\det C_1)=-1,\qquad
\chi(\det C_2)=1.
\tag{5}
\]

In particular, the opposite finite form $-q_K$, with $q(x)=B(x,x)/2\bmod\mathbb Z$, has coefficient determinant signs $-1$ at the three-level and $+1$ at the nine-level.

Let $V_1,V_3,V_9$ be the rational cyclotomic spaces, set $\sigma=\nu^3$, and put

\[
F=L^\sigma=L\cap(V_1\perp V_3),
\qquad T=L\cap V_9.
\]

The finite symplectic cube label space has even dimension $m$, and the fixed dimension of the induced $\nu$-action is $k=t-b=1$, by the [selected cube multiplicity calculation](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity). Its Jordan blocks over $\mathbb F_3$ have lengths at most three. Thus it has a single block; evenness forces $m=2$. Consequently

\[
D_3=3,\qquad
A_T\cong(\mathbb Z/3)^{3t-2}
=(\mathbb Z/3)^{3b+1},\qquad
\operatorname{rank}T=6b+6.
\tag{6}
\]

These conclusions also hold for the companion constructed below, since its profile and fixed discriminant agree with the original ones.

## Distinguished discriminant subgroup

Let $C=K^\perp\cap L$. The original unimodular lattice is a graph completion of $K\perp C$, and $\nu$ acts trivially on $A_C$. Since $D=1$,

\[
(1-\nu)C^*=C.
\tag{7}
\]

Indeed the left side is contained in $C$, and its index is one because $\det(1-\nu\mid C_{\mathbb Q})=3^{s+t}=\det C$.

For $i=3,9$, define subgroups of $A_C$ by

\[
H_i=\frac{C^*\cap V_i}{C\cap V_i}.
\tag{8}
\]

They inject into $A_C$, since their numerators lie in $V_i$. Equation (7), restricted to each rational constituent, gives

\[
|H_3|=3^s,\qquad |H_9|=3^t.
\tag{9}
\]

Both groups are killed by three: $\nu$ is the identity on $A_C$, and $\Phi_i(\nu)x=0$ implies $3[x]=0$ for $x\in C^*\cap V_i$. The two constituents are orthogonal, and their orders multiply to $|A_C|$. Thus

\[
H_3=H_9^\perp,
\qquad H_9=H_3^\perp.
\tag{10}
\]

Here orthogonal complements are taken using the nonsingular discriminant bilinear form on $A_C$. The radical of its restriction to $A_C[3]$ is $3A_C$. Since both $H_i$ lie in $A_C[3]$, (10) shows that both contain $3A_C$. Therefore

\[
H_9/(3A_C)
\text{ is a line in }
A_C[3]/(3A_C).
\tag{11}
\]

The quotient carries a nonsingular quadratic form of dimension $u+1$. We next determine the norm class of this line; dimension alone would not determine it.

## Norm of the line

Use the [partial regular splitting](order-nine-even-cube-companion.md#partial-regular-splitting) over $\mathbb Z_3$:

\[
M=L\otimes\mathbb Z_3=M_{\rm reg}\perp M',
\qquad M_{\rm reg}\cong\mathbb Z_3[C_9]^b.
\tag{12}
\]

The regular summand is unimodular and has fixed Gram form $9C_2$. Its complement is also unimodular and has profile $(r-b,s-b,t-b)=(u+3,u,1)$. Write $C=C_{\rm reg}\perp C'$ and $T=T_{\rm reg}\perp T'$ locally, using intersections with the moving space and with $V_9$, respectively. These are consequences of the orthogonal decomposition (12). No splitting of the residual lattice $C'$ between $V_3$ and $V_9$ is assumed.

To compute $q_{T_{\rm reg}}$, put $A=\mathbb Z_3[z]/(z^9-1)$ and $P=1+z^3+z^6$. In the regular construction its form is

\[
B(f,g)=[1]\bigl(f^{\mathsf T}\mathcal H(z)\overline g\bigr),
\qquad \mathcal H(1)=C_2,
\qquad \overline z=z^{-1}.
\]

The cube-fixed module is $P A^b$, of rank $3b$. Since $P^2=3P$, its Gram matrix is $3G$, where $G$ is the coefficient pairing for the reduction of $\mathcal H$ in $\mathbb Z_3[C_3]$. This matrix is a unit. Modulo three, the ring $\mathbb F_3[C_3]=\mathbb F_3[\epsilon]/(\epsilon^3)$ has three filtration quotients, and multiplication by $\mathcal H$ induces $C_2$ on each. The underlying coefficient pairing has determinant one. Hence

\[
\det G\equiv(\det C_2)^3\pmod3,
\qquad \chi(\det G)=1.
\tag{13}
\]

Unimodular gluing inside $M_{\rm reg}$ gives $q_{T_{\rm reg}}\cong-q_{F_{\rm reg}}$. The latter has coefficient matrix $-G^{-1}/2$ over $\mathbb F_3$; the scalar $-1/2$ is a square. Thus $A_{T_{\rm reg}}$ is elementary of dimension $3b$, with coefficient determinant sign $+1$.

For an elementary three-form of dimension $a$ and coefficient determinant sign $\delta$, the normalized Gauss sum is $i^a\delta$. Milgram's formula and (6) therefore give

\[
i^{3b+1}\delta(q_T)
=e^{\pi i(6b+6)/4}=i^{3b+3},
\qquad \delta(q_T)=-1.
\tag{14}
\]

It follows that $T'$ has discriminant of order three and that its finite quadratic form is the nonsquare line, with a generator of value $-1/3$. This calculation is local after applying the global signature formula; it does not claim a global orthogonal summand $T'$.

We now identify this line with (11). The local orthogonal decomposition $C=C_{\rm reg}\perp C'$ also decomposes $C^*$, so (7) holds separately on the two factors. The regular discriminant $A_{C_{\rm reg}}$ is pure nine-level of rank $b$. Its subgroup $H_{9,\rm reg}$ is killed by three and has order $3^b$, so

\[
H_{9,\rm reg}=3A_{C_{\rm reg}}.
\]

For the residual factor, (7) gives

\[
[C'^*\cap V_9:T']=\det(1-\nu\mid V_9')=3.
\]

There is always an inclusion $C'^*\cap V_9\subset T'^*$. Since $[T'^*:T']=3$ as well, this inclusion is equality. In particular, residual gluing between $V_3$ and $V_9$ cannot shrink the numerator in (8): the index forced by defect one already fills the entire dual of $T'$. We obtain

\[
\boxed{H_9=3A_{C_{\rm reg}}\perp A_{T'},
\qquad H_9/(3A_C)\cong\langle-1/3\rangle.}
\tag{15}
\]

All discriminants here are three-primary, so the local descriptions identify their full finite quadratic forms.

## Companion with matched fixed cube momenta

Take the direct root lattice

\[
C_{\rm a}=A_8^b\perp A_2^u\perp E_6
\tag{16}
\]

with the Coxeter nine-cycle on each $A_8$, the Coxeter three-cycle on each $A_2$, and the fixed-point-free order-nine Weyl action on $E_6$. As proved in the [actual direct companion construction](order-nine-fixed-plane-defect-one.md#actual-direct-companion), this action is trivial on its discriminant, has the required profile, and has $q_{C_{\rm a}}\cong-q_K$. The normalized values of the three root discriminants are $4/9,1/3,-1/3$.

For this root companion, $H_{9,\rm a}$ is the full three-torsion of the nine-level part together with the $E_6$ line. Indeed each $A_8$ contributes a killed-by-three subgroup of order three, each $A_2$ contributes zero, and $E_6$ contributes its whole discriminant. Equation (15) shows that the original $H_9$ has exactly the same description and line norm.

Choose an isometry

\[
\alpha:(A_C,q_C)\longrightarrow(A_{C_{\rm a}},q_{C_{\rm a}})
\quad\text{such that}\quad
\alpha(H_9)=H_{9,\rm a}.
\tag{17}
\]

For completeness, start with any full discriminant isometry and split its target orthogonally into a nine-level part $D_9$ and a three-level part $D_3$. Every subgroup of $A_{C_{\rm a}}[3]$ containing $3A_{C_{\rm a}}=3D_9$ is the full preimage of its image in $D_3$. The image of the original line and the $E_6$ line are both nonsquare and nondegenerate. Their orthogonal complements have the same dimension and determinant, so the isometry of the two lines extends to $D_3$. Extend this correction by the identity on $D_9$. This proves (17), including the case $u=0$.

Let $\psi:(A_K,q_K)\to(A_C,-q_C)$ be the original graph isometry to the opposite form, and use $\psi_{\rm a}=\alpha\psi$ to glue $K\perp C_{\rm a}$. The resulting $L_{\rm a}$ is positive definite, even, and unimodular. Its action $\nu_{\rm a}$ has exact order nine, the same fixed lattice and profile, and defect one. With the original $h$ and a standard lift, it gives an actual type-zero orbifold $W_{\rm a}$. The primitive conformal spectrum is unchanged. The root action is inner, and the [inner comparison](order-nine-fixed-plane-defect-one.md#actual-direct-companion) gives

\[
24\mid\dim(W_{\rm a})_n.
\tag{18}
\]

Let $F_{\rm a}=L_{\rm a}^{\nu_{\rm a}^3}$. The graph description of the original $F$ gives

\[
\pi_KF/K=\psi^{-1}(H_3).
\]

Taking the dual inside $K_{\mathbb Q}$ and using (10) gives

\[
\frac{F^*\cap K_{\mathbb Q}}K=\psi^{-1}(H_9).
\]

The same calculation applies to the companion. By (17), the resulting overlattices of the same $K$ coincide exactly:

\[
\boxed{F^*\cap K_{\mathbb Q}
=F_{\rm a}^*\cap K_{\mathbb Q}=:\mathcal B.}
\tag{19}
\]

This equality concerns actual momentum lattices inside $K^*$, rather than their isometry classes alone.

## Common insertion and modular comparison

Use the [common fixed insertion](order-nine-fixed-plane-defect-one.md#common-fixed-insertion). Explicitly, choose a rational unit plane $U_R\subset K\otimes R$, let $P_U$ be its orthogonal projection, and choose $w\in U_R$ with $B(P_Uv,w)$ a unit. With

\[
T_w(x)=B(x,w)w,\qquad
\gamma=-\frac{Q(P_Uv)}{3q_{T_w}(v)},\qquad
S=P_U+3\gamma T_w,
\]

extend $S$ by zero on the moving space in both lattices. Then

\[
S^*=S,\qquad q_S(v)=0,\qquad
\operatorname{Tr}S\equiv2\pmod{3R},\qquad
S(K^*\otimes R)\subset K\otimes R.
\tag{20}
\]

Thus $S$ preserves both unimodular completions, regardless of their graphs. Let $a_S$ be the corresponding invariant quadratic Heisenberg state in each VOA. Define the ordinary inserted and uninserted traces, in the canonical type-zero normalization, by

\[
A(i,j;\tau)=\operatorname{Tr}_{V_L(g^i)}
o(a_S)\phi_i(g)^j q^{L_0-n},
\qquad Z(i,j;\tau)=\operatorname{Tr}_{V_L(g^i)}
\phi_i(g)^j q^{L_0-n},
\]

and use a subscript $\rm a$ for the companion. The six full primitive inserted traces agree, by the predecessor's primitive comparison. At integer weight their full spaces are their canonical selected constituents, so their critical contributions agree exactly.

We also have

\[
A(0,j;\tau)=A_{\rm a}(0,j;\tau),\qquad
Z(0,j;\tau)=Z_{\rm a}(0,j;\tau)
\quad\text{if }(j,9)=1.
\tag{21}
\]

Only the lattice momenta in $K$ survive these traces. The standard lift is trivial on $K$, the phase is $e^{2\pi i jB(h,\lambda)}$, and the oscillator trace depends on the common profile. The insertion adds $q_S(\lambda)$ and the common fixed oscillator term $\operatorname{Tr}S\,\mathcal L(q)$, where $\mathcal L(q)=\sum_{m\ge1}\sigma_1(m)q^m$. Thus every item in (21) depends only on the already shared data.

For the modular step use the genuine weight-two primary

\[
p_S=a_S-\frac{\operatorname{Tr}S}{24n}\omega.
\]

The $\omega$ insertion is $(q\partial_q+n)Z$, so (21) also gives equality for $p_S$. The type-zero trace transformation has no phase at central charge $24n$, and sends the row pair $(i,j)$ to $(i,j)M$. This is [Gemünden–Keller, Theorem 2.3](https://arxiv.org/html/1802.10581v1#S2.Thmthm3), with the canonical normalization and inserted trace representation given by [van Ekeren–Möller–Scheithauer, Theorem 5.13 and its surrounding trace calculation](https://arxiv.org/html/1507.08142v3#S5.Thmthm13). The following explicit matrices send $(0,1)$ to the four required pairs modulo nine:

\[
\begin{array}{c|c}
(3,1)&\begin{pmatrix}1&0\\3&1\end{pmatrix}\\[3pt]
(3,2)&\begin{pmatrix}2&1\\3&2\end{pmatrix}\\[3pt]
(6,1)&\begin{pmatrix}1&0\\6&1\end{pmatrix}\\[3pt]
(6,2)&\begin{pmatrix}5&9\\6&11\end{pmatrix}
\end{array}
\tag{22}
\]

Each has determinant one. Apply covariance to $p_S$ and to the vacuum, then restore the $\omega$ term using the matching uninserted trace and its derivative. We obtain exact equalities

\[
A(a,j;\tau)=A_{\rm a}(a,j;\tau)
\qquad(a=3,6;\ j=1,2).
\tag{23}
\]

In the canonical normalization, $\phi_a(g)^3$ is the identity at integer weight for $a=3,6$, by Theorem 5.13 cited above. Hence the selected critical trace is one third of the sum of the critical traces with $j=0,1,2$. By (23), the difference of the selected cube critical traces is exactly

\[
\frac13\operatorname{CT}
\bigl(A(a,0;\tau)-A_{\rm a}(a,0;\tau)\bigr).
\tag{24}
\]

## Integral cube difference

For $a=3,6$, cube momenta lie in $F^*-ah$. Write $\beta=\pi_F\lambda-av/9$, with $\lambda\in L$. Since $S\pi_F=S$ and $q_S(v)=0$,

\[
q_S(\beta)
=q_S(\lambda)-\frac a9B(\lambda,Sv)
\in\tfrac13R.
\tag{25}
\]

The anomaly vanishes because $S$ is supported on $V_1$. Its nonzero oscillator insertion has integer frequencies. If $\mathcal F_a(q)$ denotes the common uninserted oscillator character, including its ground power of $q$, the full cube insertion is

\[
A(a,0;\tau)=3\mathcal F_a(q)
\sum_{\beta\in F^*-ah}
\bigl(q_S(\beta)+\operatorname{Tr}S\,\mathcal L(q)\bigr)q^{Q(\beta)}.
\tag{26}
\]

The initial factor is the exact common defect $D_3=3$. The same formula holds for the companion.

The $\nu$-fixed momenta in this sum are exactly $\mathcal B-ah$, so their contributions to the two formulas cancel term by term by (19). Every other momentum orbit has length three: $\nu^3$ is the identity on $F_{\mathbb Q}$, and the shift is fixed. The three points in such an orbit have the same norm and the same $q_S$ value. Equation (25) therefore makes their weighted momentum sum integral over $R$. Their unweighted sum is also integral, and $\operatorname{Tr}S\,\mathcal L(q)$ has coefficients in $R$. Finally, the oscillator product $\mathcal F_a$ has integer coefficients in its common fractional $q$-grading. Consequently

\[
\frac{A(a,0;\tau)-A_{\rm a}(a,0;\tau)}3
\text{ has coefficients in }R.
\tag{27}
\]

This establishes the required integrality in (24), without claiming that either selected cube trace is individually integral.

## Transfer and review

The untwisted invariant insertion traces of both orbifolds belong to the integral closure $\mathcal O_R$ of $R$ in a common number field. This is the [stable integral-lattice argument](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice): the standard lift and the ninth-root shift phases preserve the finite-grade monomial lattice over $\mathcal O_R$, its invariant kernel is saturated, and $o(a_S)$ preserves it. No division by nine is used.

The primitive critical insertion traces agree. The selected cube differences belong to $R$ by (24)–(27). Thus the difference of the total critical insertion traces belongs to $\mathcal O_R$. The quadratic primary identity in the two actual orbifolds gives

\[
\frac{\operatorname{Tr}S}{24}
\left(\dim W_n-\dim(W_{\rm a})_n\right)
\in\mathcal O_R\cap\mathbb Q=R.
\tag{28}
\]

By (18), the companion term is already in $R$. Since $\operatorname{Tr}S$ is a unit, (28) implies $3\mid\dim W_n$. The [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) gives (1).

As a separate check when $b=0$, (6) makes the global pure ninth lattice $T$ even of rank six and determinant three. It is therefore $E_6$, by [Griess–Lam, Proposition B.5, printed page 691](https://archive.intlpress.com/site/pub/files/_fulltext/journals/pamq/2011/0007/0003/PAMQ-2011-0007-0003-a006.pdf#page=71). The transfer above does not require this global classification and applies unchanged when $b>0$.

The author, supervising literature agent, rank-120 reviewer, and root-comparison reviewer passed the complete saved note, including every displayed equation. Their reviews checked the distinguished subgroup and its exact orders, the regular determinant calculation and global Milgram sign, the residual dual equality without an assumed cyclotomic splitting, the full discriminant isometry and actual momentum equality, all four modular matrices, canonical primary and derivative restoration, and coefficientwise cube integrality. The primary modular sources, the optional rank-six classification, and the local and external citation targets were independently checked. Final review status: **PASS**. The note is frozen with the all-shift, all-$b\ge0$ endpoint scope in (1). No numerical certificate is needed for this algebraic proof.
