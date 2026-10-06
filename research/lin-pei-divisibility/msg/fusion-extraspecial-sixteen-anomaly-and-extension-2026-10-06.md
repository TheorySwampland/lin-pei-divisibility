# Sixteen-dimensional Pauli anomaly and extension

For the actual representation $3nR_{16}$ and its specified positive-parity Spin lift, the full quotient anomaly vanishes exactly when $n$ is even and the Spin character is zero. For every such $n$, every coherent anomaly-trivialization class gives an actual strongly rational holomorphic magnetic extension of central charge $24n$. Its weight-one algebra is $D_{3n/2}$ at level $16$. The intrinsic affine-level criterion proves the full Lin–Pei divisor from this factor exactly when $4\mid n$; the first surviving parameter not covered by that criterion is $n=2$.

This is the authorized bounded anomaly and physical-extension gate under the full [entry](../ENTRY.md). The actual odd-parameter Spin sign is checked before computing the anomaly. No String obstruction or sigma comparison is inferred. The weight-two equality established below is an input to the separate framing investigation, not a claim about an Ising-vector classification.

## Actual action and canonical choice

Let $R=(\mathbb R^2)^{\otimes4}$, with its ordered tensor basis $e_a$, $a\in\mathbb F_2^4$ in lexicographic order. Put

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\operatorname{diag}(1,-1),\qquad
M(x,z)=\prod_{i=1}^4X_i^{x_i}Z_i^{z_i}.
\tag{1}
\]

The $256$ matrices $M(x,z)$ are pairwise distinct even up to sign; adjoining their negatives gives $G=2_+^{1+8}$ of order $512$. Its central element is $t=-I_{16}$, and

\[
A=G/\langle t\rangle=C_2^8,\qquad
q(x,z)=\sum_{i=1}^4x_i z_i,\qquad
M(v)^2=(-1)^{q(v)}I.
\tag{2}
\]

The commutator form is $B((x,z),(x',z'))=x\cdot z'+z\cdot x'$, which is nondegenerate. Thus $\langle t\rangle$ is also the derived subgroup. Each generator has eight negative eigenvalues and determinant one. Every nonidentity label $v$ has $\operatorname{tr}M(v)=0$, since a nontrivial tensor factor is traceless.

Use the negative Clifford convention $e_a^2=-1$. The canonical lift of each generator is

\[
\widehat X_i=\prod_{a_i=0}\frac{e_a-e_{a+\varepsilon_i}}{\sqrt2},\qquad
\widehat Z_i=\prod_{a_i=0}e_{a+\varepsilon_i},
\tag{3}
\]

with both products in lexicographic order. The [actual Spin and parity gate](modular-extraspecial-sixteen-spin-parity-gate-2026-10-06.md) proves all relations: the squares are one, distinct-factor lifts commute, and each same-factor commutator equals positive volume $\omega_{16}$. The latter sign comes from an orientation-preserving change of basis; the relevant block-permutation inversion counts are $0,16,24,28$.

The ordered direct product of these even Clifford lifts on $3n$ consecutive copies is an actual homomorphism

\[
\widehat\rho_n:G\longrightarrow\operatorname{Spin}(48n),\qquad
\widehat\rho_n(t)=\omega_{48n}.
\tag{4}
\]

This holds for every positive $n$, including odd $n$; no complex pairing of the real copies is presumed. All other lifts over the same oriented representation are $\widehat\rho_{n,\ell}(g)=(-1)^{\ell(\bar g)}\widehat\rho_n(g)$, with $\ell\in A^*$, giving precisely $256$ choices. Every choice preserves (4).

Set

\[
N=24n,\qquad L=D_N^+=D_N\cup(s+D_N),\qquad
s=\tfrac12(1^N),\qquad V=V_L.
\tag{5}
\]

Positive volume acts trivially on this positive GSO lattice VOA. The scalar Spin element $-1$ acts as the quantum involution

\[
\tau|_{V_{D_N}}=1,\qquad
\tau|_{V_{s+D_N}}=-1,\qquad
\tau=\exp(2\pi i e_1(0)).
\tag{6}
\]

