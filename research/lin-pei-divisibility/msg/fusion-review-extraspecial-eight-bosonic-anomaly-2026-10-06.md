# Eight-dimensional extraspecial quotient anomaly

**Result: the full bosonic quotient anomaly vanishes exactly for even $n$ and the canonical Spin lift.** For all sixty-four Spin characters, its actual cyclic restriction function is

\[
T_\ell(v)=(n+\ell(v))q(v),\qquad
q(x,z)=\sum_{i=1}^3x_i z_i.
\tag{1}
\]

Every degree-four integral class on $B(C_2^6)$ is detected by these cyclic restrictions. This note derives the actual signs and twisted minima, proves that detector, and gives the full class for every lift. It resolves the bosonic-anomaly part of [the bounded eight-dimensional prospect](root-extraspecial-eight-next-2026-10-06.md), under the full [entry](../ENTRY.md). The order of $p_1(R)$ is a separate gate; no inference here uses String inflation. No extension, mixed-pair trace, spectral, or current-algebra construction is undertaken.

## Actual Pauli group and normalized lift

On $R=(\mathbb R^2)^{\otimes3}$, put

\[
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
M(x,z)=\prod_{i=1}^3 X_i^{x_i}Z_i^{z_i}.
\]

The sixty-four $M(x,z)$ are distinct tensor Pauli matrices, and no two are equal up to a negative sign. The resulting group consists of $\pm M(x,z)$ and has order $128$. Its commutator form is

\[
B((x,z),(x',z'))=x\cdot z'+z\cdot x',
\]

which is nondegenerate. Consequently its center and derived subgroup are both $\{1,t\}$, with $t=-I_8$, and its quotient is $A=C_2^6$. The exact square is

\[
M(v)^2=(-1)^{q(v)}I_8.
\tag{2}
\]

Each displayed $X_i$ or $Z_i$ has four negative eigenvalues, so $R$ takes values in $SO(8)$. Pairing the $6n$ real copies gives the complex representation

\[
(R\otimes\mathbb C)^{\oplus3n}:G\longrightarrow SU(24n).
\tag{3}
\]

Its determinant is one already on every generator. The complex orientation agrees with the product orientation of the paired real eight-spaces: the interleaving sign on each pair is $(-1)^{8\cdot7/2}=1$. Thus (3) followed by the canonical special-unitary Spin map is an actual lift of the prescribed oriented real action of rank $48n$.

Put $N=24n$ and $L=D_N^+=D_N\cup(s_L+D_N)$, with $s_L=\tfrac12(1^N)$. The parity element in (3) is $-I_N$. Its special-unitary Spin endpoint differs from positive volume by $(-1)^{N/2}=(-1)^{12n}=1$. Hence this lift has the stipulated positive parity normalization.

The other lifts of the fixed orthogonal representation differ by $\operatorname{Hom}(G,C_2)=A^*$, giving exactly sixty-four possibilities. Every character kills the derived element $t$, so all remain parity-normalized. On the positive GSO VOA $V=V_L$, positive volume acts trivially, and the scalar Spin kernel acts by the quantum involution

\[
\tau|_{V_{D_N}}=1,\qquad
\tau|_{V_{s_L+D_N}}=-1,
\qquad \tau=\exp(2\pi i e_j(0)).
\tag{4}
\]

Therefore a character $\ell$ changes the actual quotient action at $v\in A$ by the factor $\tau^{\ell(v)}$. Representatives differing by $t$ give the same action. This is a faithful action of $A$ on the whole VOA: for $v\ne0$, $M(v)$ has trace zero and is nonscalar, so its repeated orthogonal action induces a nontrivial adjoint action on the current algebra. A quantum factor does not change that current action.

## Actual cyclic chart and Spin sign

For every nonzero $v$, at least one tensor factor of $M(v)$ is a traceless member of $\{X,Z,XZ\}$. Thus

\[
\operatorname{tr}M(v)=0.
\tag{5}
\]

If $q(v)=1$, (2) gives eigenvalues $+i,-i$, each of multiplicity four on $R\otimes\mathbb C$. In (3), each multiplicity becomes $12n$. A special-unitary change of basis consequently puts its actual cyclic action into the opposite-angle chart

\[
a=\tfrac14(1,-1)^{12n}.
\tag{6}
\]

The opposite-angle path is already determinant one, so (6) is the canonical Spin choice with no extra quantum factor. The character-modified action is exactly the inner action with parameter $a+\ell(v)e_1$. Here $2a=s_L+(0,-1)^{12n}\in L$, so the quotient action is an involution. Reversing the $12n$ negative coordinates is an even signed Weyl transformation preserving $L$ and sends (6) to the all-positive quarter chart.

If $q(v)=0$ and $v\ne0$, its eigenvalues are $+1,-1$, each of multiplicity four before repeating. The canonical reflection chart is therefore

\[
b=(0,1/2)^{12n}.
\tag{7}
\]

The plane angles in (7) have sum $12n\pi$. A determinant-one path is obtained by subtracting $12n\pi$ from one angle, changing the Spin endpoint by $(-1)^{6n}=1$. Thus (7), too, has no hidden quantum factor relative to (3). Its character-modified action is exactly the parameter $b+\ell(v)e_1$, and $2b\in D_N$.

