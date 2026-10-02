# Order-nine defect-one neighbor

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note treats nontrivial fixed shifts in the odd cube-dimension defect-one branch. An actual equivariant three-neighbor has primitive defect three. Its three distinct shifted momentum cosets partition the original coset, so the factor three in its defect disappears in the sum over six primitive sectors. An integral common insertion is constructed from a local orthogonal decomposition. No predecessor is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, with $\widehat\nu$ a standard lift and $\nu$ of exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b,
\qquad W=V_L^{\operatorname{orb}(g)}.
\]

Let $D$ be the primitive twisted defect and $d_0$ the rank modulo three of a Gram matrix of $K$. Suppose

\[
D=1,\qquad d_0=0,\qquad r>s,\qquad
k:=t-b\equiv3\pmod6,\qquad h\notin K^*.
\tag{1}
\]

Then

\[
\boxed{\frac{24}{\gcd(24,2n)}\mid\dim W_n.}
\tag{2}
\]

The proof gives the stronger conclusion $24\mid\dim W_n$ whenever $3\nmid n$. When $3\mid n$, the Lin–Pei divisor divides four and the established factor eight already suffices. One exceptional local module pattern below is handled only in this latter way; a divisor 24 is not claimed uniformly in that pattern.

## Fixed reduction and shift