The Spin action has kernel exactly $\{1,\omega_{48n}\}$: the adjoint current action restricts a kernel element to the Spin center, where $1,\omega_{48n}$ act trivially on the spinor summand and $-1,-\omega_{48n}$ act by minus one. Therefore (4) induces an actual faithful $A$ action on $V$. At a label $v$, changing the lift by $\ell$ multiplies its automorphism by $\tau^{\ell(v)}$. Faithfulness remains true for every choice, since a nonzero $v$ has a nonscalar orthogonal image and hence acts nontrivially on the adjoint current space.

## Actual quarter sign for every parameter

The sign in this subsection is a rank-sixteen calculation. It is needed because eigenvalues alone cannot identify the action on the spinor extension.

For a nonzero binary word $z$, write $S_z=\{a:a\cdot z=1\}$ in increasing lexicographic order, and let $e_{S_z}$ denote its ordered Clifford blade. Define the integral Walsh matrix

\[
W_{ab}=(-1)^{a\cdot b},\qquad H=\tfrac14W.
\tag{7}
\]

The orthogonal matrix $H=H_2^{\otimes4}$ has determinant one and conjugates $Z_i$ to $X_i$. Its action on the ordered negative eigenspace of $Z_i$ has determinant $+1$ relative to the ordered vectors in (3): the induced remaining factor is $H_2^{\otimes3}$, whose determinant is $(-1)^{12}=1$. Hence Clifford conjugation sends $\widehat Z_i$ to exactly $\widehat X_i$, without a central sign.

Let $c(z)$ be defined by

\[
\prod_i\widehat Z_i^{z_i}=c(z)e_{S_z}.
\tag{8}
\]

It is computable solely from ordered blade multiplication. If $A,B$ are increasing index sets, then

