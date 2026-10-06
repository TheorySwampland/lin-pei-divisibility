# Dihedral fermion sigma comparison

For every positive integer $n$, the order-eight dihedral action on $48n$ real fermions gives actual strongly rational holomorphic quotient orbifolds $\mathcal W$ of $V_{D_{24n}^+}$ and a global String class with

\[
\boxed{
Z_{\mathcal W}=\frac{Z_{V_{L_{3n}}}+2Z_{V_{P_n}}-Z_{V_{D_{24n}^+}}}{2},
\qquad
\phi_2(\tau_{D_8}e_\sigma)=\Delta^{-2n}Z_{\mathcal W}.}
\tag{1}
\]

Here $L_{3n}$ is the lattice of [the proved quartic construction](quartic-fermion-sigma-comparison.md). Put $m=12n$ and use $0,v,s,c$ for the usual four discriminant labels of $D_m$, with $v=e_1+D_m$, $s=(1/2)^m+D_m$, and $c=s+v$. The reflection lattice is

\[
P_n=
\begin{cases}
\displaystyle\bigcup_{(a,b)\in\{(0,0),(s,s),(c,v),(v,c)\}}
(a,b)+(D_m\perp D_m),& n\text{ odd},\\
D_m^+\perp D_m^+,& n\text{ even}.
\end{cases}
\tag{2}
\]

Both good Spin choices and both coherent discrete-torsion choices give (1). The String equivalence class that matches the two binary restrictions is unique for each good Spin lift. In particular,

\[
12\mid\dim\mathcal W_n.
\tag{3}
\]

At $n=1$, $Z_{\mathcal W}=j-444$ and $\dim\mathcal W_1=300$; in particular, divisor $24$ does not hold throughout this family. No assertion about an Ising frame of $\mathcal W$, or an isomorphism between its two discrete-torsion extensions, is needed.

## Actual Spin action and integral obstruction

Write

\[
G=D_8=\langle r,s:r^4=s^2=1,\ srs=r^{-1}\rangle,
\qquad t=r^2,\qquad N=24n.
\]

Let $G$ act on $N$ copies of its defining real plane $R$, with $r$ rotation by $\pi/2$ and $s$ reflection. The real rank is $2N=48n$. The complexification $U=R\otimes\mathbb C$ has determinant the reflection character, so $U^{\oplus12n}$ has determinant one. Its complex orientation agrees with the prescribed real orientation: each complexified plane contributes one orientation reversal on its two real copies, and there are $12n$ pairs. The special-unitary lift is therefore an actual Spin lift of the requested action. It sends $t$ to the positive volume, since the usual half-turn correction is $(-1)^{N/2}=(-1)^{12n}=1$.

Its integral String obstruction vanishes globally. Let $\alpha(r)=-1,\alpha(s)=1$ and $\beta(r)=1,\beta(s)=-1$, and set $x=c_1(\alpha)$, $y=c_1(\beta)=c_1(U)$. The actual representation identities

\[
U\otimes\alpha\cong U,
\qquad \psi^2U=1+\alpha-\beta+\alpha\beta
\]

give $x^2+xy=0$ and $4c_2(U)=c_2(\psi^2U)=x^2+xy=0$. Consequently

\[
c_2(U^{\oplus12n})
=12n\,c_2(U)+\binom{12n}{2}y^2=0,
\qquad\lambda=-c_2=0.
\tag{4}
\]

The binomial coefficient is even. This is a calculation of the particular integral class, not an inference from cyclic restrictions.

All four Spin lifts are obtained by the characters $\chi:G\to C_2$, with independent values $\varepsilon=\chi(r)$ and $\delta=\chi(s)$. They kill $t$, and hence all preserve positive parity. They also preserve $\lambda$ by the established central-Spin-character identity: the restriction of $\lambda$ to the central kernel $C_2$ is zero, and there is no mixed degree-four class on $B\operatorname{Spin}\times BC_2$.

Positive parity bosonization is $V=V_{D_N^+}$. The volume acts trivially on its positive spinor extension, while the other central Spin scalar acts as the quantum involution $\tau$. Each lift thus induces an actual faithful action of $A=G/\langle t\rangle=C_2^2$. In a complex eigenbasis for $r$, the matrices on each pair are

\[
r=\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad s=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad rs=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\tag{5}
\]

The quotient generators are $g=\tau^\varepsilon r_0$, $h=\tau^\delta s_0$, and $k=gh=\tau^{\varepsilon+\delta}(rs)_0$. Their Spin commutators are the killed parity element, so these are commuting involutions on the full VOA.

## Cyclic quotient and actual extension