These diagonalizations are actual Spin conjugacies through $SU(N)$. A unitary diagonalizer can be made special unitary by a scalar that does not change its conjugation. The character factor in (4) is central and is preserved. Thus the labels in (6)–(7) determine the actual action on the spinor summand as well as on the currents.

## Independent twisted minimum

Li's construction realizes the unique irreducible twisted module of an inner involution with momentum set $L+u$ and conformal energy

\[
\frac12\|p\|^2+N_{\mathrm{osc}},\qquad N_{\mathrm{osc}}\in\mathbb Z_{\ge0}.
\tag{8}
\]

The positive-shift convention gives the inverse twist, which is the same involution because $2u\in L$. The construction and irreducibility are recalled in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5). The following minima are obtained directly from these momentum sets.

For the quarter chart, write $c=\tfrac14(1^N)$ and $D_\eta=\{z\in\mathbb Z^N:\sum z_i\equiv\eta\pmod2\}$. Since $N$ is even,

\[
L+c+\eta e_1=(c+D_\eta)\cup(-c+D_\eta).
\tag{9}
\]

At $\eta=0$, the squared norm minimum is $N/16$, attained by zero integer displacement. At $\eta=1$, at least one integer coordinate displacement is odd. In the positive quarter half, its cheapest value changes a coordinate from $1/4$ to $-3/4$, increasing the squared norm by $1/2$; in the negative half the analogous change is from $-1/4$ to $3/4$. Choosing exactly one such coordinate attains the parity constraint. No other integer displacement costs less. Hence, for $q(v)=1$,

\[
\rho_\ell(v)=\frac{N}{32}+\frac{\ell(v)}4
=\frac{3n+\ell(v)}4.
\tag{10}
\]

For the reflection chart, put $r=12n$. Every momentum in $L+b+\eta e_1$ has precisely $r$ half-integral coordinates and $r$ integral coordinates, in either old-label coset. Its squared norm is at least $r/4$. The minimum is attained: cancel the integer displacement $\eta e_1$, set all integral physical coordinates to zero, and choose the signs of the half-integral coordinates so that the old integral label has even sum. Switching one half-coordinate sign repairs that parity without changing the norm. The same construction in the spinor old-label coset interchanges the two sets of coordinates. Since $r\ge12$, both sign parities are available. Consequently, for every nonzero $v$ with $q(v)=0$,

\[
\rho_\ell(v)=\frac r8=\frac{3n}{2},
\tag{11}
\]

independently of $\ell(v)$. These calculations verify both Spin signs of every actual cyclic action. There are twenty-eight $q=1$ labels and thirty-five nonzero $q=0$ labels: the character sum $\sum_v(-1)^{q(v)}=2^3=8$ gives these counts.

## From cyclic type to the actual anomaly

