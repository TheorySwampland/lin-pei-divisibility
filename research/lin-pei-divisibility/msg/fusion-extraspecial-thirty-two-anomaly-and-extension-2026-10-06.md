# Thirty-two-dimensional Pauli anomaly and extension

Let $n$ be positive and even. For the specified real Pauli representation $R=(\mathbb R^2)^{\otimes5}$ repeated $k=3n/2$ times, the canonical positive-parity Spin lift has zero full quotient anomaly. Among all $1024$ Spin-character choices, it is the unique anomaly-free one. Every coherent anomaly-trivialization class then gives an actual strongly rational holomorphic magnetic extension of central charge $24n$.

Every such extension has current algebra $\mathfrak{so}(k)$ at normalized level $32$, except that $n=2$ gives $A_1$ at level $64$. The affine-level criterion covers the full Lin–Pei divisor exactly when $4\mid n$. This note proves the actual action, anomaly, extension, coherent centralizer normalization, and low-weight statement requested in [the bounded task](root-extraspecial-thirty-two-next-2026-10-06.md), under the full [entry](../ENTRY.md). It does not undertake a String, sigma, framing, or character calculation.

## Actual group and ordered lift

Order the tensor basis $e_a$, $a\in\mathbb F_2^5$, lexicographically. Thus $a_1$ is the most significant bit. Put

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\operatorname{diag}(1,-1),\qquad
M(x,z)=\prod_{i=1}^5X_i^{x_i}Z_i^{z_i}.
\tag{1}
\]

The tensor Pauli matrices are distinct even up to sign. Their signed set is the extraspecial group $G=2_+^{1+10}$ of order $2048$, with center and derived subgroup $\langle t\rangle$, where $t=-I_{32}$. On its quotient,

\[
A=G/\langle t\rangle=C_2^{10},\qquad
q(x,z)=\sum_{i=1}^5x_i z_i,\qquad
B((x,z),(x',z'))=x\cdot z'+z\cdot x'.
\tag{2}
\]

The form $B$ is nondegenerate, and $M(v)^2=(-1)^{q(v)}I$. Every nonzero label has trace zero, since one of its tensor factors is traceless. Each generator has sixteen negative eigenvalues, hence determinant one.

Use the negative Clifford convention $e_a^2=-1$. The specified generator lifts are the following ordered negative-space volumes:

\[
\widehat Z_i=\prod_{a_i=0}e_{a+\varepsilon_i},\qquad
\widehat X_i=\prod_{a_i=0}\frac{e_a-e_{a+\varepsilon_i}}{\sqrt2}.
\tag{3}
\]

Both products use the increasing order of the labels $a$ with $a_i=0$. Their squares are $(-1)^{16\cdot17/2}=1$. For generators in distinct tensor positions, the common negative eigenspace has dimension eight. The Spin commutator of their volume lifts is therefore $(-1)^8=1$.

For a fixed position, grouping its sixteen pairs contributes the even permutation sign $(-1)^{\binom{16}{2}}=1$, giving

\[
\widehat X_i\widehat Z_i
=\prod_{a_i=0}\frac{1+e_a e_{a+\varepsilon_i}}{\sqrt2}.
\tag{4}
\]

The paired order of the real basis has respectively $120,56,24,8,0$ inversions for $i=1,\ldots,5$. All are even. Thus (4) is the positive sixteen-plane quarter-rotation lift in an oriented chart, and its square is $+\omega_{32}$. Since both generators square to one, their commutator is also $+\omega_{32}$. These are all the extraspecial relations, so (3) defines a genuine homomorphism $s_R:G\to\operatorname{Spin}(32)$ with $s_R(t)=\omega_{32}$.

Embed $k=3n/2$ consecutive copies and multiply their even Clifford lifts. Distinct block factors commute, and their ordered positive volumes multiply to the positive total volume. Consequently