The canonical rotation restricts to $s_0$ of the quartic theorem; the opposite-angle complex chart differs from its all-positive chart by the even number $12n$ of reversals and the trivial correction $(-1)^{6n}$. Its actual twisted minimum and cyclic type are

\[
\rho_g=\frac{3n+\varepsilon}{4},
\qquad\operatorname{type}(g)=n+\varepsilon\pmod2.
\]

Thus the good rotation requires $\varepsilon=n\bmod2$, and its actual cyclic orbifold is $V_{L_{3n}}$.

For either reflection, diagonalizing (5) gives the actual inner shift $b=(0,1/2)^m$, with either quantum correction $b+e_1$. The determinant-one path correction is $(-1)^{m/2}=(-1)^{6n}=1$. In either shifted lattice every vector has exactly $m$ half-integral coordinates; the minimum squared norm is $m/4$. It is attained in both required lattice parity classes by reversing one half-integral coordinate without changing its norm. Therefore

\[
\rho_h=\rho_k=\frac m8=\frac{3n}{2},
\qquad\operatorname{type}(h)=\operatorname{type}(k)=0.
\tag{6}
\]

These are minima in the actual Li twisted modules. The conventions $L+b$ and $L-b$ describe the same involution twist, since $2b\in L$; the same assertion holds with an integer quantum correction.

The reflection lattice (2) follows at the VOA level. In its eigenbasis put $B=D_m\perp D_m$ and $a_s=(s,0)$. The original lattice has glue $00,vv,ss,cc$ over $B$. The fixed sublattice has glue $00,ss$, and the other eigencoset has glue $vv,cc$. Since $a_s^2/2=3n/2$, the integral twisted part is $a_s+L_{n\bmod2}$. Adding it to the fixed lattice gives $00,ss,s0,0s$ for even $n$, and $00,ss,cv,vc$ for odd $n$. The glue is isotropic and has order four in the determinant-sixteen lattice $B$, so (2) is positive definite, even, and unimodular. The Li lattice modules and their integral extension products identify the actual cyclic orbifold with $V_{P_n}$. The other quantum sign exchanges $s,c$ in both factors and gives an isometric lattice.

The three cyclic types detect the full anomaly: restriction sends a coefficient triple $(a,b,c)$ in the basis $u^2,uv,v^2$ of $H^4(BA;\mathbb Z)$ to the three line values $(a,c,a+b+c)$. In the coordinates dual to $g,h$, the anomaly is $(n+\varepsilon)(u^2+uv)$. Thus exactly the two choices $\varepsilon=n\bmod2$, with either $\delta$, have zero full quotient anomaly.