Put $R=\mathbb Z_{(3)}$, $Q(x)=B(x,x)/2$, and $v=9h\in K$. The [fixed arithmetic and rational regular splitting](order-nine-even-defect-one.md#fixed-arithmetic-and-rational-decomposition) apply before the parity assumption is used. They give

\[
k=r-s>0,\qquad s\ge b,\qquad
K_R=K^{(1)}\perp K^{(2)},\qquad
\operatorname{Gram}(K_R)=3C_1\perp9C_2,
\tag{3}
\]

where $C_1,C_2$ are unimodular over $R$, of ranks $m=r-b$ and $b$. There is a rational integral orthogonal splitting

\[
L_R=M_{\mathrm{reg}}\perp M',\qquad
M_{\mathrm{reg}}\cong R[C_9]^b,
\qquad (M')^\nu=K^{(1)},
\tag{4}
\]

and $M'$ has profile $(m,s',k)$, where $s'=s-b$ and $m=s'+k$.

Let $\chi$ be the quadratic character of $\mathbb F_3^\times$. The [normalized sign calculation](order-nine-even-defect-one.md#discriminant-sign) gives

\[
\chi(\det C_1)=\chi(\det C_2)=(-1)^k=-1.
\tag{5}
\]

The [global Eisenstein determinant theorem](order-nine-eisenstein-determinant.md#structural-result) rules out $s=b$ under (5). Hence $s'>0$ and $m\ge4$.

Write $v=v_1+v_2$ according to (3), and put $J_R=(K^{(1)},B/3)$. The shift condition has the exact equivalent forms

\[
h\notin K^*
\quad\Longleftrightarrow\quad
v_1\notin3K^{(1)}
\quad\Longleftrightarrow\quad
\eta:=[3h]\notin3A_K.
\tag{6}
\]

Indeed $(K^{(1)})^*=K^{(1)}/3$ and $(K^{(2)})^*=K^{(2)}/9$ over $R$. Thus $h=v/9$ belongs to the fixed dual precisely when $v_1$ is divisible by three. There are no denominators at other primes, so this local condition is global. Also $3h\in K^*$ and $9h\in K$, making $\eta$ an element of $A_K[3]$. Its three-level component is $v_1/3$, while its nine-level component is in $3A_K$.

We seek an isotropic order-three line $H$ in the three-level discriminant $J_R/3J_R$ with

\[
B(3h,H)\ne0\quad\text{in }\mathbb Q/\mathbb Z,
\tag{7}
\]

and a unit-trace self-adjoint integral commuting operator that preserves $H$. Condition (7) means exactly that the nonzero reduced vector $\overline v_1$ pairs nontrivially with that isotropic line for $B_J$.

## Local module classification

Complete (4) at three and write $M'_3=M'\otimes_R\mathbb Z_3$, $\mathscr A=\mathbb Z_3[C_9]$. Let $K'_3=(M'_3)^\nu=K^{(1)}\otimes_R\mathbb Z_3$, and let $C'_3$ be its orthogonal coinvariant lattice. Its dual is the moving projection of $M'_3$.

The action is trivial on the coinvariant discriminant, so $(1-\nu)(C'_3)^*\subset C'_3$. Its index is the square of the primitive defect. Removing the regular summand preserves that defect: both its moving determinant and its fixed determinant contribute $3^{2b}$. Thus the index is one, and

\[
(1-\nu)M'_3=(1-\nu)(C'_3)^*=C'_3.
\tag{8}
\]

The last lattice is saturated. Consequently the coinvariants $M'_3/(1-\nu)M'_3$ are torsion-free of rank $m$.

Use the complete thirteen-type list of indecomposable $\mathbb Z_3[C_9]$ lattices in [the fixed-part trace theorem](order-nine-fixed-trace.md#indecomposable-input), whose primary sources are Grime and Elder. Each indecomposable summand also has torsion-free coinvariants. All fixed-free types are therefore excluded. Every rank-nine type with fixed rank one has one generator modulo $(3,z-1)$; Nakayama makes it cyclic over $\mathscr A$. The resulting surjection $\mathscr A\to M_i$ is an isomorphism because both have rank nine over $\mathbb Z_3$. Thus every such rank-nine summand must be the regular module itself.

The only remaining module types in the list are the trivial module $\mathbb Z_3$, the inflated regular module $A_3=\mathbb Z_3[C_3]$, the rank-seven extension $N_7=E(\mathbb Z_3)$, the rank-ten extension $D_{10}=E(\mathbb Z_3\oplus A_3)$, and $\mathscr A$. The norm map $N=1+\nu+\cdots+\nu^8$ on $M'_3$ has image

\[
NM'_3=9(K'_3)^*=3K'_3,
\tag{9}
\]

since the fixed Gram matrix is three times a unit matrix. On a trivial module its image is nine times the fixed lattice, and on a regular module it is the full fixed lattice. Either possibility contradicts (9) componentwise in a module direct sum. Therefore

\[
M'_3\cong A_3^a\oplus N_7^p\oplus D_{10}^q
\quad\text{as }\mathscr A\text{-modules},
\tag{10}
\]

with profiles

\[
A_3:(1,1,0),\qquad N_7:(1,0,1),\qquad
D_{10}:(2,1,1).
\tag{11}
\]

Thus $s'=a+q$, $k=p+q$, and $m=a+p+2q$. The next section treats the invariant form; (10) alone does not assert orthogonality.

## Reference pairing

The module $A_3$ has the symmetric perfect pairing that makes its three cyclic basis vectors orthonormal. Its fixed line has norm three.

For $N_7$, use the cyclic model

\[
N_7=\mathbb Z_3[z]/((z-1)\Phi_9(z))
\]

with basis $1,z,\ldots,z^6$. It is the unique nonsplit rank-seven type in the cited list. In this basis let $G_7$ have diagonal entries one, entries immediately above and below the diagonal one, and all other entries zero. The relation

\[
z^7=z^6-z^4+z^3-z+1
\]

shows directly that multiplication by $z$ preserves $G_7$. The determinant recurrence for this tridiagonal matrix gives $\det G_7=1$. Its fixed vector $1+z^3+z^6$ has norm three. These are local reference pairings; no positive-definite global rank-seven unimodular lattice is asserted.

For $D_{10}$ use the presentation

\[
D_{10}=(\mathscr A\oplus\mathbb Z_3\oplus A_3)
\big/A_3(\Phi_9,1,z-1).
\tag{12}
\]

Let $e_i=z^i$ in the first factor, let $f$ generate the middle factor, and let $g_0,g_1,g_2$ be the cyclic basis of the last. Eliminating $e_0,e_1,e_2$ gives the basis

\[
(e_3,e_4,e_5,e_6,e_7,e_8,f,g_0,g_1,g_2).
\]

The action sends $e_3\mapsto e_4\mapsto\cdots\mapsto e_8$, then

\[
e_8\longmapsto-e_3-e_6-f+g_0-g_1;
\qquad f\longmapsto f,
\qquad g_0\longmapsto g_1\longmapsto g_2\longmapsto g_0.
\]

A perfect invariant alternating matrix in this basis is

\[
J_{10}=\begin{pmatrix}
0&0&0&0&1&-1&0&0&0&-1\\
0&0&0&0&0&1&0&-1&0&0\\
0&0&0&0&0&0&0&0&-1&0\\
0&0&0&0&0&0&0&0&0&-1\\
-1&0&0&0&0&0&0&-1&0&0\\
1&-1&0&0&0&0&0&0&-1&0\\
0&0&0&0&0&0&0&1&1&1\\
0&1&0&0&1&0&-1&0&1&-1\\
0&0&1&0&0&1&-1&-1&0&1\\
1&0&0&1&0&0&-1&1&-1&0
\end{pmatrix}.
\tag{13}
\]

Direct multiplication gives $\nu^{\mathsf T}J_{10}\nu=J_{10}$, $J_{10}^{\mathsf T}=-J_{10}$, and $\det J_{10}=1$. The fixed basis $f,g_0+g_1+g_2$ has matrix $3J_2$, where

\[
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{14}
\]

The displayed matrices and actions give an exact, directly checkable reference for both types of pairing.

## Orthogonal decomposition

Let $E=\operatorname{End}_{\mathscr A}(M'_3)$. It is a finite complete $\mathbb Z_3$-order. Such orders are semiperfect: idempotents lift from their finite quotients by the complete-ring idempotent equation. In particular the endomorphism ring of an indecomposable lattice is local, and an indecomposable decomposition identifies the semisimple quotient with matrix rings over the corresponding residue division rings.

All three residue division rings here are $\mathbb F_3$. This is immediate for the cyclic modules $A_3$ and $N_7$. For $D_{10}$, restriction to its single rational third-cyclotomic constituent acts by a scalar in $\mathbb Z_3[\zeta_3]$, because the intersection lattice on that constituent is free of rank one over this DVR. Reduction gives a unital surjection $\operatorname{End}_{\mathscr A}(D_{10})\to\mathbb F_3$. Locality makes its kernel the radical. Hence

\[
E/\operatorname{rad}E
\cong M_a(\mathbb F_3)\times M_p(\mathbb F_3)
\times M_q(\mathbb F_3).
\tag{15}
\]

Use the reference pairings above to identify each module type with its dual. On the semisimple quotient, transpose duality is ordinary transpose on multiplicity matrices; the reference symmetry sign is positive for $A_3,N_7$ and negative for $D_{10}$. Therefore a perfect symmetric form on (10) induces nonsingular symmetric multiplicity matrices on the first two factors of (15), and a nonsingular alternating multiplicity matrix on the last. In particular,

\[
q\text{ is even}.
\tag{16}
\]

Diagonalize the first two finite matrices and put the last in standard alternating form. Lift these basis changes to integral module automorphisms. Choose unit diagonal lifts on the first two types and the alternating multiplicity matrix on the last. Combining them with the reference pairings gives a perfect symmetric block-diagonal form $B_0$ whose reduction in (15) agrees with that of the actual form $B$.

Set $T=B_0^{-1}B$, viewing forms as isomorphisms to the dual module. Then $T$ is $B_0$-self-adjoint and

\[
T\in1+\operatorname{rad}E.
\]

The radical is topologically nilpotent, since some power is contained in $3E$. The complete-ring square root $U=T^{1/2}$ exists: the binomial coefficients for exponent $1/2$ are integral at three, and the radical powers tend to zero. It is a self-adjoint unit commuting with $\nu$. Therefore

\[
B(x,y)=B_0(Ux,Uy).
\tag{17}
\]

This proves that (10) is isometric to an orthogonal sum of individual $A_3$ and $N_7$ blocks and pairs $D_{10}^2$. The fixed scaled form on each pair is $J_2\otimes J_2$, up to the displayed integral isometry; it is split of rank four and has square determinant. This follows by restricting the symmetric pairing $J_{10}\otimes J_2$ to the fixed lattice and dividing by three.

There are consequently integral commuting self-adjoint projections onto each $N_7$ block and each $D_{10}^2$ block. Their ranks are seven and twenty, both units at three. Their relative traces on the ninth-cyclotomic constituent are respectively one and two, rational numbers constant across all primitive embeddings.

## Shift-paired invariant line

Reduce the fixed scaled form $J_R$ modulo three. It is nondegenerate of dimension $m\ge4$ and determinant sign $-1$ by (5). Let $\overline v_1\ne0$ be the vector in (6). Since $k=p+q$ is odd and $q$ is even, $p$ is odd and positive.

We will choose one of the orthogonal block projections from the preceding section, extended by zero on $M_{\mathrm{reg}}$, whose fixed kernel contains an isotropic line pairing nontrivially with $\overline v_1$.

We use an elementary fact: the isotropic vectors span every nondegenerate quadratic space over $\mathbb F_3$ of dimension at least three, and they span a hyperbolic plane. For dimension at least three, diagonalization supplies an isotropic vector using two opposite coefficients or three equal coefficients. Complete it to a hyperbolic pair $e,f$ with bilinear pairing one. If $q$ denotes this reduced quadratic form, then for every vector $w$ in their orthogonal complement, $w+e-q(w)f$ is isotropic. Together with $e,f$, these vectors span the whole space.

If $p\ge3$, choose an $N_7$ block whose fixed line does not contain $\overline v_1$. The projection onto that block has fixed kernel of dimension $m-1\ge3$, and the restriction of pairing with $\overline v_1$ to that kernel is nonzero. The spanning fact supplies the desired isotropic line in the kernel.

Now let $p=1$. If $\overline v_1$ is not on the unique $N_7$ fixed line, its rank-seven projection works in the same way. Otherwise $\overline v_1$ lies on that nonsingular line. Since $k=1+q$ is a positive multiple of three and $q$ is even, $q\ge2$.

If $q\ge4$, project onto one $D_{10}^2$ block. Its fixed kernel contains the $N_7$ line and another $D_{10}^2$ fixed space, so is nondegenerate of dimension at least five. It contains the nonzero vector $\overline v_1$, and the spanning fact applies. If $q=2$ and $a\ge2$, the same projection has fixed kernel of dimension $a+1\ge3$ and works.

If $(p,q,a)=(1,2,1)$, that kernel is the plane from $N_7\perp A_3$. The complementary $D_{10}^2$ fixed space has square determinant. Equation (5) therefore makes this plane have nonsquare determinant, so it is hyperbolic. Its isotropic vectors span it and one pairs nontrivially with $\overline v_1$.

The only remaining possibility is

\[
(p,q,a)=(1,2,0),\qquad
\operatorname{rank}M'=7+2\cdot10=27.
\tag{18}
\]

Here $24n=27+9b=9(b+3)$, hence $8n=3(b+3)$ and $3\mid n$. The established divisor eight already proves (2). We may therefore finish this case immediately, without asserting a suitable line or divisor 24.

In every other case we obtain a local self-adjoint projection $S_3$ of rank seven or twenty and an isotropic line $H\subset A_K$ in the three-level part such that $S_3$ annihilates $H$ and (7) holds.

## Rational common operator

Replace $S_3$ by a rational operator $S$ using the affine rational-realization argument of [the fixed-part trace theorem](order-nine-fixed-trace.md#annihilating-the-fixed-space). Impose self-adjointness, commutation with $\nu$, annihilation of the rational regular summand in (4), and the exact rational equations

\[
\operatorname{Tr}(S\nu^j)=\operatorname{Tr}(S_3\nu^j),
\qquad0\le j\le8.
\tag{19}
\]

These are consistent rational linear equations because the right sides are the integer character values of the chosen block. Rational points are dense in their three-adic affine solution space. A sufficiently close rational point preserves integrality on $L_R$ and the zero induced action on the finite line $H$. Thus

\[
S^*=S,\qquad S\nu=\nu S,\qquad S(L_R)\subset L_R,
\qquad\operatorname{Tr}S\in\{7,20\}.
\tag{20}
\]

The fixed reduction still annihilates $H$. Equation (19) fixes every eigenspace trace, so the relative ninth-cyclotomic trace remains the rational number one or two. The third-cyclotomic relative trace is likewise constant. Exact idempotence of the rational operator is unnecessary.

## Actual three-neighbor

Let $C=K^\perp\cap L$, and let $\gamma:(A_K,q_K)\to(A_C,-q_C)$ be the discriminant isometry defining the original unimodular graph. The isometry $\nu$ acts trivially on $A_C$. Define the index-three even overlattices

\[
K_H=\{x\in K^*:[x]\in H\},\qquad
C_H=\{y\in C^*:[y]\in\gamma H\}.
\tag{21}
\]

Their discriminant forms are $H^\perp/H$ and $(\gamma H)^\perp/\gamma H$. Glue them along the isometry induced by $\gamma$, obtaining $L_H$. This is positive definite, even, and unimodular. Its intersection with $L$ is the original graph restricted to $H^\perp$; it has index three in both lattices. Thus $L_H$ is an actual three-neighbor.

The action $1_K\perp\nu|_C$ preserves this construction. It has the original rational profile and fixed lattice exactly $K_H$. Since $\det K_H=\det K/9$, its primitive defect is

\[
D_H=3.
\tag{22}
\]

The line $H$ lies in the elementary three-part. Removing its hyperbolic plane decreases that part's rank by two and leaves the nine-part unchanged. Therefore $b_H=b$, $d_{0,H}=2$, and the cube fixed-label dimension is still $k=t-b\ge3$.

The operator $S$ preserves both neighbors. Indeed it preserves $K_R,K_R^*,C_R,C_R^*$, and its induced discriminant actions correspond under the original graph isometry $\gamma$. Stability of $H$ gives stability of $\gamma H$. Self-adjointness gives stability of the perpendiculars. Thus $S$ preserves (21) and their residual graph over $R$.

Use the same shift $h$ and a standard lift on $L_H$, obtaining $g_H$ and $W_H=V_{L_H}^{\operatorname{orb}(g_H)}$. Since $9h=v\in K\subset K_H$, the order is nine. Its first primitive momentum coset $K_H^*-h$ is a subset of $K^*-h$. The oscillator profile is unchanged, so its conformal weight satisfies the same type-zero congruence. Every nonidentity power has positive moving oscillator minimum. The [completed defect-three theorem](order-nine-eisenstein-determinant.md#completion-for-nontrivial-primitive-defect) therefore applies to this actual orbifold and gives

\[
24\mid\dim(W_H)_n.
\tag{23}
\]

## Exact primitive partition

The condition (7) says $3h\notin K_H^*$. Since $[K^*:K_H^*]=3$, the class of $3h$ generates this quotient. Consequently

\[
K^*-h=\coprod_{j=0}^{2}\bigl(K_H^*-(1+3j)h\bigr).
\tag{24}
\]

The three negative primitive residues give the negatives of these cosets. For both the ordinary theta series and the series weighted by the even quadratic form $q_S(x)=B(x,Sx)/2$, it follows that

\[
\sum_{a\in(\mathbb Z/9)^\times}\Theta_{K_H^*-ah}
=2\Theta_{K^*-h},
\qquad
\sum_a\Theta_{S,K_H^*-ah}
=2\Theta_{S,K^*-h}.
\tag{25}
\]

The uninserted oscillator factor is the same for all primitive powers. By (19), the traces of $S$ on the primitive ninth-root eigenspaces are all equal; the third-root traces also agree. Hence the inserted oscillator ratio and vacuum anomaly are independent of the primitive power as well. This follows directly by permuting the fractional mode frequencies; it is stronger than merely knowing their sum from the absolute trace.

Write their common contribution as $E(S;q)$, and write $q^{\rho_{\mathrm{osc}}-n}\mathcal F$ for the common uninserted oscillator prefactor. The original six-sector insertion sum is

\[
6q^{\rho_{\mathrm{osc}}-n}\mathcal F
\bigl(\Theta_{S,K^*-h}+E(S;q)\Theta_{K^*-h}\bigr).
\]

The neighbor sum has defect factor three. Equation (25) makes it exactly the same expression. Thus the complete six-primitive inserted series agree. For primitive type-zero twists the full integer-weight subspace is the canonical selected constituent, so their selected critical insertion sums agree without an averaging denominator.

## Cube remainder and conclusion

The untwisted invariant insertion trace is integral in an algebraic extension of $R$ for both lattices, by the stable integral-lattice argument. Both selected cube traces are integral there too. The operator preserves the original $K_R$, so $B(K,K)\subset3\mathbb Z$ implies $q_S(v)\in3R$, even though $K_H$ has a unit fixed plane. Also $t_9(S)\in3R$, either by (19) or by the cyclotomic trace ideal.

For a cube momentum $\beta=\pi_F\lambda-jv/9$, $j=3,6$, in either lattice,

\[
q_S(\beta)=\tfrac12B(\lambda,S\pi_F\lambda)
-\frac j9B(\lambda,Sv)+\frac{j^2}{81}q_S(v)
\in\tfrac13R.
\tag{26}
\]

Here $\pi_F=(1+\nu^3+\nu^6)/3$, and $S$ is integral on the relevant lattice. Oscillator frequencies and the cube anomaly $t_9(S)/18$ have the same denominator bound. In both lattices $k=t-b\ge3$. The [selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) gives a factor $3^{\lceil k/2\rceil-1}\ge3$ at fixed momentum; nonfixed momentum orbits retain the full defect, at least $3^{\lceil k/2\rceil}\ge9$. Thus these denominators are cleared, including the endpoint $k=3$.

Let $P$ be the common selected primitive critical insertion sum and $I,I_H$ the respective untwisted-plus-cube sums. In a common integral closure $\mathcal O_R$ of $R$, the quadratic primary identities give

\[
\frac{\operatorname{Tr}S}{24}\dim W_n=I+P,
\qquad
\frac{\operatorname{Tr}S}{24}\dim(W_H)_n=I_H+P,
\qquad I,I_H\in\mathcal O_R.
\tag{27}
\]

Equation (23) makes the second left side integral. Hence the first left side is integral too. It is rational, so it belongs to $R$. Its trace is seven or twenty, a unit at three. Therefore $3\mid\dim W_n$. The [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) gives the stronger divisor 24 whenever the construction above is used. Together with the exceptional-case argument after (18), this proves (2) and its stated strengthening.

## Boundary and review

The nontrivial shift is essential to this transfer: if $h\in K^*$, then $3h$ pairs trivially with every order-three line in $A_K$, and (24) does not partition the original coset into three distinct shifted neighbor cosets. A scalar sum over neighbor incidence rows retains the factor three; the argument does not infer divisibility through neighbors in general.

Type zero gives $Q(v)+3t\equiv0\pmod9$. If $h\in K^*$, (3) implies $Q(v)\in9\mathbb Z$, so $3\mid t$ and therefore $3\mid b$. Thus every actual shift with $3\nmid b$ satisfies the nontrivial-shift hypothesis automatically. The shift-trivial residual with $3\mid b$ remains outside this note.

The complete saved note has passed author review and independent whole-file reviews by the supervising literature, normal-form, cutoff, triple-Leech, and rank-120 reviewers. These checks cover all (1)–(27), the primary classification source and its module presentation, exact arithmetic for both reference matrices, orthogonalization, every line-selection case, rational replacement, the actual neighbor and its type, the primitive partition, and the cube endpoint. The proof uses exact algebra and displayed matrices rather than a numerical assumption. This version is frozen for the research lead's final review.
