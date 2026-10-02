# Order-nine defect-one companion with even cube fixed dimension

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note extends the [mixed elementary-discriminant theorem](order-nine-mixed-defect-one.md) to fixed discriminants with order-nine factors. A rational regular splitting removes the fixed order-nine block from the insertion, and one norm class of fixed rank-one operators supplies the remaining comparison data. No predecessor is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, with $\widehat\nu$ a standard lift and $\nu$ of exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,\qquad
A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b,
\qquad W=V_L^{\operatorname{orb}(g)}.
\]

Let $d_0$ be the rank modulo three of a Gram matrix of $K$, and let $D$ be the primitive twisted defect. Then

\[
\boxed{D=1,\quad d_0=0,\quad r>s,\quad6\mid k:=t-b
\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{1}
\]

The condition $r>s$ makes $k$ positive. The integer $b$ is unrestricted, and every fixed shift allowed by actual order nine and type zero is included. In particular, the result includes both $s>b$ and $s=b$. When $b=0$, the arithmetic below forces the required parity automatically, recovering the predecessor and the no-third-constituent case.

## Fixed arithmetic and rational decomposition

Put $R=\mathbb Z_{(3)}$, $Q(x)=B(x,x)/2$, and $v=9h\in K$. Since $d_0=0$,

\[
B(K,K)\subset3\mathbb Z,\qquad
a_1=r-b,\qquad\det K=3^{r+b}.
\]

The defect formula and rank identity give

\[
s+t=r+b,\qquad k=t-b=r-s>0,
\qquad 3r+4k+6b=24n.
\tag{2}
\]

Thus $3\mid k$ and $r+2b\equiv0\pmod4$. The hypothesis in (1) says exactly that $k$ is even, so $k\ge6$. Also $3h=v/3\in K^*$.

Rational Gram elimination over $R$ gives an orthogonal decomposition

\[
K_R=K^{(1)}\perp K^{(2)},\qquad
\operatorname{Gram}(K_R)=3C_1\perp9C_2,
\tag{3}
\]

where $C_1,C_2$ are invertible symmetric matrices over $R$ of ranks $m=r-b$ and $b$. In particular both summands, and their rational orthogonal projections, are defined over $\mathbb Q$. This uses ordinary elimination with unit pivots after division by the relevant power of three; no three-adic coordinate change is needed. Let $J_R$ denote $K^{(1)}$ with form $B_J=B/3$. It is a unimodular quadratic module over $R$; no global unimodular lattice with this form is asserted.

We next split a regular summand directly over $R$. Put $M=L\otimes R$, $\mathscr A=R[C_9]$, let $z$ act as $\nu$, and set $N=1+\nu+\cdots+\nu^8$. Primitivity and unimodularity imply

\[
NM=9K_R^*.
\tag{4}
\]

For a basis $k_1,\ldots,k_b$ of $K^{(2)}$, choose $x_i\in M$ with $Nx_i=k_i$. These preimages exist because $K^{(2)}\subset9K_R^*$. The matrix

\[
H_{ij}(z)=\sum_{\ell=0}^{8}B(x_i,\nu^\ell x_j)z^\ell
\]

has augmentation

\[
H_{ij}(1)=B(x_i,k_j)
=B(k_i,k_j)/9=(C_2)_{ij}.
\tag{5}
\]

The ring $\mathscr A$ is local: it is finite over the local ring $R$, and $\mathscr A/3\mathscr A=\mathbb F_3[z]/(z-1)^9$ is local. Its maximal ideal is $(3,z-1)$. Hence (5) makes $H$ invertible over $\mathscr A$.

Write $\overline z=z^{-1}$ and let $[1]$ extract the identity coefficient. The pullback of $B$ under

\[
\mathscr A^b\longrightarrow M,
\qquad (f_i)\longmapsto\sum_i f_i(\nu)x_i
\]

is the perfect $R$-pairing $[1](f^{\mathsf T}H\overline g)$. The map is therefore injective and its image $M_{\mathrm{reg}}$ is unimodular. It splits orthogonally. Its fixed lattice is the span of $Nx_i=k_i$, namely $K^{(2)}$. If $y\in K^{(1)}$, then

\[
B(y,\nu^\ell x_i)=B(y,k_i)/9=0,
\]

so the complement has fixed lattice $K^{(1)}$. We have proved the rational integral splitting

\[
M=M_{\mathrm{reg}}\perp M',\qquad
M_{\mathrm{reg}}\cong\mathscr A^b,
\qquad\chi_{\nu|M'}=\Phi_1^{r-b}\Phi_3^{s-b}\Phi_9^{t-b}.
\tag{6}
\]

In particular $r,s,t\ge b$. Put $s'=s-b$. Equations (2) and (6) give

\[
m=s'+k\ge6.
\tag{7}
\]

The notation $\mathscr A^b$ in (6) refers to the module structure; its invariant form need not be a sum of identical rank-nine forms. The construction is the [partial regular splitting](order-nine-even-cube-companion.md#partial-regular-splitting) with its rational coefficient ring made explicit.

## Compressed unit trace

Since $r>s$, the [fixed-part trace theorem](order-nine-fixed-trace.md#result) supplies a rational integral commuting self-adjoint operator $S_0$ on $M$ with $\operatorname{Tr}S_0\in R^\times$. Let $P$ be the orthogonal projection onto $M'$ in (6), and define

\[
S=PS_0P.
\tag{8}
\]

The projection is rational, integral over $R$, self-adjoint, and commuting. Thus $S$ has these properties too and vanishes on $M_{\mathrm{reg}}$.

Every $\mathscr A$-linear endomorphism of $\mathscr A^b$ has ordinary $R$-trace in $9R$: multiplication by $\sum_j c_jz^j$ on one regular factor has trace $9c_0$, and only diagonal matrix entries contribute to the total trace. The regular diagonal block of $S_0$ is such an endomorphism. Therefore

\[
\operatorname{Tr}S_0-\operatorname{Tr}S\in9R,
\qquad\operatorname{Tr}S\in R^\times.
\tag{9}
\]

On the fixed space, $S$ is a member $A$ of $\operatorname{SAEnd}_R(J_R)$ extended by zero on $K^{(2)}$. Here $\operatorname{SAEnd}$ denotes self-adjoint endomorphisms for $B_J$. Its absolute moving traces satisfy

\[
t_3(S)\in R,\qquad t_9(S)\in3R.
\tag{10}
\]

The second statement is the cyclotomic field-trace calculation used in the predecessor. If $s'=0$, the entire $\Phi_3$ constituent lies in $M_{\mathrm{reg}}$, so the compressed operator has $t_3(S)=0$. This restriction is why no extra third-root factor will be needed in that case.

## Discriminant sign

Use the convention $q(x)=B(x,x)/2\bmod\mathbb Z$. Let $\chi$ denote the quadratic character of $\mathbb F_3^\times$ and put $\varepsilon_i=\chi(\det C_i)$. Empty determinants are one. Since the determinant in (3) differs from $\det K=3^{r+b}$ by a square of an $R$-unit,

\[
\varepsilon_1\varepsilon_2=1.
\tag{11}
\]

For a cyclic finite form with quadratic value $a/3$, its normalized Gauss sum is $i\chi(a)$; for value $a/9$ it is one. These formulas and their normalization are derived in [the even companion's sign calculation](order-nine-even-cube-companion.md#discriminant-sign). The three-part of $q_K$ has coefficient matrix $\tfrac12C_1^{-1}$ and dimension $m=r-b$. Milgram's formula consequently gives

\[
e^{\pi i r/4}=(-i)^m\varepsilon_1,
\qquad
\varepsilon_1=(-1)^{(3r-2b)/4}=(-1)^k.
\tag{12}
\]

Indeed $(3r-2b)/4=6n-k-2b$ by (2). The primary convention and Milgram formula are in [Brandon Williams, *Computing modular forms for the Weil representation*, Proposition 4, printed page 6](https://math.berkeley.edu/~btw/thesis.pdf#page=15).

Negating the coefficient matrices replaces $1/2$ by $-1/2$, a square modulo three. Thus the determinant square classes of the normalized coefficients of $-q_K$ at the two Jordan levels are

\[
\delta_3(-q_K)=\varepsilon_1=(-1)^k,
\qquad
\delta_9(-q_K)=\varepsilon_2=(-1)^k.
\tag{13}
\]

Both are square under (1). If $b=0$, the empty nine-part already forces $k$ even in (13); hence the parity condition is automatic in that case.

## Actual root companion

The splitting bound $s\ge b$ makes the following root lattice well defined:

\[
C=A_8^b\perp A_2^{s'}\perp E_6^k.
\tag{14}
\]

Use the Coxeter nine-cycle on each $A_8$, the order-three Coxeter element on each $A_2$, and the fixed-point-free order-nine Weyl isometry $\alpha$ on each $E_6$. The latter is the diagonal-glue action from [Griess–Lam, Corollary 4.7 and the proof of Theorem 4.8](https://arxiv.org/pdf/1101.2188#page=13), recalled in [the elementary companion](order-nine-defect-one-companion.md#actual-root-companion). Their product $\mu$ is Weyl, acts trivially on the discriminant, and has profile $\Phi_3^s\Phi_9^t$.

The discriminant values of the three root types are $4/9$, $1/3$, and $-1/3$. Hence $q_C$ has three-part dimension $s'+k=m$ and determinant sign $(-1)^k=1$, and nine-part dimension $b$ and determinant sign one. These agree with (13). The classification by dimension and determinant square class at each odd-primary Jordan level gives

\[
\gamma:(A_K,q_K)\longrightarrow(A_C,-q_C).
\tag{15}
\]

For each such isometry, its graph defines

\[
L_\gamma=
\{(x,y)\in K^*\perp C^*:[y]=\gamma([x])\},
\qquad \nu_\gamma=1_K\perp\mu.
\tag{16}
\]

This is an actual positive-definite even unimodular lattice of rank $24n$. The action extends to it, has exact order nine and profile $(r,s,t)$, and has fixed lattice exactly $K$ and primitive defect one. Take the original shift $h$ and set $g_\gamma=\widehat\nu_\gamma e^{2\pi i h_0}$. Since $9h\in K$, this has order nine. Its primitive spectrum agrees with that of $g$, since $K,h,(r,s,t),D$ agree, so it has type zero. Every nonidentity twisted sector has positive oscillator minimum.

The root action and the torus shift are inner. The [finite-order inner theorem](lattice-order-four.md#pure-inner-automorphism-of-any-finite-order), using [Höhn–Möller, Proposition 2.12](https://arxiv.org/html/2010.00849v3#S2.Thmthm12), therefore gives

\[
24\mid\dim(W_\gamma)_n,
\qquad W_\gamma=V_{L_\gamma}^{\operatorname{orb}(g_\gamma)}.
\tag{17}
\]

The chosen decomposition (3) induces a fixed orthogonal decomposition of $A_K$ into the two Jordan levels. We may choose (15) separately on these levels, matching the nine-part to the $A_8$ discriminants. On the three-part, a prescribed isometry of a nonsingular line extends whenever its norm agrees: the complementary dimensions and determinant signs then agree. This will provide the required operators.

## One norm class span

We use the following linear-algebra fact. If $J_R$ is any unimodular symmetric module over $R$ of rank $m\ge4$, then the rational orthogonal projectors

\[
P_u(x)=\frac{B_J(x,u)}{B_J(u,u)}u,
\qquad u\in J_R,\qquad Q_J(u):=B_J(u,u)/2\equiv1\pmod3,
\tag{18}
\]

span $\operatorname{SAEnd}_R(J_R)$ over $R$.

To prove this, reduce modulo three and diagonalize $q=\sum_i a_ix_i^2$, with $a_i\in\{1,-1\}$. It suffices to prove that the rank-one tensors on the shell $q=1$ span the symmetric tensors. A linear functional annihilating those tensors corresponds to a quadratic form $Q_0$ vanishing on that shell.

Fix $i\ne j$. There are at least two coordinates outside this pair. The subset sums of any two signs in $\{1,-1\}$ give all of $\mathbb F_3$, whether the signs agree or differ. Thus there is a shell vector with $x_i=x_j=1$. Independently reversing those two signs preserves the shell. The alternating sum of the four values of $Q_0$ isolates four times its $x_ix_j$ coefficient, which must vanish. Hence $Q_0=\sum_i b_ix_i^2$.

If $a_i=a_j$, choose an outside support of norm $1-a_i$. Comparing that support with $i$ added or $j$ added gives $b_i=b_j$. If $a_i=-a_j$, choose an outside support of norm one. Comparing it with the support having both $i,j$ added gives $b_i=-b_j$. The same two-coordinate subset-sum observation supplies each outside support. Therefore $b_i/a_i$ is constant, so $Q_0=\lambda q$. Its vanishing on $q=1$ gives $\lambda=0$. This proves the spanning assertion over $\mathbb F_3$.

The unimodular form identifies self-adjoint endomorphisms with symmetric tensors. Normalizing each rank-one tensor by its nonzero squared norm does not change the spanning result. Select $m(m+1)/2$ independent reduced projectors and lift their vectors to $J_R$. Each lift still has unit norm and defines (18). In any $R$-basis of the self-adjoint endomorphism module, their coordinate matrix has unit determinant modulo three and hence unit determinant in $R$. These lifted projectors form an exact $R$-basis. This proves the claim without an approximation argument. The same reasoning also shows that either nonzero norm class is represented when $m\ge4$.

## Companion insertion span

Extend every operator on $J_R$ by zero on $K^{(2)}$. For each projector (18), choose (15) to match its reduced line with the discriminant of one $E_6$ factor in $-q_C$. That line has norm $1/3$, as required. The fixed operator $P_u$, together with the identity on this $E_6$ factor and zero on all other moving factors, induces matching projections on the graph discriminants. It is therefore integral on $L_\gamma\otimes R$, self-adjoint, and commuting. Its triple of fixed restriction and absolute moving traces is

\[
(P_u,0,6).
\tag{19}
\]

The companion may depend on $u$, but its full fixed lattice and shift do not. The span lemma and $\operatorname{Tr}P_u=1$ show that these realized triples generate

\[
(A,0,6\operatorname{Tr}A)
\quad\text{for every }A\in\operatorname{SAEnd}_R(J_R).
\tag{20}
\]

On one $E_6$ factor, the moving-only operator

\[
U=(2-\alpha-\alpha^{-1})/4
\tag{21}
\]

is integral on every graph lattice over $R$ and has triple $(0,0,3)$. Indeed $(1-\alpha)E_6^*=E_6$, so $U=(1-\alpha)(1-\alpha^{-1})/4$ maps $E_6^*\otimes R$ into $E_6\otimes R$ and acts as zero on the discriminant. Self-adjointness and the trace three are immediate; this is the [moving correction](order-nine-mixed-defect-one.md#independent-moving-trace) of the predecessor. Equations (20)–(21) generate every triple $(A,0,c)$ with $c\in3R$.

If $s'>0$, choose a unit vector $w$ with $Q_J(w)\equiv-1\pmod3$ and match its line to one $A_2$ discriminant. The same graph argument realizes $(P_w,2,0)$. Equation (20) applied to the same fixed operator $P_w$ gives $(P_w,0,6)$ in the span. Their difference is $(0,2,-6)$, and

\[
(0,1,0)=\tfrac12(0,2,-6)+(0,0,3).
\tag{22}
\]

Thus the realized companion triples span

\[
\mathcal T'=
\begin{cases}
\operatorname{SAEnd}_R(J_R)\oplus R\oplus3R,&s'>0,\\
\operatorname{SAEnd}_R(J_R)\oplus\{0\}\oplus3R,&s'=0.
\end{cases}
\tag{23}
\]

By (8)–(10), the original compressed insertion belongs to this module in both cases.

## Critical trace transfer

Since $3h\in K^*$, all six primitive momentum cosets agree up to sign. The [universal primitive functional](order-nine-mixed-defect-one.md#universal-primitive-functional) of the predecessor consequently applies unchanged: the sum of the six ordinary inserted characters depends only on the fixed restriction $A$, extended by zero on $K^{(2)}$, and the absolute traces $t_3,t_9$. It is the common $R$-linear series

\[
\begin{aligned}
\mathcal P(A,t_3,t_9)
=q^{\rho_{\mathrm{osc}}-n}\mathcal F\Bigl\{
6\Theta_A+\Theta\bigl[\,
&t_3/3+7t_9/27+6\operatorname{Tr}(A)\mathcal L(q)\\
&+t_3\bigl(\mathcal L(q^{1/3})-3\mathcal L(q)\bigr)\\
&+(t_9/9)\bigl(\mathcal L(q^{1/9})-3\mathcal L(q^{1/3})\bigr)
\,\bigr]\Bigr\}.
\end{aligned}
\tag{24}
\]

Here $\Theta$ is the theta series of $K^*-h$, $\Theta_A$ is weighted by $B(\beta,A\beta)/2$, $\mathcal F$ is the common uninserted oscillator product, and $\mathcal L(y)=\sum_{d\ge1}\sigma_1(d)y^d$. All data except the displayed triple are fixed across every companion and the original lattice. Individual primitive inserted characters need not agree.

Its critical coefficient $P(A,t_3,t_9)=\operatorname{CT}\mathcal P(A,t_3,t_9)$ is exactly the sum of the six canonically selected primitive critical traces, since for primitive type-zero twists selection is the full integer-weight subspace. There is no averaging denominator.

For every realized companion operator, (17) makes its total critical insertion trace integral over $R$ by the quadratic primary identity. Its untwisted invariant trace is integral in an algebraic extension of $R$ by the stable integral-lattice argument. Both selected cube traces are integral there as well. Specifically, $d_0=0$ gives $q_S(v)\in3R$, and the constituent trace bound gives $t_9(S)\in3R$. The cube momentum, oscillator, and anomaly energies therefore have denominator at most three, exactly as in [the predecessor's cube calculation](order-nine-mixed-defect-one.md#integral-companion-value). Here the finite cube fixed dimension is $k=t-b\ge6$, so every selected fixed-momentum defect multiplicity is divisible by $3^{\lceil k/2\rceil-1}\ge9$, and nonfixed momentum orbits retain the full defect, at least $3^{\lceil k/2\rceil}\ge27$. These factors clear the denominators.

Subtracting the untwisted and cube contributions from the total trace proves that $P$ is integral over $R$ on every realized companion triple. Formula (24) makes it rational, so its value belongs to $R$. By (23) and linearity,

\[
P(\mathcal T')\subset R.
\tag{25}
\]

This assertion concerns only the critical coefficient. No integrality of every coefficient of (24) is used or claimed.

Apply (25) to the original compressed insertion (8). Its untwisted and cube traces are integral by the same arguments. Thus the quadratic primary identity yields

\[
\frac{\operatorname{Tr}S}{24}\dim W_n
=\operatorname{Tr}_{W_n}o(a_S)\in R.
\tag{26}
\]

As above, the algebraic integrality descends to $R$ because the left side is rational. Its trace is a unit by (9), so $3\mid\dim W_n$. Combining this with the [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) proves (1).

## Scope and review

The theorem permits arbitrary order-nine factors in the fixed discriminant, and it includes the boundary $s=b$ by compressing away the regular summand before matching insertion data. It applies to every actual allowed fixed shift and does not require the original automorphism to be inner. When $k$ is odd, (13) requires a nonsquare nine-part whereas (14) has a square one. The displayed companion construction therefore does not prove that residual case. No conclusion about its impossibility or divisibility failure is drawn.

The author, supervising literature agent, shifted-quadratic author, independent local and primitive-insertion reviewers, and research lead passed the complete saved note and its dependencies, including every displayed equation. A further focused reader independently checked the splitting, signs, span, and transfer. The reviews verified the rational regular projection, trace loss in $9R$, both finite-form signs, the exact one-norm-class basis, graph operators, the $s=b$ restriction, and the critical-coefficient transfer. Review clarified that the moving correction is integral over $R$; no formula or scope change was required. The primary Milgram normalization was reopened. Final review status: **PASS**. The note is frozen with the stated even-$k$ defect-one scope. The proof is algebraic and requires no numerical certificate.