Fix either good lift and a coherent trivialization. The actual-extension argument of [the quaternion theorem](quaternion-fermion-sigma-comparison.md#full-bosonic-anomaly-and-actual-extension) applies with every hypothesis checked here. The seed lattice VOA is strongly rational and holomorphic, and $A$ is solvable. Its fixed VOA $V^A$ is strongly rational by [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5). Its module category is the untwisted double with sixteen invertible simples, each occurring in the corresponding actual twisted module, by [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1). Every nonvacuum simple has positive conformal weight: the untwisted nonvacuum summands have weight at least one, while the minima above are at least $1$ and $3/2$. The proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) therefore identifies self-braiding with the actual conformal twist. The magnetic subgroup $\{(a,1):a\in A\}$ is isotropic and equals its orthogonal complement. Theorem 4.2 constructs the actual strongly rational holomorphic extension

\[
\mathcal W\big|_{V^A}=\bigoplus_{a\in A}M_{(a,1)}.
\tag{7}
\]

This proves existence before computing a character average. Each coherent discrete-torsion choice gives such an extension.

## Omitted holonomy trace

For any one of the three twisted elements in (5), either other matrix swaps its two eigenlines in every pair. Quantum signs do not change this Cartan action. Let $w$ be this swap. The actual twisted momenta are $p=\lambda+a+\varepsilon e_1$ for the rotation, with $a=(1/4,-1/4)^m$, or $p=\lambda+b+\gamma e_1$ for a reflection. Every $\lambda\in D_N^+$ has integral differences within each coordinate pair. The differences of the coordinates of $p$ are instead half-integral in both cases. Thus no momentum satisfies $wp=p$.

An actual intertwiner implementing the insertion exists by uniqueness of the twisted module. Covariance of Heisenberg zero modes forces it to send the charge block $\mathcal F_p$ to $\mathcal F_{wp}$. At every finite conformal grade all its charge blocks are off diagonal, so its trace is zero, independently of every scalar normalization. The [explicit physical gate](../msg/fusion-dihedral-physical-orbifold-gate-2026-10-06.md#actual-mixed-sector-operator) also constructs this intertwiner with its lattice cocycle and scalar square. Hence all six ordered pairs of distinct nonidentity elements of $A$ have zero actual twisted trace. These are precisely the quotient pairs whose dihedral lifts do not commute.

The coherent operators supplied by (7) restrict to the canonical cyclic normalization: on $M_{(a,\chi)}$, both self-insertion and $e^{2\pi iL_0}$ act by $\chi(a)$. The cyclic invariant part is consequently the integral twisted part used above. The normalized physical average has denominator four. Its ten surviving pairs form the union of the three cyclic squares, with the identity pair counted three times, giving

\[
Z_{\mathcal W}=\frac{Z_{V_{L_{3n}}}+2Z_{V_{P_n}}-Z_V}{2}.
\tag{8}
\]

The two coherent discrete-torsion systems differ only on the six zero traces, so they have the same character.

## One global String normalization

The two binary subgroups upstairs are $K_s=\langle t,s\rangle$ and $K_{rs}=\langle t,rs\rangle$. Their local matching String choices cannot be selected independently. The exact restriction map is

\[
H^3(BD_8;\mathbb Z)=C_2\longrightarrow H^3(BK_s;\mathbb Z)\oplus H^3(BK_{rs};\mathbb Z)=C_2^2,
\qquad c\longmapsto(c,c).
\tag{9}
\]

For example, the dihedral central cover gives the cocycle

\[
\beta_0(r^as^b,r^cs^d)=(-1)^{\lfloor(a+(-1)^bc)/4\rfloor},
\quad0\le a,c<4,\quad b,d\in\{0,1\}.
\]

Its torus factor is minus one at both $(t,s)$ and $(t,rs)$. The split-extension spectral sequence bounds $H^3(BD_8;\mathbb Z)$ by two elements, while this nontrivial restriction attains the bound. Thus (9) is exact. It leaves an affine compatibility question: the two absolute local vacuum signs must first be equal.

To prove that equality, embed the good Spin action in an auxiliary group

\[
\Gamma=D_{16}=\langle u,s:u^8=s^2=1,\ sus=u^{-1}\rangle,
\qquad r=u^2.
\]

Put $d=n\bmod2$. On the $N$ oriented real planes, let $u$ have rotation weights $a_j=1$, except for one weight $5$ if $d=1$, relative to angle $\pi/4$. Let $s$ retain its reflection on every plane. With Clifford squares $e_j^2=f_j^2=-1$, take

\[
\widehat u=\prod_{j=1}^N\exp(a_j\pi e_jf_j/8),
\qquad\widehat s=\pm f_1\cdots f_N.
\tag{10}
\]

Then $\widehat u^8=1$, $\widehat s^2=1$, and $\widehat s\widehat u\widehat s^{-1}=\widehat u^{-1}$. The exceptional weight changes $\widehat u^2$ by $-1$, exactly selecting the good rotation Spin branch. The sign of $\widehat s$ matches either good reflection choice, and $\widehat u^4$ is positive parity. Thus (10) is an actual Spin extension of the chosen $D_8$ lift.

Its integral String obstruction is zero. Restriction is an isomorphism

\[
H^4(B\Gamma;\mathbb Z)\longrightarrow
H^4(BC_8;\mathbb Z)\oplus H^4(B\langle s\rangle;\mathbb Z)\oplus H^4(B\langle us\rangle;\mathbb Z)
\cong\mathbb Z/8\oplus C_2^2.
\tag{11}
\]

Indeed, the three total-degree-four terms of the split-extension spectral sequence have orders $8,2,2$, bounding the source by $32$. The first Pontryagin class of the ordinary real plane, the square of the determinant-character Chern class, and the square of the rotation-sign Chern class restrict as $(z^2,0,0)$, $(0,v^2,v^2)$, and $(0,0,v^2)$. These generate a target of order $32$, proving (11) including all integral torsion. For (10), the rotation restriction is

\[
\lambda|_{BC_8}=\frac12\sum_j a_j^2z^2=12(n+d)z^2=0\pmod8.
\]

Each reflection has $24n$ negative real lines. Its special-unitary pairing has $12n$ complex sign lines and second Chern class $\binom{12n}{2}v^2=0$. Central Spin-character invariance gives the same value for the actual lift. All three restrictions vanish, so (11) proves global vanishing. The weight-five modification is essential when $n$ is odd.

Choose one String class on this auxiliary representation and restrict it to $D_8$, obtaining $\ell_0$. Its actual sigma Euler character is invariant under simultaneous conjugation. Since $u$ centralizes $t=u^4$ and sends $s$ to $rs$, it satisfies

\[
E_{\ell_0}(t,s)=E_{\ell_0}(t,rs).
\tag{12}
\]

At both pairs the joint real multiplicities are $m_{10}=m_{11}=24n$, with no fixed summand. Their common nonzero derivative-normalized theta factor is

\[
\mathcal M=\left(\frac{\theta_2}{\eta^3}\right)^{12n}
\left(\frac{\theta_3}{\eta^3}\right)^{12n}.
\]

The frozen [binary comparison](framed-sigma-comparison.md#one-global-reference-section) writes each Euler value as $(-1)^{P_{\ell_0}(t,h)}\mathcal M$. Thus (12) proves equality of the two absolute vacuum bits. There is no fixed-suspension frame correction at these pairs.

For a rank-two binary group $K=\langle t,h\rangle$, exactly one local String equivalence class has $P(t,h)=0$. This is the vacuum normalization of the frozen comparison. Once imposed, the remaining alternating correction has $t$ in its radical and therefore vanishes in rank two. It consequently gives the character of the specified actual framed extension, rather than merely some extension.

The needed reflection targets have precisely this binary structure code. In each real fermion block of length $24n$, the $D_m$ sectors $0,v$ have zero $1/16$ support and $s,c$ have full-block support. The four glue labels in (2) therefore yield all four words of $K_h$, for either parity of $n$. This code is triply even and contains the all-one word; the original fixed fermion algebra is $V_{D_m}\otimes V_{D_m}$. Thus the local framed theorem applies to the same representation and the actual lattice orbifold already constructed.

If the common bit in (12) is one, change $\ell_0$ once by $[\beta_0]$; otherwise leave it unchanged. Equation (9) flips both bits together. The resulting one global String class $\ell$ therefore gives both required binary comparisons simultaneously. It is unique as an equivalence class for the fixed good Spin lift. The rotation restriction remains its good quartic class, since $H^3(BC_4;\mathbb Z)=0$. The auxiliary overgroup in (10) is used only to supply this spectral reference; no auxiliary physical orbifold is assumed.

## Spectral trace and divisibility

The commuting-pair set of $D_8$ is the union of the squares of $\langle r\rangle$, $K_s$, and $K_{rs}$, each of order four. Their common pairwise intersection is the four pairs of $\langle t\rangle^2$, so the union has $3\cdot16-2\cdot4=40$ elements. Every pair is visible to height-two characters, since $D_8$ is a two-group. At the level of normalized spectral character sums,

\[
\tau_{D_8}e_\sigma=\frac12\left(
\tau_{\langle r\rangle}e_\sigma+
\tau_{K_s}e_\sigma+
\tau_{K_{rs}}e_\sigma-
\tau_{\langle t\rangle}e_\sigma\right).
\tag{13}
\]

All four restrictions now come from the same global Spin/String datum. The frozen quartic, framed, and parity comparisons turn the right side into $\eta^{-48n}(Z_{V_{L_{3n}}}+2Z_{V_{P_n}}-Z_V)/2$. Combining with (8) and $\eta^{-48n}=\Delta^{-2n}$ proves (1). Equation (13) does not assert division by two inside integral homotopy; the Borel class and its finite-group trace supply integrality separately.

All three lattice characters in (8) have critical coefficient divisible by $24$. Their stated integer combination divided by two therefore has critical coefficient divisible by $12$, proving (3) and hence Lin–Pei throughout this family. At $n=1$, $P_1$ has root system $D_{12}\perp D_{12}$ and current dimension $552$. The other lattice dimensions are $624$ and $1128$, so (8) gives $300$ and $Z_{\mathcal W}=j-444$.

## Review

The global compatibility proof has completed independent full-file reviews in [the topological audit](../msg/modular-dihedral-string-compatibility-audit-2026-10-06.md), [the constructive companion](../msg/modular-dihedral-global-string-construction-2026-10-06.md), and [the restriction audit](../msg/dihedral-global-string-restriction-audit-2026-10-06.md). The [actual physical gate](../msg/fusion-dihedral-physical-orbifold-gate-2026-10-06.md) also passed both independent whole-file reviews. The author read this entire assembled note and passed it. Both independent final assembled-file gates passed: [the topological readback](../msg/modular-dihedral-string-compatibility-audit-2026-10-06.md#canonical-theorem-readback) and [the physical and structure-code review](../msg/fusion-review-dihedral-canonical-2026-10-06.md). The research lead read the complete saved theorem and passed [the final review](../msg/root-dihedral-comparison-review-2026-10-06.md). The earlier framed, quartic, and quaternion proofs remain frozen.