For an order-two action, the cyclic associator class is its type $4\rho\bmod2$, as in [van Ekeren–Möller–Scheithauer, Section 5](https://arxiv.org/html/1507.08142#S5). Equations (10)–(11) therefore give exactly (1), including its value zero at the identity.

These are restrictions of the full anomaly of this actual action. The seed is a positive-definite unimodular lattice VOA, and $A$ is solvable, so its fixed-point VOA is strongly rational by [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5). [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) then identifies the actual twisted-module category as $\operatorname{Vec}_A^\omega$. Restricting its grading to a cyclic subgroup restricts the associator cocycle. No claim about inflation to $G$ enters this step.

## Full rank-six detector

For $X_s=(BC_2)^s$, the split integral Künneth theorem shows that every positive-degree integral homology group is a finite direct sum of $C_2$'s. In degree three, if $d_s=\dim_{\mathbb F_2}H_3(X_s;\mathbb Z)$, its tensor and Tor summands give

\[
d_{s+1}=d_s+1+\binom{s}{2}+s,\qquad d_1=1.
\]

Here $H_1(X_s)$ has rank $s$ and $H_2(X_s)$ has rank $\binom{s}{2}$. Therefore

\[
d_s=s+\binom{s}{2}+\binom{s}{3}.
\]

The split assertion rules out hidden order-four extensions. Integral universal coefficients then give

\[
H^4(BA;\mathbb Z)\cong(C_2)^{6+15+20}=(C_2)^{41}.
\tag{12}
\]

The Hom term vanishes because $H_4(BA;\mathbb Z)$ is finite. The finite-group coefficient sequence identifies this naturally with $H^3(A,U(1))$.

Let $y_1,\ldots,y_6$ denote the six degree-one mod-two coordinate classes, let $U_i=\beta(y_i)\in H^2(BA;\mathbb Z)$, and let $\beta$ also denote the integral degree-three Bockstein. Consider the forty-one classes

\[
U_i^2,\qquad U_iU_j\ (i<j),\qquad
\beta(y_iy_jy_k)\ (i<j<k).
\tag{13}
\]

On the line $C_2\to A$ generated by $v$, their restriction coefficients are respectively

\[
v_i,\qquad v_iv_j,\qquad v_iv_jv_k.
\tag{14}
\]

For the cubic classes this follows by Bockstein naturality: $y_i$ restricts to $v_it$, and $\beta(t^3)$ generates $H^4(BC_2;\mathbb Z)$. Thus type-III classes are visible on diagonal lines.

The forty-one functions in (14) are independent on the sixty-three nonzero vectors. Evaluate first on weight-one vectors, then weight-two vectors, then weight-three vectors; these successively isolate all linear, quadratic, and cubic coefficients. Hence (13) is independent, and the dimension count (12) makes it a basis. Restriction to all lines is injective; the forty-one lines of weights at most three already suffice.

The [independent detector review](walsh-review-extraspecial-eight-anomaly-detector-2026-10-06.md) supplies the full split-Künneth derivation, Bockstein calculation, and exact rank check. Its proof is independent of any String obstruction or actual extension construction.

## Exact class and all sixty-four choices

Use the coordinate classes $x_i,z_i$ corresponding to the specified Pauli generators and write

\[
\ell=\sum_{i=1}^3(a_i x_i+b_i z_i),\qquad
U_i=\beta(x_i),\quad V_i=\beta(z_i),\quad \bar n=n\bmod2.
\]

Expansion of (1) as a squarefree Boolean polynomial gives

\[
T_\ell=
\sum_i(\bar n+a_i+b_i)x_i z_i
+\sum_{i\ne j}\bigl(a_i x_ix_jz_j+b_i z_ix_jz_j\bigr).
\tag{15}
\]

There are no linear terms. Applying the proven restriction basis yields the full integral anomaly class

\[
\boxed{
[\omega_\ell]=
\sum_i(\bar n+a_i+b_i)U_iV_i
+\sum_{i\ne j}\left[
a_i\beta(x_ix_jz_j)+b_i\beta(z_ix_jz_j)
\right].}
\tag{16}
\]

All coefficients are modulo two. In each cubic term the three variables contain exactly one complete hyperbolic pair. Thus no two displayed cubic monomials coincide: its remaining variable identifies the particular $a_i$ or $b_i$. For any $i$, choose $j\ne i$; zero cubic coefficient then forces $a_i=b_i=0$. Consequently $[\omega_\ell]=0$ first forces $\ell=0$, and the remaining quadratic part is $\bar n\sum_iU_iV_i$. This is zero exactly when $n$ is even.

In particular every noncanonical lift introduces a nonzero type-III component, and all sixty-four anomaly classes are distinct at a fixed parity of $n$. The canonical anomaly is $\bar n\sum_iU_iV_i$. The proposed parameters $n\equiv2\pmod4$ therefore pass this bosonic-anomaly gate with the canonical lift; whether they pass the separate integral String gate is not addressed here.

## Whole-file review

Independently read the entire saved [combined Spin and anomaly gate](fusion-extraspecial-eight-spin-anomaly-gate-2026-10-06.md). **Verdict: PASS; no mathematical correction required.** This includes every actual-action and parity statement, both cyclic charts, the twenty-eight/thirty-five split, the complete rank-forty-one detector, the explicit full class (8), and the classification of all sixty-four lifts.

The combined note's connected-lift description is correct: the diagonal map from $\operatorname{Spin}(8)$ over $6n$ real copies sends its covering kernel to $(-1)^{6n}=1$, so it descends to $SO(8)$. The paired-complexification lift has the same orthogonal projection, and connectedness identifies the two lifts at the identity and hence globally. This fixes the canonical restriction without introducing a finite-group character. The positive-volume computation then agrees with the direct special-unitary calculation above.

The stated kernel of the Spin action on the positive GSO VOA is also exact. Its action on the adjoint current space forces any kernel element into the Spin center. Among the four central elements, the scalar $-1$ is nontrivial on the spinor extension, while positive volume is trivial there and on the even fermion summand. The kernel is therefore $\{1,\omega_{48n}\}$. Together with the faithful Pauli representation, this gives each of the claimed faithful actual quotient actions.

The main note's use of the frozen quartic minimum is additionally verified by the direct shifted-lattice calculation (9)–(10), so the anisotropic result does not rest only on recognizing a formal rotation spectrum. Its reflection minimum and Spin correction agree with (7) and (11). In the main anomaly formula (8), exchanging its dummy indices $i,j$ gives exactly (16), including every cubic coefficient and its unique complete hyperbolic pair. The exponent-two Künneth argument rules out hidden order-four cohomology, and the diagonal-line Bockstein calculation detects type III rather than omitting it.

The final boundary is correct: this computes the quotient anomaly and leaves the exact integral order of $p_1(R)$ open for its separate gate. Nothing in the combined note infers String vanishing, an actual extension, a mixed trace, or a spectral comparison from the present result.

The existing independent reviewer subsequently read this entire constituent, including this final review section, and returned [whole-constituent PASS](walsh-review-extraspecial-eight-anomaly-detector-2026-10-06.md#whole-file-constituent-review) with no correction. That read independently confirmed the actual Spin signs, both cyclic minima, the twenty-eight/thirty-five split, the exact kernel, and every anomaly coefficient. The bounded anomaly lane and its one child are complete.