\[
s_0:G\longrightarrow\operatorname{Spin}(48n),\qquad
s_0(t)=\omega_{48n}
\tag{5}
\]

is an actual lift for every allowed $n$, including $n\equiv2\pmod4$ when $k$ is odd. This construction does not pair the real blocks into a complex multiplicity space.

All lifts over the fixed oriented representation are

\[
s_\ell(g)=(-1)^{\ell(\bar g)}s_0(g),\qquad
\ell\in A^*\cong C_2^{10}.
\tag{6}
\]

They all preserve (5), because every character kills the commutator $t$. Twisting the total lift directly gives every one of these $1024$ choices, regardless of the parity of the block count.

## Actual sign of every anisotropic word

For $z\ne0$, let $S_z=\{a:a\cdot z=1\}$ with its increasing order and put $D_z=e_{S_z}$, the corresponding degree-sixteen Clifford blade; set $D_0=1$. Every ordered affine hyperplane has an order-preserving affine parametrization by four free binary coordinates: solve for its least significant supported coordinate. Every affine permutation of those sixteen points is even. Indeed a nonzero translation has eight transpositions, and a linear transvection has four; these generate the affine group.

It follows that the permutation $P_T:e_a\mapsto e_{Ta}$, for $T\in GL(5,2)$, transports $D_z$ to $D_{T^{-T}z}$ without a sign. This ambient permutation is also even, since a generating transvection has eight transpositions on the thirty-two points. Thus its Clifford action is conjugation by an actual Spin lift.

Ordered Clifford multiplication obeys

