# Shifted order-nine quadratic trace

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation. The Markdown style skill is applied. This note extends the quadratic insertion argument to a nonzero fixed space and a rational fixed shift. It gives sufficient conditions, including a concrete multiplicity range; it does not assert that every order-nine action admits the required integral endomorphism.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

have actual order nine and type zero, with $\nu$ of exact order nine. Put

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,\qquad
r+2s+6t=24n,\qquad t>0,
\]

\[
R=\mathbb Z_{(3)},\qquad v=9h\in K,\qquad
\det K=3^a,\qquad D=3^{(s+t-a)/2}.
\tag{1}
\]

The fixed discriminant group has exponent dividing nine. Write $b$ for its number of elementary divisors equal to nine, and set

\[
k=t-b.
\tag{2}
\]

Suppose there is a rational endomorphism $S$ of $L\otimes\mathbb Q$ such that

\[
S^*=S,\qquad S\nu=\nu S,\qquad S(L\otimes R)\subset L\otimes R,
\qquad \operatorname{Tr}S\in R^\times.
\tag{3}
\]

Here adjoint means adjoint for the lattice form $B$. Write $q_S(x)=B(x,Sx)/2$, and let $V_9=\ker\Phi_9(\nu)$.

**Quadratic criterion.** Each row below is sufficient for the actual canonical orbifold $W=V_L^{\operatorname{orb}(g)}$ to satisfy

\[
\boxed{24\mid\dim W_n.}
\tag{4}
\]

| Condition on $S$ and the shift | Primitive defect condition | Cube condition |
| --- | --- | --- |
| $q_S(v)\in3R$ | $D\ge27$ | $k\ge3$ |
| No additional condition | $D\ge81$ | $k\ge5$ |
| $S|_{V_9}=0$ and $Sh=0$ | $D\ge9$ | None |

In any row, vanishing of all primitive weight-$n$ spaces replaces its primitive defect condition. Vanishing of both cube weight-$n$ spaces replaces its cube condition. A further replacement for the cube condition is $t=3n$ with $n\ge2$; this boundary assertion holds for every $S$ in (3) and every allowed shift.

Useful sufficient cutoffs are

\[
6s+2t>9r\quad\Longrightarrow\quad
(V_L(g^j))_n=0\quad((j,9)=1),
\]

\[
t>3n\quad\Longrightarrow\quad
(V_L(g^3))_n=(V_L(g^6))_n=0.
\tag{5}
\]

The actual shifted minimum momentum energy can improve either cutoff.

The first shift condition holds if $Sh=0$. It also holds if $Sh=\kappa h$ for $\kappa\in R$: type zero implies $Q(v)\in3\mathbb Z$, where $Q(x)=B(x,x)/2$.

Combining the criterion with the integral endomorphism result in [order-nine-fixed-trace.md](order-nine-fixed-trace.md) gives the concrete theorem

