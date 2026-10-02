# Order-nine companion with odd cube fixed dimension

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note complements the [even cube companion](order-nine-even-cube-companion.md). It changes the moving root lattice so that an index-three extension removes a nonsquare cyclic order-nine discriminant factor. The resulting actual inner companion has the same fixed lattice, shift, and primitive inserted characters as the original action. No predecessor note is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine. Here $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Put $W=V_L^{\operatorname{orb}(g)}$, and write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s,
\qquad A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b.
\]

Let $D$ be the primitive twisted defect and $d_0$ the fixed Gram rank modulo three. Then

\[
\boxed{D=3,\quad d_0=2,\quad k:=t-b\equiv3\pmod6,
\quad s-b\ge1
\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{1}
\]

Every fixed rational shift allowed by actual order nine and type zero is included. Combining (1) with the even cube companion gives the parity-free sufficient condition

\[
\boxed{D=3,\quad d_0=2,\quad r>s,\quad s>b
\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{2}
\]

These two companion constructions leave the branch $k\equiv3\pmod6$, $s=b$ outside their scope. Other independently proved criteria can still apply to that branch.

## Required finite form

Put $R=\mathbb Z_{(3)}$ and $Q(x)=B(x,x)/2$. The [fixed-unit primitive sum](order-nine-primitive-sum.md#fixed-unit-part-at-defect-three) already treats $3h\in K^*$. Assume henceforth

\[
v=9h\in K,\qquad 3h\notin K^*.
\tag{3}
\]

The fixed arithmetic and normalized discriminant calculation of the even cube companion do not require $k$ to be even. They give

\[
a_1=r-2-b,\qquad k=t-b=r-s>0,\qquad
3r+4k+6b=24n,
\tag{4}
\]

and the [partial regular splitting](order-nine-even-cube-companion.md#partial-regular-splitting) gives $r,s,t\ge b$. In particular $3\mid k$.

For clarity, all finite quadratic forms use $q(x)=B(x,x)/2\bmod\mathbb Z$. The notation $\delta_j$ means the determinant square class of the normalized quadratic coefficients at the cyclic order-$j$ level, rather than that of a Gram matrix before division by two. Under (3), the fixed unit plane is hyperbolic. The [Milgram calculation](order-nine-even-cube-companion.md#discriminant-sign) gives

\[
\delta_3(-q_K)=(-1)^{k+1}=1,
\qquad \delta_9(-q_K)=(-1)^k=-1.
\tag{5}
\]

The second equality forces $b\ge1$, since an empty level has determinant sign one. Thus the construction below has at least two $A_8$ factors. This deduction uses the unresolved-shift assumption (3); the shifts excluded from (3) were already covered.

## Modified moving root lattice

Start with

\[
C_0=A_8^{b+1}\perp A_2^{s-b-1}\perp E_6^{k-1}.
\tag{6}
\]

All exponents are nonnegative, and $k-1\ge2$. Relative to the root lattice in the even cube companion, this replaces one $A_2\perp E_6$ by one $A_8$. Both choices have rank eight, determinant nine, and the same moving profile $\Phi_3\Phi_9$ when equipped with the actions below.

Use the Coxeter nine-cycle on every $A_8$, the order-three Coxeter element on every $A_2$, and the fixed-point-free order-nine Weyl element on every $E_6$. The last action and its actual root model are recorded in [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13), and described explicitly in [the first root companion](order-nine-root-companion.md#weyl-action). Their product $\mu$ has characteristic polynomial

\[
(\Phi_3\Phi_9)^{b+1}\Phi_3^{s-b-1}\Phi_9^{k-1}
=\Phi_3^s\Phi_9^t.
\tag{7}
\]

Every action is Weyl and is trivial on its root discriminant. The normalized discriminant generators of $A_8,A_2,E_6$ have quadratic values $4/9,1/3,-1/3$, respectively. Therefore the two levels of $q_{C_0}$ have data

\[
\begin{array}{c|cc}
&\text{order-three part}&\text{order-nine part}\\ \hline
q_{C_0}&(a_1,(-1)^{k-1})&(b+1,1)\\
-q_K&(a_1,1)&(b,-1).
\end{array}
\tag{8}
\]

Indeed the three-rank is $(s-b-1)+(k-1)=r-b-2=a_1$. The original determinant exceeds the desired moving determinant by a factor nine, so an index-three extension has the correct size.

## Nonsquare line reduction

In the first two order-nine factors, write

\[
D=\langle4/9\rangle\perp\langle4/9\rangle,
\qquad e=(1,1),\qquad f=(1,-1).
\]

The change-of-basis determinant is $-2$, a unit modulo nine. These two vectors are orthogonal, and

\[
q(e)=q(f)=8/9,\qquad B(e,f)=0.
\tag{9}
\]

Thus $D=\langle e\rangle\perp\langle f\rangle$ is the orthogonal sum of two nonsquare cyclic order-nine forms. Let

\[
H=\langle3e\rangle\subset A_{C_0}.
\tag{10}
\]

This is an isotropic line of order three, since $q(3e)=8\in\mathbb Z$. Inside $\langle e\rangle$, the perpendicular of $H$ is $H$ itself: $B(3e,ae)=16a/3$ is integral exactly when $3\mid a$. Therefore

\[
H^\perp/H\cong
\langle8/9\rangle\perp\langle4/9\rangle^{b-1}
\perp\langle1/3\rangle^{s-b-1}
\perp\langle-1/3\rangle^{k-1}.
\tag{11}
\]

The surviving nine-part has rank $b$ and nonsquare determinant; the three-part is unchanged, of rank $a_1$ and square determinant. These are exactly (5). The classification of finite quadratic forms at the two odd-primary Jordan levels, used in the even companion, supplies the desired isometry to $-q_K$.

Let

\[
C=\{x\in C_0^*:x\bmod C_0\in H\}.
\tag{12}
\]

This is an actual positive-definite even index-three extension of $C_0$, with $q_C\cong-q_K$. Choose an isometry to the opposite form

\[
\psi:(A_K,q_K)\longrightarrow(A_C,-q_C),
\qquad q_C(\psi x)=-q_K(x),
\]

and glue

\[
L_{\mathrm a}=\{(x,y)\in K^*\perp C^*:[y]=\psi([x])\}.
\tag{13}
\]

The maximal isotropic graph makes $L_{\mathrm a}$ positive definite, even, and unimodular. Its rank is $r+2s+6t=24n$, and its primitive fixed summand is exactly $K$.

The action $\mu$ is trivial on $A_{C_0}$, so it preserves (12) and is trivial on $A_C$. Consequently $\nu_{\mathrm a}=1_K\perp\mu$ extends to (13), with exact order nine, profile $(r,s,t)$, and fixed lattice $K$. Its primitive defect is

\[
D_{\mathrm a}=3^{(s+t-(r-2+b))/2}=3.
\tag{14}
\]

## Actual inner orbifold

Choose a standard lift and put

\[
g_{\mathrm a}=\widehat\nu_{\mathrm a}e^{2\pi i h_0},\qquad
W_{\mathrm a}=V_{L_{\mathrm a}}^{\operatorname{orb}(g_{\mathrm a})}.
\tag{15}
\]

Since $9h=v\in K$, odd-order lifting gives exact order nine. The fixed lattice, shift, oscillator profile, and defect coincide with those of $g$, so the primitive conformal spectrum has the same type zero. Every nonidentity power has positive oscillator minimum. Thus (15) is an actual canonical holomorphic orbifold.

The isometry $\nu_{\mathrm a}$ is a product of root reflections in $L_{\mathrm a}$, so its lift and fixed torus shift are inner. The [finite-order conjugacy theorem of Höhn–Möller, Proposition 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm12) and the [integral-current argument](order-nine-root-companion.md#inner-comparison) give

\[
24\mid\dim(W_{\mathrm a})_n.
\tag{16}
\]

This step applies the current criterion to the actual auxiliary inner orbifold; it does not infer divisibility backwards through an orbifold operation.

## Primitive comparison and cube endpoint

Use the rational fixed-space operator $S$ constructed in [the even companion's common insertion](order-nine-even-cube-companion.md#common-insertion-and-transfer). Its construction only uses (3), type zero, and the unimodular fixed plane. In particular

\[
S^*=S,\qquad q_S(v)=0,\qquad
\operatorname{Tr}S\equiv2\pmod{3R},\qquad
S(K^*\otimes R)\subset K\otimes R.
\tag{17}
\]

Extend it by zero on the moving space of either completion. It is integral in both, and its quadratic state is fixed by the respective isometry and torus shift. Because its moving insertion and anomaly vanish, the complete primitive inserted character depends only on $K,h,(r,s,t),D$ and this common fixed operator. These data agree exactly. Consequently the sum $P$ of the six selected primitive critical insertion traces is common to the two actual orbifolds; the canonical selected constituent is the full integer-weight part of each primitive twist, so no averaging denominator is introduced.

Untwisted invariant insertion traces are integral over $R$ by the stable integral-lattice argument. For a cube momentum $\beta=\pi_F\lambda-jv/9$, $j=3,6$, the same calculation gives

\[
q_S(\beta)=q_S(\lambda)-\frac j9B(\lambda,Sv)\in\tfrac13R.
\tag{18}
\]

All nonzero inserted oscillators have integer frequencies and the anomaly is zero. Here the finite cube fixed dimension is $k=t-b\ge3$. The [selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) gives the factor

\[
3^{\lceil k/2\rceil-1}\ge3
\tag{19}
\]

on every selected defect eigenspace at fixed momentum. Nonfixed momentum orbits retain the full defect, of dimension at least $3^{\lceil k/2\rceil}\ge9$. Thus (18) is cleared even at the endpoint $k=3$. Both selected cube insertion traces are integral over $R$ in the algebraic sense.

Let $\mathcal O_R$ be the integral closure of $R$ in a common field containing the finite sector eigenvalues and eigenvalues of $S$. Write $I,I_{\mathrm a}\in\mathcal O_R$ for the respective untwisted-plus-cube trace sums. The quadratic primary identity is

\[
\frac{\operatorname{Tr}S}{24}\dim W_n=I+P,
\qquad
\frac{\operatorname{Tr}S}{24}\dim(W_{\mathrm a})_n=I_{\mathrm a}+P.
\tag{20}
\]

Equation (16) makes the second left side an element of $R$. Therefore $P\in\mathcal O_R$, and the first left side is integral over $R$. It is rational, so it belongs to $R$. The unit trace in (17) yields $3\mid\dim W_n$, and the [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) proves (1). Equation (2) follows by combining the two parity cases.

## Scope and review

The new root lattice has one extra $A_8$, one fewer $A_2$, and one fewer $E_6$ than the even companion. Its nonsquare-line reduction changes the order-nine determinant sign while preserving the required final elementary divisors. It therefore lies outside the specific mixed-line obstruction for the earlier root lattice. The condition $s-b\ge1$ is used exactly to define the remaining $A_2$ exponent in (6); this construction supplies no conclusion for the odd branch $s=b$.

The supervising literature agent proposed the nonsquare-line replacement. The author, supervising literature agent, rank-120 reviewer with two focused readers, and root-comparison reviewer passed the complete saved note, including every displayed equation. Their reviews checked the conditional deduction $b\ge1$, both normalized finite-form signs, the exact perpendicular quotient, graph gluing and actual inner action, primitive insertion equality, the cube endpoint $k=3$, and the parity-free corollary. The primary root and inner-conjugacy inputs are those independently checked for the frozen predecessor notes. Final review status: **PASS**. The note is frozen with the stated $s>b$ scope. The proof is algebraic and requires no numerical certificate.