\[
e_Ae_B=(-1)^{\#\{(a,b)\in A\times B:a>b\}+|A\cap B|}
e_{A\mathbin\triangle B}.
\tag{9}
\]

For $q(x,z)=1$, the scalar part of the canonical word $\widehat M(x,z)=\prod_i\widehat X_i^{x_i}\prod_i\widehat Z_i^{z_i}$ is therefore

\[
\operatorname{Scal}(\widehat M(x,z))
=\frac{c(x)c(z)}{4^8}\det W[S_z,S_x].
\tag{10}
\]

Both blades have degree eight, and $e_{S_z}^2=(-1)^{36}=1$, accounting for the absence of a further sign. The determinant is the coefficient of $e_{S_z}$ in the exterior product of the indicated eight columns of $H$.

An independent exact integer computation with (9) and fraction-free determinant elimination gives

\[
c(z)=1\quad(z\ne0),\qquad
\det W[S_z,S_x]=4096\quad(x\cdot z=1).
\tag{11}
\]

The second check covers all $120$ ordered pairs satisfying the displayed condition, with no omitted representative or numerical approximation. For reproducibility, fraction-free elimination updates an entry by $(a_{ij}p-a_{ik}a_{kj})/d$, where $p$ is the current pivot and $d$ the previous pivot, initially one; row swaps retain their determinant sign. All divisions were exact. Equations (8)–(11), together with the lexicographic indexing, specify the finite computation completely. The independent [saved exact checker](clifford-extraspecial-sixteen-spin-check-2026-10-06.py) reproduces the same signs and minors, and additionally verifies all $105$ zero minors with nonzero $x,z$ and $x\cdot z=0$.

There is also a non-enumerative proof in the separately read [Clifford constituent](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md#positive-hyperplane-orientation). Each ordered affine hyperplane has an order-preserving affine parametrization by its three free binary coordinates. Every affine permutation of those eight points is even: translations have four transpositions, and linear transvections have two. Thus linear changes on $\mathbb F_2^4$ transport the positive blades without a sign. Reducing a pair of distinct nonzero labels to two coordinate labels proves $D_zD_{z'}=D_{z+z'}$, where $D_z=e_{S_z}$. Walsh conjugation gives $C_x=HD_xH^{-1}$ and exact covariance $C_xD_z\mapsto C_{Ax}D_{A^{-T}z}$. Every $x\cdot z=1$ pair is sent to $(e_1,e_1)$, so its full Spin word is conjugate to the positive eight-plane word $\widehat X_1\widehat Z_1$. The two constituents' reversed tensor-coordinate naming is an even permutation on sixteen points and an even affine permutation on each eight-point hyperplane, so it preserves their specified lifts. This argument proves the quarter-sign conclusion independently of the finite checks.

Consequently every canonical anisotropic word has scalar part $+1/16$. An orthogonal complex structure on sixteen real dimensions has two Spin lifts, and its principal quarter-rotation lift has scalar part $(\cos(\pi/4))^8=1/16$. Thus the canonical word is this positive branch for every one of the $120$ labels.

Its square is $\omega_{16}$ by (2)–(4). In an oriented orthogonal diagonalization, the product of its eight quarter-rotation signs is therefore positive. An even number of negative signs can be reversed by an $SO(16)$ change of basis. Hence this is an actual Spin conjugacy to the all-positive quarter chart. Repeating the block $3n$ times preserves that conclusion without a scalar correction: each block conjugacy is oriented, and the ordered product of the canonical lifts has the positive scalar branch in all $24n$ planes.

It follows that the actual anisotropic quotient automorphism for lift $\ell$ has the inner chart

\[
c+\ell(v)e_1,\qquad c=\tfrac14(1^N).
\tag{12}
\]

Here $2c=s\in L$, so the quotient action is an involution. This establishes the canonical odd-$n$ sign directly.

For a nonzero singular label, $M(v)$ is an involution with eight negative and eight positive real eigenvalues. On $3nR$ there are $24n$ negative real eigenvalues. Its two possible Spin images have inner charts

\[
b+\eta e_1,\qquad b=(0^{12n},(1/2)^{12n}),\qquad \eta\in\{0,1\}.
\tag{13}
\]

An oriented diagonalization exists, and the two Spin signs exhaust the two charts. The exact assignment of the canonical singular word to $\eta$ is immaterial to the next calculation, which treats both values. There is no such omission for the anisotropic word, whose sign affects its type and was fixed in (12).

## Twisted minimum and cyclic type

Li's construction gives the actual inner-twisted lattice module with momentum set $L+u$ and energy $\tfrac12\|p\|^2+N_{\mathrm{osc}}$, $N_{\mathrm{osc}}\ge0$ integral; see [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5). The positive-shift convention describes the inverse twist, which is the same action here because $2u\in L$.

Write $D_\eta=\{m\in\mathbb Z^N:\sum_i m_i\equiv\eta\pmod2\}$. Since $N$ is even,

\[
L+c+\eta e_1=(c+D_\eta)\cup(-c+D_\eta).
\tag{14}
\]

For $\eta=0$, zero displacement attains squared norm $N/16$. For $\eta=1$, at least one displacement is odd; its cheapest choice changes $1/4$ to $-3/4$, or $-1/4$ to $3/4$, increasing squared norm by exactly $1/2$. One such coordinate attains the odd-parity constraint. Thus the actual minimum in (12) is $(3n+\ell(v))/4$.

In either half of (13), precisely $12n$ physical coordinates are half-integral and the others are integral. Their squared norm is at least $3n$. Set the integral coordinates to zero and the half-integral coordinates to $\pm1/2$. Either old-label parity is achieved by reversing one half-coordinate sign without changing that norm. This proves the same minimum $3n/2$ for both values of $\eta$, including every character modification of a singular word. Altogether,

\[
\rho_\ell(v)=
\begin{cases}
(3n+\ell(v))/4,&q(v)=1,\\
3n/2,&q(v)=0,\ v\ne0.
\end{cases}
\tag{15}
\]

The character sum $\sum_{x,z}(-1)^{x\cdot z}=16$ gives $120$ anisotropic and $135$ nonzero singular labels. The cyclic type of an involution is $4\rho\bmod2$, by [van Ekeren–Möller–Scheithauer, Section 5](https://arxiv.org/html/1507.08142#S5). Hence its exact type function, with value zero at the identity, is

\[
T_\ell(v)=(\bar n+\ell(v))q(v),\qquad \bar n=n\bmod2.
\tag{16}
\]

These are restrictions of the actual full anomaly. Indeed the solvable fixed-point theorem makes $U_\ell=V^{A,\ell}$ strongly rational, and [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) identifies its actual twisted category with $\operatorname{Vec}_A^{\omega_\ell}$. Restricting that category to a cyclic grading restricts its associator. Nothing in this inference uses inflation to $G$.

## Full anomaly and every Spin choice

The [independent rank-eight detector](walsh-review-extraspecial-sixteen-detector-2026-10-06.md#integral-detector) proves

\[
H^4(BA,\mathbb Z)\cong(C_2)^{8+28+56}=(C_2)^{92}.
\tag{17}
\]

Briefly, split integral Künneth makes positive homology elementary two-torsion and gives $\dim H_3(BC_2^r)=r+\binom r2+\binom r3$; universal coefficients give (17). For degree-one binary coordinate classes $y_i$ and integral Bockstein $\beta$, a basis is

\[
\beta(y_i)^2,\qquad \beta(y_i)\beta(y_j)\ (i<j),\qquad
\beta(y_i y_j y_k)\ (i<j<k).
\tag{18}
\]

On the line through $v$, these restrict with respective coefficients $v_i,v_iv_j,v_iv_jv_k$. In particular, the cubic Bockstein restricts to $v_iv_jv_k\beta(t^3)$, which is nonzero when all three coordinates are one. Evaluating on vectors of weights one, two, and three successively isolates every coefficient. Thus all $255$ cyclic restrictions detect the full class, including type III; the $92$ lines of weight at most three suffice.

Write

\[
\ell=\sum_{i=1}^4(a_i x_i+b_i z_i),\qquad
U_i=\beta(x_i),\quad V_i=\beta(z_i).
\]

Reducing the product in (16) using binary idempotence gives the exact class

\[
\boxed{
[\omega_\ell]=
\sum_i(\bar n+a_i+b_i)U_iV_i
+\sum_{i\ne j}\left[
a_i\beta(x_i x_j z_j)+b_i\beta(z_i x_j z_j)
\right].}
\tag{19}
\]

Each cubic monomial has a unique complete hyperbolic pair $\{x_j,z_j\}$, so its coefficient cannot cancel against another displayed term. For any $i$, choosing $j\ne i$ shows that zero cubic part forces $a_i=b_i=0$. Then (19) reduces to $\bar n\sum_iU_iV_i$, which is zero exactly when $n$ is even. Therefore

\[
\boxed{[\omega_\ell]=0\quad\Longleftrightarrow\quad n\text{ even and }\ell=0.}
\tag{20}
\]

All $256$ choices give distinct classes at a fixed parity of $n$, and every noncanonical choice has a nonzero type-III part. In particular, odd parameters admit no anomaly-free lift even though all of their actual Spin lifts exist and have positive parity.

## Actual magnetic extension

From now on, let $n\ge2$ be even and choose the canonical action. Put $U=V^A$. The seed lattice VOA is simple, regular, self-contragredient and of CFT type. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5), applied to the finite solvable group $A$, proves that $U$ is strongly rational; its weight-zero space is its inherited vacuum line.

Choose one coherent trivialization of (20). Gannon–Riesen's theorem and its restriction formula identify $\operatorname{Mod}U$ with $\mathcal Z(\operatorname{Vec}_A)$, whose $256^2=65536$ simple objects are invertible and labeled by

\[
M_{(v,\chi)},\qquad v\in A,\quad \chi\in\widehat A.
\tag{21}
\]

Each occurs once in the restriction of the actual unique $v$-twisted module $M_v$. Positivity holds for every nonvacuum simple: the $255$ nontrivial electric summands lie in $V$ and exclude its vacuum, so have minimum at least one; the $120\cdot256$ anisotropic summands have minimum at least $3n/4\ge3/2$; and the $135\cdot256$ nonzero singular summands have minimum at least $3n/2\ge3$. These counts, together with the vacuum, exhaust all $65536$ objects.

By [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4), positivity identifies the simple-current self-braiding with its conformal twist. In the displayed double, it is $\chi(v)$. Thus the actual grading quadratic form is determined by

\[
e^{2\pi i\rho(M_{(v,\chi)})}=\chi(v).
\tag{22}
\]

The same coherent trivialization chooses actual centralizer intertwiners $\phi_v(h)$ on the actual twisted module $M_v$, for $h\in A$. They form a genuine linear representation, implement the actual automorphism $g_h$ through $\phi_v(h)Y_{M_v}(a,z)\phi_v(h)^{-1}=Y_{M_v}(g_h a,z)$, and act by $\chi(h)$ on each summand $M_{(v,\chi)}$ of (21). These are the equivariant structures in the actual twisted-module category and its fixed-point restriction; the zero-associator trivialization makes their projective factors trivial. Each simple $U$-module has a fixed conformal-weight class modulo $\mathbb Z$, so (22) proves, on the whole actual $M_v$,

\[
\phi_v(v)=e^{2\pi iL_0}=e^{2\pi i(L_0-n)}.
\]

Here $c/24=n\in\mathbb Z$; the inverse convention also gives the same self-insertion because $v$ has order two. This is an existence and normalization statement for coherent intertwiners. It does not assign numerical characters to ground spaces: any ground-character parameter $\lambda_v$ in a subsequent calculation must still be determined from the actual action.

The magnetic subgroup $H_0=\{(v,1):v\in A\}$ is isotropic, has order $256$, and equals its orthogonal complement. Theorem 4.2 of the same primary source therefore gives an actual strongly rational holomorphic VOA

\[
W_0\big|_U=\bigoplus_{v\in A}M_{(v,1)},\qquad c(W_0)=24n.
\tag{23}
\]

The vertex operation extends that of $U$, with the same conformal vector.

Relative to the selected trivialization, all other coherent choices modulo gauge form a torsor for

\[
H^2(A,U(1))\cong\operatorname{Hom}(\Lambda^2A,U(1))
\cong(C_2)^{28}.
\tag{24}
\]

For a two-cocycle $b$, write $\gamma_b(v,w)=b(v,w)/b(w,v)$. It is an alternating bicharacter with values $\pm1$. Conversely, every alternating binary form is represented by $b(v,w)=(-1)^{\sum_{i<j}c_{ij}v_iw_j}$; a symmetric cocycle splits because $U(1)$ is divisible. This proves (24). Complex-valued trivializations give the same classification, because logarithms identify the positive-real factor with an additive real module, whose positive-degree finite-group cohomology vanishes by averaging.

Changing the coherent trivialization by $b$ multiplies the actual centralizer operator $\phi_v(h)$ by $\gamma_b(v,h)$. The inverse ratio convention agrees here because its values are $\pm1$. Since $\gamma_b(v,v)=1$, the physical self-insertion just established is preserved for every choice in (24).

The corresponding magnetic subgroup in the fixed coordinates (21) is

\[
H_b=\{(v,\gamma_b(v,-)):v\in A\}.
\tag{25}
\]

It is a subgroup, has $256$ elements, and has trivial twist because $\gamma_b(v,v)=1$. Its monodromy is also trivial, since $\gamma_b(v,w)\gamma_b(w,v)=1$. Nondegeneracy of the double and $|H_b|^2=65536$ give $H_b^\perp=H_b$. The same extension theorem supplies a strongly rational holomorphic $W_b$ for every one of the $2^{28}$ classes. These are coherent-trivialization classes; no count of nonisomorphic VOAs or equality of their full characters is asserted.

## Exact current and low weight

The spinor summand of $V$ starts at weight $N/8=3n>1$, so

\[
V_1=\mathfrak{so}(48n)
\]

at normalized level one. The real commutant of the Pauli action on $R$ is exactly $\mathbb R I_{16}$. Indeed, commuting with every $Z_i$ forces a matrix to be diagonal in the joint tensor basis, and commuting with every $X_i$ makes all diagonal entries equal. The same argument over $\mathbb C$ gives the complex commutant.

On $R\otimes\mathbb R^{3n}$, the full matrix commutant is consequently $I_{16}\otimes\operatorname{End}(\mathbb R^{3n})$, and its skew-adjoint part is $I_{16}\otimes\mathfrak{so}(3n)$. The central element $t$ acts trivially on currents, so $G$-invariants and $A$-invariants coincide. Therefore

\[
U_1=\mathfrak{so}(3n).
\tag{26}
\]

For even $n\ge2$, this is $D_{3n/2}$, including $D_3=A_3$ at $n=2$. In these ranks the basic invariant form with long roots of squared length two is $\tfrac12\operatorname{Tr}_{\mathrm{vec}}$. Restriction along $X\mapsto I_{16}\otimes X$ multiplies that form by exactly $16$. Hence its normalized affine level in $U$ is $16$.

Every graph in (25) meets the electric subgroup at the vacuum alone. Each other graph summand is contained in a nonidentity twisted module whose minimum is at least $3n/4\ge3/2$. It contributes no weight-one vector. The conformal extension preserves the current OPE, so for every coherent choice,

\[
\boxed{(W_b)_1=U_1=D_{3n/2}\text{ at level }16,\qquad
\dim(W_b)_1=\frac{3n(3n-1)}2.}
\tag{27}
\]

For even $n\ge4$, the same lower bound is at least three. Therefore no nonidentity graph summand contributes at weight two either, giving the exact equality, with inherited products,

\[
\boxed{(W_b)_2=U_2\qquad(n\ge4\text{ even}).}
\tag{28}
\]

At $n=2$, the anisotropic minimum is $3/2$, so the present bound does not establish (28) and supplies no framing conclusion. Any use of (28) to exclude Ising vectors requires a separate argument about $U_2$ and its products.

## Intrinsic divisor coverage

The proven [affine-level criterion](../work/voa-route.md#affine-level-criterion), independently checked in [the trace review](../work/trace-review.md), says that a normalized simple factor at level $k$ in a strongly rational holomorphic VOA of central charge $24n$ gives $24\mid k\dim W_n$. Applied to the actual extension (27), this yields

\[
3\mid d_n,\qquad d_n=\dim(W_b)_n,
\tag{29}
\]

since $\gcd(24,16)=8$. The target divisor is

\[
D(n)=\frac{24}{\gcd(24,2n)}=\frac{12}{\gcd(12,n)}.
\tag{30}
\]

The implication $3\mid d_n\Rightarrow D(n)\mid d_n$ holds exactly when $4\mid n$: it is equivalent to $8\mid2n$. Among the even parameters that pass (20), the branch $n\equiv2\pmod4$ still requires a factor two from another argument. Its first parameter is $n=2$, where $(W_b)_1=A_{3,16}$ has dimension $15$, while the target is $6$ and this level supplies only $3$.

For completeness, the current commutant for odd $n\ge3$ is $B_{(3n-1)/2}$ at level $16$, but those parameters fail the full anomaly gate and no magnetic extension is constructed here. At $n=1$, $\mathfrak{so}(3)=A_1$ has normalized form $\tfrac14\operatorname{Tr}_3$, so the same vector embedding would give level $32$, not $16$; its gcd with $24$ remains eight. This low-rank distinction does not affect the actual even-parameter extension family or its first uncovered parameter.

## Verification boundary

The full rank-eight detector and arithmetic screen have been read independently and pass. The actual phase computation above independently verifies all $120$ anisotropic words, with exact Clifford signs and integer determinants. Every cyclic minimum was then computed on the actual shifted lattice, rather than inferred from an orthogonal eigenvalue list. The extension argument verifies all $65536$ simple-module sectors before applying the positive simple-current theorem.

The exact integral String obstruction, any spectral section comparison, and the separate framing obstruction remain outside this constituent. In particular, the existence of the bosonic extension does not certify a String trivialization, and the current criterion's uncovered branch is not a counterexample to the Lin–Pei statement.

## Independent review

The complete current source, all thirty numbered displays, its actual Spin support, and the added actual-centralizer normalization have passed independent review. The [detector review's whole-file verdict](walsh-review-extraspecial-sixteen-detector-2026-10-06.md#whole-file-constituent-review) independently checks the complete proof and every extension hypothesis; its [centralizer supplement](walsh-review-extraspecial-sixteen-detector-2026-10-06.md#actual-centralizer-bridge) gives the explicit cochain rescaling that linearizes the actual intertwiners and derives their discrete-torsion change. The separate [Clifford physical review](clifford-extraspecial-sixteen-physical-review-2026-10-06.md) also reads the whole final source and passes every section, including the centralizer addition. Both saved reviews have been read in full and pass. The missing addition sign in the first draft of (19) was restored before these final verdicts; no mathematical correction remains.