\[
e_Ie_J=(-1)^{\#\{(a,b)\in I\times J:a>b\}+|I\cap J|}
e_{I\mathbin\triangle J}.
\tag{7}
\]

For the coordinate hyperplanes in the order least-significant then next-least-significant, the inversion count is $120$ and their intersection has size eight, so their product is the positive blade of the symmetric difference. Covariance under $GL(5,2)$ reduces every pair of distinct nonzero labels to this case. Equal labels use $D_z^2=(-1)^{136}=1$. Hence

\[
D_zD_{z'}=D_{z+z'}.
\tag{8}
\]

Let $H$ be the normalized Walsh matrix $H_{ab}=2^{-5/2}(-1)^{a\cdot b}$. It is orthogonal with determinant one. On the negative eigenspace of $Z_i$, it sends the ordered diagonal basis to the ordered $X_i$ basis in (3) through the normalized four-variable Walsh matrix, whose determinant is positive. Thus $H$ conjugates the specified Spin generators exactly, without a scalar correction.

Put $C_x=HD_xH^{-1}$, where the notation denotes Clifford conjugation. Then the actual canonical word is $s_R(M(x,z))=C_xD_z$. The identity $P_TH=HP_{T^{-T}}$ gives

\[
P_T(C_xD_z)P_T^{-1}=C_{Tx}D_{T^{-T}z}.
\tag{9}
\]

If $x\cdot z=1$, take a basis consisting of $x$ and a basis of $\ker z$. The resulting change of basis sends $(x,z)$ to a matching coordinate pair. Equation (9) conjugates the full Spin word to the positive quarter word (4), not merely its orthogonal image. Therefore all $496$ anisotropic labels have the positive canonical quarter branch.

An independent exact integer check confirms this conclusion. With $W_{ab}=(-1)^{a\cdot b}$, the scalar coefficient is

\[
\operatorname{Scal}(C_xD_z)
=2^{-40}\det W[S_z,S_x]=2^{-8}=\frac1{256}
\quad(x\cdot z=1).
\tag{10}
\]

The coefficient formula uses the exterior minor and $D_z^2=1$. Fraction-free determinant elimination gave $+2^{32}$ for every one of the $496$ displayed sixteen-by-sixteen minors, and zero for all $465$ remaining pairs with $x,z\ne0$ and $x\cdot z=0$. The same independently written calculation checked all $31$ positive diagonal word signs and all $1024$ products (8). Thus the rank-thirty-two conclusion has both a direct analytic proof and a complete finite check; it is not extrapolated from a smaller representation.

The separately developed [complete Clifford constituent](clifford-extraspecial-thirty-two-spin-current-gate-2026-10-06.md) and its [saved integer checker](clifford-extraspecial-thirty-two-spin-check-2026-10-06.py) have been read in full and independently agree. That source names tensor positions in reverse significance. This is a linear permutation of $\mathbb F_2^5$, so the ambient and hyperplane orientation arguments above identify its specified lifts exactly with (3), after relabeling.

## Actual quotient and twisted minimum

Set $N=24n$ and

\[
L=D_N^+=D_N\cup(s+D_N),\qquad s=\tfrac12(1^N),\qquad V=V_L.
\tag{11}
\]

Positive volume acts trivially on this positive GSO VOA. The scalar Spin element $-1$ is the quantum involution $\tau$, acting as $+1$ on $V_{D_N}$ and $-1$ on $V_{s+D_N}$. It equals $\exp(2\pi i e_1(0))$. The Spin action has exact kernel $\{1,\omega_{48n}\}$: its adjoint current action forces a kernel element into the Spin center, where only these two elements act trivially on the positive spinor summand.

Thus (5) gives an actual faithful $A$ action, and (6) changes its automorphism at $v$ by $\tau^{\ell(v)}$. All these quotient actions remain faithful, since each nonzero Pauli label is nonscalar and acts nontrivially on currents.

Repeat the oriented quarter chart proved in (9) on each real block. For $q(v)=1$, its actual inner parameter is

\[
c+\ell(v)e_1,\qquad c=\tfrac14(1^N).
\tag{12}
\]

There is no extra sign from repetition. For $q(v)=0$, $v\ne0$, the real negative eigenspace on $kR$ has dimension $24n$, so its two possible Spin signs have charts

\[
b+\eta e_1,\qquad b=(0^{12n},(1/2)^{12n}),\qquad \eta\in\{0,1\}.
\tag{13}
\]

Both signs will be treated. Their precise assignment to a singular word does not affect its minimum. All these quotient actions are involutions, since twice the displayed parameter belongs to $L$.

Li's construction realizes their actual twisted modules on momenta $L+u$, with energy $\|p\|^2/2+N_{\mathrm{osc}}$ and $N_{\mathrm{osc}}\ge0$ integral; see [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5). The positive-shift convention is the inverse twist, equal to the original involution here. For $D_\eta=\{m\in\mathbb Z^N:\sum m_i\equiv\eta\pmod2\}$,

\[
L+c+\eta e_1=(c+D_\eta)\cup(-c+D_\eta).
\tag{14}
\]

At even parity the minimum squared norm is $N/16$. Odd parity requires, and permits, one coordinate change from $1/4$ to $-3/4$, or its negative, costing exactly $1/2$. In (13), every momentum has $12n$ half-integral coordinates, giving squared norm at least $3n$. That bound is attained with the integral coordinates zero and all half-coordinates $\pm1/2$; one sign reversal repairs either old-label parity without a norm cost. Consequently every actual choice has

\[
\rho_\ell(v)=
\begin{cases}
(3n+\ell(v))/4,&q(v)=1,\\
3n/2,&q(v)=0,\ v\ne0.
\end{cases}
\tag{15}
\]

The Gauss sum $\sum_{x,z}(-1)^{x\cdot z}=32$ gives $496$ anisotropic and $527$ nonzero singular labels. The cyclic type is $4\rho\bmod2$, by [van Ekeren–Möller–Scheithauer, Section 5](https://arxiv.org/html/1507.08142#S5). Since $n$ is even, the exact restriction function is

\[
T_\ell(v)=\ell(v)q(v),\qquad T_\ell(0)=0.
\tag{16}
\]

These are restrictions of the actual full anomaly: the solvable fixed-point theorem makes $V^{A,\ell}$ strongly rational, and [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) identifies its actual twisted-module category as $\operatorname{Vec}_A^{\omega_\ell}$. Restricting the grading restricts the associator. No conclusion about a String class is used.

## Complete detector and all Spin choices

For $X_r=(BC_2)^r$, split integral Künneth shows that positive-degree homology is elementary two-torsion. In degree three its rank satisfies $d_{r+1}=d_r+1+r+\binom r2$, with $d_1=1$, so $d_r=r+\binom r2+\binom r3$. Integral universal coefficients, whose Hom term vanishes because $H_4(X_r,\mathbb Z)$ is finite, give

\[
H^4(BA,\mathbb Z)\cong(C_2)^{10+45+120}=(C_2)^{175}.
\tag{17}
\]

The [independent rank-ten review](walsh-review-extraspecial-thirty-two-detector-2026-10-06.md#integral-detector) supplies the full Künneth and Bockstein argument with primary references and an exact rank check. For degree-one binary coordinates $y_i$ and the integral Bockstein $\beta$, consider

\[
\beta(y_i)^2,\qquad \beta(y_i)\beta(y_j)\ (i<j),\qquad
\beta(y_i y_j y_l)\ (i<j<l).
\tag{18}
\]

On the line through $v$, their coefficients are respectively $v_i$, $v_iv_j$, and $v_iv_jv_l$. The cubic assertion follows from naturality and the nonzero class $\beta(t^3)\in H^4(BC_2,\mathbb Z)$. Values on vectors of weights one, two, and three successively isolate all $175$ coefficients. Thus (18) is a basis and restriction to all $1023$ nonzero lines is injective, including type III. The $175$ lines of weight at most three already suffice.

Write $\ell=\sum_{i=1}^5(a_i x_i+b_i z_i)$ and $U_i=\beta(x_i)$, $V_i=\beta(z_i)$. Expanding (16) by binary idempotence gives the full integral anomaly

\[
\boxed{
[\omega_\ell]=\sum_i(a_i+b_i)U_iV_i
+\sum_{i\ne j}\left[
a_i\beta(x_i x_j z_j)+b_i\beta(z_i x_j z_j)
\right].}
\tag{19}
\]

Every displayed cubic monomial has a unique complete hyperbolic pair $\{x_j,z_j\}$. Choosing $j\ne i$ therefore isolates each $a_i$ and $b_i$ without cancellation. Zero cubic part forces $\ell=0$, and then the entire class is zero. Hence

\[
\boxed{[\omega_\ell]=0\quad\Longleftrightarrow\quad\ell=0
\qquad(n>0\text{ even}).}
\tag{20}
\]

All $1024$ choices have distinct full anomaly classes, and every noncanonical choice has a nonzero type-III component.

## Actual extension and centralizer normalization

Use the canonical action and put $U=V^A$. The seed is a positive-definite even unimodular lattice VOA. Since $A$ is finite solvable, [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) gives strong rationality and self-contragredience of $U$; its CFT grading and vacuum line are inherited.

Choose a coherent trivialization of (20). Gannon–Riesen's theorem and its restriction formula identify $\operatorname{Mod}U$ with $\mathcal Z(\operatorname{Vec}_A)$. Its simple objects are the invertible modules $M_{(v,\chi)}$, for $v\in A$ and $\chi\in\widehat A$, each occurring once in the restriction of the actual unique $v$-twisted module $M_v$. Positivity is verified for all $1024^2=1048576$ simples:

| Sector | Number | Minimum bound |
| --- | ---: | ---: |
| Vacuum | $1$ | $0$ |
| Other electric summand | $1023$ | $1$ |
| Anisotropic flux | $496\cdot1024=507904$ | $3n/4\ge3/2$ |
| Nonzero singular flux | $527\cdot1024=539648$ | $3n/2\ge3$ |

The electric bound follows because the summands exclude the seed's unique vacuum; the other bounds are inherited from (15). These counts exhaust every simple module before any extension is invoked.

By the positivity-dependent self-braiding computation in [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4), the double's self-braiding $\chi(v)$ is the actual conformal twist. Thus

\[
e^{2\pi i\rho(M_{(v,\chi)})}=\chi(v).
\tag{21}
\]

The coherent trivialization gives actual centralizer intertwiners $\phi_v(h)$ on the actual $M_v$, forming a genuine linear representation of $A$ and implementing $g_h$ on vertex operators. Explicitly, in the standard convention $\omega=\delta\mu$, the primary actual-category multiplier is

\[
\theta_v(h,j)=\frac{\omega(v,h,j)\omega(h,j,v)}{\omega(h,v,j)}
=\delta r_v(h,j),\qquad
r_v(h)=\frac{\mu(h,v)}{\mu(v,h)}.
\tag{22}
\]

The first equality is Gannon–Riesen's equation (3.1); the second follows by substitution. Rescaling its actual projective operators by $r_v(h)^{-1}$ makes their multiplication genuine and preserves their covariance. In these coherent coordinates, $\phi_v(h)$ acts on $M_{(v,\chi)}$ by $\chi(h)$. Every simple $U$-module has weights in one coset of $\mathbb Z$, so (21) proves on the whole actual twisted module

\[
\phi_v(v)=e^{2\pi iL_0}=e^{2\pi i(L_0-n)}.
\tag{23}
\]

Here $c/24=n$ is integral. Its eigenvalues are signs, so inversion gives the same self-insertion. This establishes coherent actual normalization; numerical ground-character parameters $\lambda_v$ on other insertions remain undetermined.

The magnetic subgroup $H_0=\{(v,1):v\in A\}$ has order $1024$, has trivial conformal twist by (21), and equals its orthogonal complement for the double's character pairing. Theorem 4.2 of the same van Ekeren–Möller–Scheithauer source gives an actual strongly rational holomorphic VOA

\[
W_0\big|_U=\bigoplus_{v\in A}M_{(v,1)},\qquad c(W_0)=24n,
\tag{24}
\]

extending the vertex operation and conformal vector of $U$.

## Every coherent choice

Modulo gauge, coherent trivializations form a torsor for

\[
H^2(A,U(1))\cong\operatorname{Hom}(\Lambda^2A,U(1))
\cong(C_2)^{45}.
\tag{25}
\]

For a normalized two-cocycle $b$, its commutator $\gamma_b(v,h)=b(v,h)/b(h,v)$ is an alternating bicharacter with values $\pm1$. Conversely, triangular cocycles $b(v,h)=(-1)^{\sum_{i<j}c_{ij}v_i h_j}$ realize every alternating binary form. Symmetric cocycles split because $U(1)$ is divisible, proving (25). Complex coefficients add no classes: their positive-real factor has vanishing positive-degree finite-group cohomology by logarithm and averaging.

Replacing $\mu$ by $\mu b$ in (22) changes the actual operator to $\gamma_b(v,h)\phi_v(h)$. Since $\gamma_b(v,v)=1$, every coherent choice preserves (23). Its magnetic subgroup in the original coordinates is

\[
H_b=\{(v,\gamma_b(v,-)):v\in A\}.
\tag{26}
\]

This graph has order $1024$ and trivial twist. Its mutual pairing is $\gamma_b(v,h)\gamma_b(h,v)=1$; nondegeneracy and $|H_b|^2=1048576$ imply $H_b^\perp=H_b$. The same positive extension theorem therefore gives an actual strongly rational holomorphic $W_b$ for every one of the $2^{45}$ coherent classes. This counts coherent choices, not distinct VOA isomorphism types, and asserts no equality of their characters.

## Exact current and low weight

The spinor summand of the seed begins at weight $N/8=3n>1$, so $V_1=\mathfrak{so}(48n)$ at level one. Commutation with the five diagonal Pauli generators forces an endomorphism of $R$ to be diagonal in its thirty-two joint eigenspaces; commutation with all translations forces every diagonal entry to agree. Thus $\operatorname{End}_G(R)=\mathbb R I$, and the same statement holds after complexification. On $R\otimes\mathbb R^k$, the fixed skew-adjoint algebra is $I_{32}\otimes\mathfrak{so}(k)$. The central parity is trivial on currents, giving exactly $U_1=\mathfrak{so}(k)$.

For $k\ge6$, the normalized long-root-length-two form is $\tfrac12\operatorname{Tr}_k$. Its restriction from the ambient level-one form is multiplied by $32$. At $k=3$, the vector representation is the adjoint representation of $A_1$, whose basic form is instead $\tfrac14\operatorname{Tr}_3$, so its level is $64$.

Every magnetic graph (26) meets the electric subgroup only at the vacuum. Its remaining summands have lowest weight at least $3n/4\ge3/2$, and contribute no currents. The extension preserves the current products. Therefore every coherent choice has

\[
(W_b)_1=U_1=\begin{cases}
A_{1,64},&n=2,\\
D_{3n/4,32},&4\mid n,\\
B_{(3n-2)/4,32},&n\equiv2\pmod4,\ n\ge6,
\end{cases}
\qquad
\dim(W_b)_1=\frac{k(k-1)}2.
\tag{27}
\]

For even $n\ge4$, every nonidentity selected summand instead starts at weight at least three. Hence, with the inherited products,

\[
(W_b)_2=U_2\qquad(n\ge4\text{ even}).
\tag{28}
\]

At $n=2$ the bound $3/2$ permits weight-two contributions and proves no such equality. No framing conclusion is drawn here.

## Intrinsic divisor and boundary

The established [affine-level criterion](../work/voa-route.md#affine-level-criterion), verified in [the trace review](../work/trace-review.md), gives $24\mid K\dim(W_b)_n$ for the normalized current level $K$. Both $K=32$ and $K=64$ have gcd eight with $24$, so the actual extensions satisfy

\[
3\mid d_n,\qquad d_n=\dim(W_b)_n.
\tag{29}
\]

The required divisor is

\[
D(n)=\frac{24}{\gcd(24,2n)}=\frac{12}{\gcd(12,n)}.
\tag{30}
\]

For the allowed even parameters, $D(n)$ divides three exactly when $4\mid n$. On the branch $n\equiv2\pmod4$, the current criterion leaves the required factor two unproved. The first case is $n=2$: its current algebra is $A_{1,64}$ of dimension three, whereas the coefficient $d_2=\dim(W_b)_2$ requires divisibility by six. This is an uncovered criterion, not a counterexample.

The construction and every anomaly coefficient above concern the actual specified rank-thirty-two action. The operator (23) is a coherent actual self-insertion, while numerical ground phases and other trace values have not been assigned. The exact String class, sigma comparison, framing question, and character arithmetic remain outside this bounded proof.

## Independent review

The entire saved proof and all thirty numbered displays have passed three complete reviews without correction: the [independent detector and physical review](walsh-review-extraspecial-thirty-two-detector-2026-10-06.md#whole-file-independent-review), the [Clifford physical review](clifford-extraspecial-thirty-two-physical-review-2026-10-06.md), and the [supervising whole-file review](fusion-review-extraspecial-thirty-two-physical-whole-2026-10-06.md). Each includes the actual dimension-thirty-two signs, complete anomaly, every extension hypothesis, coherent centralizer normalization, exceptional $A_{1,64}$ current, and stated boundary. All three saved reviews have been read in full and pass.

The detector reviewer also independently checked the actual Walsh minors with rational Gaussian elimination, all blade products, both shifted-lattice cosets and quantum signs by direct parity minimization, and the complete rank-$175$ restriction matrix. The separately linked integer checker was read and executed successfully. These finite checks support the analytic proofs above; no additional assumption on an uncomputed ground character is used.