\[
\boxed{s>r\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{6}
\]

This holds for every rational fixed shift making $g$ an actual type-zero automorphism, with no cutoff on $t$. There is also the sufficient cutoff region

\[
\boxed{r\ne s,\quad t\ge3n,\quad6s+2t>9r.}
\tag{7}
\]

The local endomorphism theorem is a separate input. Its existence conclusion is not inferred merely from $K\ne0$ or $s>0$.

There is also an unconditional consequence on the other side of the multiplicity comparison: under the same actual normal-form and shift hypotheses, $r>s$ and $D\ge81$ imply (4).

When $r=s$, the same conclusion holds if $D\ge27$ and the local commuting trace ideal is $\mathbb Z_3$. This is an additional hypothesis: the companion classifies the nonunit ideals $3\mathbb Z_3$ and $9\mathbb Z_3$ and exhibits actual actions with ideal $3\mathbb Z_3$.

## Actual sector and quadratic identity

The finite-order normal form applies to every positive-definite even lattice, including rooted lattices, as recorded in [lattice-normal-form.md](lattice-normal-form.md). An odd-order standard lift has its isometry's order, and its powers are standard on their own fixed lattices. Consequently $v=9h\in K$, and $g^j=\widehat\nu^{\,j}e^{2\pi i(jh)_0}$, with no extra shift introduced by cubing. These lift facts and their primary references were verified in [the projection note](lattice-order-nine-projection.md#actual-power-and-sector).

Every nonidentity isometry power has positive oscillator energy, while momentum energy is nonnegative. Thus all nonidentity twisted modules are positive. The canonical type-zero construction supplies

\[
W=\bigoplus_{i\bmod9}X_{i0},\qquad
q(X_{ij})=ij/9\pmod1.
\tag{8}
\]

In particular, the full integer-weight part of a primitive twist is already its selected $X_{i0}$. For a cube twist, the integer-weight part contains the second labels $0,3,6$; selection remains necessary. These are the conventions of [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3).

For an integral lattice basis $\beta_i$ and its dual basis $\beta_i^*$, define

\[
a_S=\frac12\sum_i\beta_i(-1)(S\beta_i^*)(-1)\mathbf1.
\tag{9}
\]

The torus shift acts trivially on this state, and $S\nu=\nu S$ makes it fixed by the lift. The [quadratic trace proof](lattice-order-nine-quadratic.md#quadratic-state-and-critical-trace) applies unchanged: $a_S-(\operatorname{Tr}S)/(24n)\,\omega$ is primary of weight two, and its scalar one-point function on the holomorphic VOA $W$ has zero Fourier constant. Hence

\[
\boxed{\operatorname{Tr}_{W_n}o(a_S)=\frac{\operatorname{Tr}S}{24}\dim W_n.}
\tag{10}
\]

The right side is rational. We will show that the left side is integral over $R$. A rational number integral over the integrally closed ring $R$ belongs to $R$, so (3) then proves $3\mid\dim W_n$. The already established order-three tower gives $8\mid\dim W_n$ for every actual order-nine lattice orbifold; see [the projection note](lattice-order-nine-projection.md#primitive-inserted-trace). This proves (4).

Individual selected traces need not be rational. Only their sum in (10) is descended to $R$.

## Untwisted invariant lattice

Choose the standard lift with sign-valued cocycle, and put $O=R[\zeta_9]$. Any other standard lift is torus-conjugate to this one without changing the fixed component of $h$. At each integer grade $N$, extend the ordinary monomial Fock lattice to a finite free $O$-module $\mathcal F_{N,O}$. On its momentum-$\lambda$ summand,

\[
g(e^\lambda)=\eta(\lambda)\zeta_9^{B(v,\lambda)}e^{\nu\lambda},
\qquad\eta(\lambda)\in\{1,-1\},
\]

\[
o(a_S)=q_S(\lambda)+\sum_{m>0}mD_{S,m}.
\tag{11}
\]

Here $D_{S,m}$ is the derivation induced by $S$ on the mode-$m$ symmetric algebra. Both operators preserve $\mathcal F_{N,O}$ and commute. The invariant kernel is therefore preserved by $o(a_S)$, and its complex scalar extension is $(V_L^g)_N$.

The ring $O$ is the integral closure of $R$ in $\mathbb Q(\zeta_9)$ and is a DVR, since three is totally ramified. The invariant kernel is finite torsion-free, hence free over $O$. Taking its matrix trace proves

\[
\operatorname{Tr}_{(V_L^g)_N}o(a_S)\in O.
\tag{12}
\]

No averaging denominator is introduced. Equivalently, the eigenvalues of the invariant restriction are among those of an integral matrix on $\mathcal F_{N,O}$, so their sum is integral over $R$.

## Twisted energy and denominator

For $j\ne0$, let $F_j=L^{\nu^j}$ and let $\pi_j$ be its rational orthogonal projection. Primitivity and unimodularity give $\pi_jL=F_j^*$. The shifted twisted-lattice construction has momentum coset

\[
\beta\in F_j^*-jh
\]

and a finite defect factor independent of momentum. The construction for arbitrary unimodular $L$ is explicitly stated in [Möller–Scheithauer, §2.2, printed p. 7](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf).

On a momentum-Fock summand, the quadratic zero mode is

\[
o(a_S)=q_S(\beta)
 +\sum_{\ell>0}\ell D_{S,\ell}
 +\Delta_j(S),
\qquad
\Delta_j(S)=\frac14\sum_{0<\alpha<1}
\alpha(1-\alpha)\operatorname{Tr}(S|\mathfrak h_{j,\alpha}).
\tag{13}
\]

The mode number $\ell$ belongs to $\frac19\mathbb Z$ for a primitive twist and to $\frac13\mathbb Z$ for a cube twist. Formula (13) follows by linearity from the free-boson vacuum anomaly. More explicitly, the real selfadjoint matrix $S$ has an orthogonal eigenspace decomposition preserved by $\nu$; summing each eigenspace's Heisenberg energy tensor gives the displayed formula. The finite defect factor carries no Heisenberg energy.

All eigenvalues of $S$ are integral over $R$, since $S$ preserves $L\otimes R$. Simultaneous diagonalization with $\nu$ therefore makes the oscillator term in (13) integral over $R$ after multiplication by nine, or by three in a cube twist.

Write $\beta=\pi_j\lambda-jv/9$, with $\lambda\in L$. Because $S$ commutes with the projection and $Sv$ is fixed,

\[
q_S(\beta)
=\frac12 B(\lambda,S\pi_j\lambda)
 -\frac j9 B(\lambda,Sv)
 +\frac{j^2}{81}q_S(v).
\tag{14}
\]

For primitive $j$, $\pi_j=(1+\nu+\cdots+\nu^8)/9$, so the first two terms lie in $\frac19R$. For $j=3,6$, put $F=L^{\nu^3}$ and use $\pi_F=(1+\nu^3+\nu^6)/3$; those terms lie in $\frac13R$. Thus

| Condition | Primitive momentum energy | Cube momentum energy |
| --- | --- | --- |
| Arbitrary $S$ in (3) | $\frac1{81}R$ | $\frac19R$ |
| $q_S(v)\in3R$ | $\frac1{27}R$ | $\frac13R$ |

For later use, type zero gives an ordinary norm congruence. Since $9K^*\subset K$, evenness implies $9Q(\alpha)\in\mathbb Z$ for $\alpha\in K^*$. The primitive oscillator energy is $(3s+7t)/27$, and therefore

\[
9\rho_g\equiv\frac{7t}{3}+\frac{Q(v)}9\pmod{\mathbb Z}.
\]

Consequently

\[
\boxed{Q(v)+3t\equiv0\pmod9,\qquad Q(v)\in3\mathbb Z.}
\tag{15}
\]

This retains the shift in the type calculation; the unshifted anomaly need not itself have type zero.

## Cyclotomic anomaly

The primitive ninth-root contribution in (13) cannot in general be recovered from the single number $\operatorname{Tr}_{V_9}S$. We instead use its relative cyclotomic trace.

Set $E_9=\mathbb Q(\zeta_9)$, acting on $V_9$ through $\nu$, and define the global relative trace $\tau=\operatorname{Tr}_{E_9}(S|_{V_9})\in E_9$. The lattice $(L\otimes\mathbb Z_3)\cap(V_9\otimes\mathbb Q_3)$ is a free module over $\mathbb Z_3[\zeta_9]$, so $\tau$ is integral at three. Selfadjointness gives $\tau=\overline\tau$: the bilinear pairing identifies the restrictions on inverse eigenvalues as adjoints. Thus $\tau$ belongs to the real cubic integer ring localized at three.

Put $u=\zeta_9+\zeta_9^{-1}$. Its polynomial is $u^3-3u+1$, and $u+1$ has Eisenstein polynomial $x^3-3x^2+3$ at three. Hence the local real integer ring is $\mathbb Z_3[u]$. Its rational traces are

\[
\operatorname{Tr}(1)=3,\qquad\operatorname{Tr}(u)=0,
\qquad\operatorname{Tr}(u^2)=6.
\tag{16}
\]

In particular, its trace ideal is $3\mathbb Z_3$. Let $\tau_1,\tau_2,\tau_4$ be the three conjugates, indexed by the inverse pairs of primitive ninth roots. Their contribution to a primitive anomaly is

\[
\Delta_9(S)=\frac{4\tau_1+7\tau_2+10\tau_4}{81}
=\frac{7(\tau_1+\tau_2+\tau_4)/3+\tau_4-\tau_1}{27}.
\tag{17}
\]

Changing the primitive power permutes the three conjugates, so the same denominator bound holds. The third-root relative trace is fixed by conjugation and lies in $R$; its anomaly is that trace divided by nine. Therefore every primitive $\Delta_j(S)$ belongs to $\frac1{27}O$.

For a cube twist, the anomaly is

\[
\Delta_3(S)=\Delta_6(S)=\frac{\operatorname{Tr}_{V_9}S}{18}\in\frac13R.
\tag{18}
\]

Indeed the rational trace of $\mathbb Z_3[\zeta_9]$ is contained in $3\mathbb Z_3$, so $\operatorname{Tr}_{V_9}S\in3R$. Thus (13) has algebraically integral eigenvalues after multiplication by three when $q_S(v)\in3R$, or by nine without that condition, in every cube twist.

These arguments concern local integrality of rational or algebraic quantities. No embedding of $\mathbb Q_3$ into $\mathbb C$ is used.

## Primitive trace

Every primitive momentum-Fock component has defect multiplicity $D$ from (1). The operator (13) is the identity on that finite factor. At each grade its trace is therefore $D$ times a sum of eigenvalues with their Fock multiplicities; there is no normalization by the dimension of that factor.

Equations (14) and (17) show that all these eigenvalues belong to $\frac1{27}$ times the integral closure of $R$ when $q_S(v)\in3R$, and to $\frac1{81}$ times that closure in general. This proves primitive critical-trace integrality under the first two rows of the criterion. Equation (8) identifies the entire integer-grade primitive space with its canonical selected constituent, so no further projection divides the trace.

If $S|_{V_9}=0$ and $Sh=0$, its primitive anomaly has denominator at most nine, and its momentum and oscillator terms do also. Thus $D\ge9$ suffices. In a cube twist, $S\pi_F=S$ now gives

\[
q_S(\pi_F\lambda-jh)=q_S(\lambda)\in R,
\qquad j=3,6.
\]

Only integer-moded oscillators remain in (13), and the cube anomaly is zero. The entire cube spectrum is consequently integral over $R$, as is its restriction to either selected constituent. This proves the third row without a cube defect hypothesis.

## Cube defect and exact fixed dimension

Put $\sigma=\nu^3$, $F=L^\sigma$, and $C=L\cap F^\perp$. Write $\det F=3^{a_3}$. The finite defect group is

\[
N=C/(1-\sigma)L=C/(1-\sigma)C^*.
\tag{19}
\]

It carries a nondegenerate alternating commutator pairing, and each momentum fiber has an irreducible projective representation of dimension $\sqrt{|N|}$. This is the construction of [Bakalov–Kac, §4.4, equation (4.53), and §4.5](https://arxiv.org/html/math/0402315), with the explicit quotient and centralizer covariance given in [Gemünden–Keller, §5.2, equations (78)–(79), and §6.1, equation (100)](https://arxiv.org/html/1909.09626).

Since $1+\sigma+\sigma^2=0$ on $C$, one has $3C\subset(1-\sigma)L$. Consequently $N$ is a symplectic $\mathbb F_3$-space, with

\[
\dim_{\mathbb F_3}N=m=3t-a_3=2d,
\qquad D_3=3^d.
\tag{20}
\]

The induced action $A$ of $\nu$ on $N$ satisfies $A^3=1$. Let $k=\dim\ker(A-1)$. In characteristic three, $(A-1)^3=0$, so $k\ge\lceil m/3\rceil$.

There is also an exact expression for $k$. Put $Q_\nu=1+\nu+\nu^2$. The coinvariant quotient gives

\[
\begin{aligned}
3^k
&=|N/(\nu-1)N|\\
&=[C:(1-\nu)(C+Q_\nu C^*)]\\
&=\frac{|\det(1-\nu|_C)|}{[C+Q_\nu C^*:C]}
=\frac{3^t}{|\operatorname{im}(Q_\nu:C^*/C\to C^*/C)|}.
\end{aligned}
\tag{21}
\]

The unimodular gluing of $F$ and $C$ identifies their discriminant groups equivariantly for $\nu$, with opposite discriminant forms. The two $Q_\nu$ images therefore have the same cardinality. On $F\otimes\mathbb Q$, $Q_\nu=3\pi_K$, and

\[
\pi_KF^*=\pi_K\pi_FL=\pi_KL=K^*.
\]

Hence $Q_\nu F^*=3K^*$, and

\[
\frac{Q_\nu F^*+F}{F}
\cong\frac{3K^*}{3K^*\cap K}
\cong 3(K^*/K).
\tag{22}
\]

The last group has order $3^b$, because $K^*/K$ has exponent dividing nine. Equations (21)–(22) prove

\[
\boxed{k=t-b.}
\tag{23}
\]

This identity is independent of the shift. For $g^6$, $(1-\sigma^2)C^*=(1-\sigma)C^*$, so the same group, action, and value of $k$ apply.

## Selected cube multiplicity

First consider a fixed momentum $\beta\in F^*-3h$ with $\nu\beta=\beta$. Let $E_\beta$ be its defect representation. Heisenberg covariance factors the canonical $g$-action on this momentum component as the oscillator action times an operator $T_\beta$ on $E_\beta$. The cube of $T_\beta$ is scalar. One may rescale it by a root of unity to obtain $T^3=1$, compensating by the inverse scalar on the oscillator factor. This rephasing does not change any selected space or its dimension.

Here is a direct reason for the scalar assertion. On the $g^3$-twisted module, (8) gives $g^3=e^{2\pi iL_0}$; on the $g^6$-twisted module it gives $g^3=e^{4\pi iL_0}$. After the oscillator covariance is removed, these operators are scalar on a fixed momentum defect fiber. The shift changes central characters and scalar phases, but $h\perp C$, so it does not change the induced action $A$ on the Weyl labels in $N$.

The Weyl operators $W_x$, $x\in N$, form a basis of $\operatorname{End}(E_\beta)$. Conjugation by $T$ permutes their indices by $A$. On $\ker(A-1)$ its scalar factors form a character, because conjugation preserves products of Weyl operators. Consequently, for $z=\operatorname{Tr}T$,

\[
z\overline z
=\operatorname{Tr}_{\operatorname{End}(E_\beta)}\operatorname{Ad}T
\in\{0,3^k\}.
\tag{24}
\]

The equality on the left follows also from $T^3=1$: its inverse trace is its complex-conjugate trace. If $z\ne0$, it belongs to $\mathbb Z[\zeta_3]$ and has norm $3^k$. The prime over three is unique, with $v_3(1-\zeta_3)=1/2$. Thus $z$ has valuation $k/2$. For $j=0,1,2$, the rational integer

\[
\zeta_3^{-j}z+\zeta_3^j\overline z
\]

has valuation at least $\lceil k/2\rceil$. Since $m=2d\ge k$, one has $d\ge\lceil k/2\rceil$. Each eigenspace dimension

\[
\dim E_\beta(T=\zeta_3^j)
=\frac{3^d+\zeta_3^{-j}z+\zeta_3^j\overline z}{3}
\tag{25}
\]

is therefore divisible by

\[
3^{\max(0,\lceil k/2\rceil-1)}.
\tag{26}
\]

The same bound holds when $z=0$.

Because $S$ commutes with $\nu$ and is real selfadjoint, the oscillator space has a basis of simultaneous eigenvectors for its quadratic energy and the oscillator action of $g$. For every such vector, canonical selection picks an eigenspace of the defect implementer. Equation (26) therefore remains a multiplicity factor for each selected energy eigenvalue.

The other momentum orbits have length three. At an integer grade, (8) gives $g^3=1$ on the entire cube-twisted space. The invariant subspace on three cyclically permuted momentum components is the graph

\[
x\longmapsto x+gx+g^2x.
\]

It is isomorphic to one full momentum component and intertwines $o(a_S)$. Thus it retains the whole defect multiplicity $D_3$, rather than losing a factor of three. These components satisfy at least the bound in (26) as well.

Combining (18), (14), and (26), $k\ge3$ cancels the possible denominator three when $q_S(v)\in3R$, while $k\ge5$ cancels the possible denominator nine in general. This proves integrality over $R$ of the selected cube traces in the first two rows of the criterion, at every integer grade.

## Cutoff and boundary

The primitive oscillator energy and its difference from the critical grade are

\[
\rho_{\mathrm{osc}}=\frac{3s+7t}{27},\qquad
\rho_{\mathrm{osc}}-n=\frac{6s+2t-9r}{216}.
\tag{27}
\]

The cube oscillator energy is $t/3$. All momentum and oscillator excitation energies are nonnegative, proving (5). More precisely, one may replace (5) by the shifted inequalities

\[
\frac{3s+7t}{27}+\min_{\beta\in K^*-jh}Q(\beta)>n
\quad\text{for each primitive }j,
\]

\[
\frac t3+\min_{\beta\in F^*-jh}Q(\beta)>n
\quad(j=3,6).
\tag{28}
\]

At $t=3n$, any critical cube state must have zero momentum and no oscillator excitation. If $3h\notin F^*$, both cube spaces vanish. Otherwise their full ground dimensions are $D_3$, and their selected dimensions are covered by (25).

There is a shift-independent bound at this boundary for $n\ge2$. The rank equation gives $\operatorname{rank}F=6n$. Since $F$ is three-elementary, $a_3\le6n$, so $m=9n-a_3\ge3n$. For $n\ge3$, $m$ is even and at least ten, which gives $k\ge\lceil m/3\rceil\ge3$.

For $n=2$, the only smaller possibility is $m=6$, which would give $a_3=12=\operatorname{rank}F$. All twelve Smith factors of $F$ would then be three. Dividing its Gram matrix by three produces an even unimodular positive-definite lattice of rank twelve, impossible because its rank must be divisible by eight. Thus $m\ge8$, again giving $k\ge3$.

It follows that

\[
\boxed{t=3n,\quad n\ge2\quad\Longrightarrow\quad
3\mid\dim(X_{30})_n,\quad3\mid\dim(X_{60})_n.}
\tag{29}
\]

At zero momentum with no oscillator excitation, (13) is the scalar in (18), which belongs to $\frac13R$. Equation (29) therefore makes both selected quadratic traces integral over $R$, regardless of $q_S(v)$. This proves the boundary replacement in the result.

No universal selected-ground divisibility is inferred for $n=1$ solely from $t=3n$. The exact condition $k\ge3$ remains sufficient there.

## Concrete multiplicity range

The [local fixed-trace theorem](order-nine-fixed-trace.md) gives an $S$ satisfying (3) whenever $r\ne s$. If $s>r$, it gives one with $S|_{V_1}=0$, where $V_1=K\otimes\mathbb Q$, and with ordinary trace two or eight. It is obtained by symmetrizing an integral commuting idempotent and approximating within the rational affine space of the required trace constraints. Thus it also has $Sh=0$.

Put $u=s-r>0$, and let $d_0$ be the number of unit Smith factors of a Gram matrix of $K$. Since its discriminant exponent divides nine,

\[
a=r-d_0+b.
\]

Writing $D=3^e$, equations (1)–(2) give the exact identity

\[
\boxed{2e=s+t-a=u+k+d_0.}
\tag{30}
\]

The rank equation gives $u\equiv0\pmod3$, so $u\ge3$.

If $k\ge3$, (30) implies $e\ge3$. The fixed-space-annihilating $S$ has $q_S(v)=0$, so the first row of the quadratic criterion applies and proves (6).

If $k\le2$, then $u>k$. We next prove that the companion's indecomposable classification supplies a commuting integral idempotent supported only on $V_3$. After symmetrization and rational approximation, it gives an $S$ satisfying (3) with

\[
S|_{V_1}=S|_{V_9}=0,\qquad \operatorname{Tr}S=2.
\tag{31}
\]

Let $N_9=1+\nu+\cdots+\nu^8$. Since $\pi_KL=K^*$,

\[
N_9L=9K^*\subset K.
\tag{32}
\]

Primitivity makes $K/3K$ inject into $L/3L$. In a Smith basis for $K$, multiplication of its inverse Gram matrix by nine gives elementary factors nine on the $d_0$ unit positions, three on the order-three discriminant positions, and one on its $b$ order-nine positions. Reducing (32) modulo three therefore gives

\[
\boxed{b=\operatorname{rank}_{\mathbb F_3}(N_9:L/3L\to L/3L).}
\tag{33}
\]

In characteristic three, $N_9=(\nu-1)^8$ and $(\nu-1)^9=0$. Hence $b$ counts the Jordan blocks of length nine and is additive on an integral local direct-sum decomposition.

For each of the thirteen indecomposable types listed in the companion, $t_i$ is zero or one. If $t_i=0$, its rank is at most three, so $b_i=0$. If $t_i=1$, its rank is between six and ten, so it has at most one Jordan block of length nine, and $b_i\le1$. Thus every local indecomposable contributes $k_i=t_i-b_i\ge0$.

Only the pure profile $(0,1,0)$ and the mixed profile $(0,1,1)$ have $s_i>r_i$. Let their multiplicities be $p$ and $q$. Then $u\le p+q$. Every mixed profile has rank eight, so $b_i=0$ and $k_i=1$; hence $q\le k$. Consequently

\[
p\ge u-k>0.
\tag{34}
\]

Projection onto one pure $O_3$ summand gives the desired idempotent. The rational cyclotomic spaces are orthogonal, so taking its adjoint and symmetrizing preserves vanishing on $V_1$ and $V_9$. The rational affine approximation from the companion preserves these linear conditions and trace two. This proves (31). The thirteen-type classification is the only external module input to this refinement.

Equation (30) now gives $2e\ge u\ge3$. As $e$ is an integer, $e\ge2$ and $D\ge9$. The third row of the criterion applies to (31). This proves (6) in the small-$k$ case and completes the theorem for every $s>r$.

For (7), use the unit-trace $S$ supplied whenever $r\ne s$. The primitive cutoff holds by assumption. If $t>3n$, the cube spaces vanish too. At $t=3n$, the primitive cutoff inequality is equivalent to $r<2n$, and $b\le r$ gives

\[
k=3n-b\ge3n-r>n.
\]

For $n\ge2$, this implies $k\ge3$. If $n=1$, $r$ is even and $r<2$, so $r=0$ and $k=t=3$. At this boundary the selected ground dimension is divisible by three, while its quadratic ground scalar remains (18). Neither $Sh=0$ nor a uniform cyclotomic relative trace is needed. This proves (7). In particular, the previously useful cone $s>r$, $t\ge3n$ is contained in (6): the rank equation gives $2t\ge r+2s$, and then $6s+2t-9r\ge8(s-r)>0$.

Finally suppose $r>s$ and $D=3^e\ge81$. If $d_0>2$, then $r>\ell(K^*/K)+2$, so the [fixed-current theorem](order-nine-fixed-kernel.md#general-current-criterion) already gives $24\mid\dim W_n$ for every allowed shift. That theorem retains the actual cyclic shift kernel of index dividing nine. If $d_0\le2$, put $w=r-s$. The rank equation gives $w\in3\mathbb Z_{>0}$, and (30) becomes

\[
k=2e+w-d_0\ge8+3-2=9.
\]

Since $r\ne s$, the local theorem supplies an $S$ satisfying (3), and the arbitrary-shift second row of the criterion applies. Hence

\[
\boxed{r>s,\quad D\ge81\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{35}
\]

More generally, suppose $r\ge s$, $D\ge27$, and an $S$ satisfying (3) can be chosen to annihilate $V_1$. If $d_0>2$, the fixed-current theorem applies. Otherwise $k=2e+(r-s)-d_0\ge6-2=4$, and the first row applies because $Sh=0$.

This gives an explicit equal-multiplicity consequence. If $r=s$ and the local commuting trace ideal is $\mathbb Z_3$, the companion's classification gives at least one indecomposable summand of rank prime to three. All such types have $r_i-s_i=1$ or $-1$, while every other type has $r_i-s_i=0$. The total difference is zero, so a negative-difference summand must occur. It has profile $(0,1,0)$ or $(0,1,1)$ and therefore supplies the required fixed-space-annihilating $S$. Consequently

\[
\boxed{r=s,\quad D\ge27,\quad\mathcal T(L\otimes\mathbb Z_3)=\mathbb Z_3
\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{36}
\]

Here $\mathcal T$ is the commuting trace ideal defined in the companion. The same condition can be checked from an actual local indecomposable decomposition; it is not inferred from $r=s$ alone.

## Boundary and review

The note proves a conditional quadratic theorem, all-grade control of the canonically selected cube traces, the exact fixed-defect formula $k=t-b$, the full $s>r$ theorem (6), the cutoff range (7), and the large-defect consequences (35)–(36). It does not prove that every residual action has a three-unit integral commuting trace. The companion local note records actual permutation actions for which every integral commuting endomorphism has trace divisible by three.

The source passages for the shifted momentum construction, the finite defect representation, its symplectic quotient, and centralizer covariance were inspected. The reviewer `/root/literature/normal_form_check/rank120_review` passed the entire assembled proof, then explicitly passed the strengthened all-$s>r$ argument and the final consequences (35)–(36). Its two focused reviewers independently passed the assembled Heisenberg and integral-trace arguments. The reviewer `/root/literature/normal_form_check/adjoint_source` independently passed the full proof through the all-$s>r$ strengthening, including the source scope, exact gluing identity, shift phases, all-grade canonical selection, and the small-$k$ refinement. The reviewer `/root/literature/normal_form_check/triple_leech_review` separately passed the cyclotomic untwisted-kernel argument and the rational descent of the total trace.

The integration reviewer `/root/literature/integration_framed_check` and the supervising `/root/literature` agent independently passed the entire latest proof, including both final large-defect consequences. The outside reviewer `/root/trace_review` also passed the complete proof, supported by separate local-classification and sector audits. Its source-description correction concerning the companion's explicit nonunit-trace examples was applied. Final mathematical review status: **PASS**. The note is frozen for integration; the remaining order-nine cases and the universal research problem are not declared solved.
