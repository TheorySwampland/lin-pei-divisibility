# The sigma comparison for a framed VOA

Status: proved and independently reviewed, including complete saved-file review and a separate review of the real Thom construction and its finite frame transition. This note closes the reference comparison left open in [the height-two construction](tmf-k2-character-obstruction.md). It proves Lin–Pei divisibility for every strongly rational holomorphic **framed** VOA of central charge $24n$. It makes no claim that an arbitrary VOA in the fixed problem is framed.

## Statement

Let $D\subset\mathbb F_2^r$ be triply even, contain the all-one word $t$, and satisfy $16\mid r$. Order its real coordinate-sign representation $\rho_D$. For each actual holomorphic framed extension with structure codes $(D^\perp,D)$, there is a String structure $\ell$ on $\rho_D$ whose sigma Euler character has that extension's actual signs on every contributing holonomy pair. The zero terms also agree.

In particular, let $V$ be any strongly rational holomorphic framed VOA of central charge $24n$, so that $r=48n$. Put $R=L_{K(2)}\mathrm{TMF}$ at the prime $2$. For an appropriate $\ell$, the actual Borel sigma Euler class and the normalized finite-group trace give

\[
x_\ell\in\pi_{-48n}R,
\qquad
\boxed{\phi_2(x_\ell)=\Delta^{-2n}Z_V.}
\tag{1}
\]

Consequently, with $A_n=2^{\max(0,2-v_2(n))}$,

\[
\boxed{3A_n\mid\dim V_n.}
\tag{2}
\]

This implies the fixed Lin–Pei divisor $24/\gcd(24,2n)$ for the entire framed subclass. No bound on $\dim D$ or on the fourfold intersection tensor is imposed.

## Fixed geometric input

The [height-two construction](tmf-k2-character-obstruction.md#string-lift) proves that $\rho_D$ admits Spin and String structures. Fix a Spin splitting carrying $t$ to the positive Clifford volume element of the ordered real coordinates, and initially choose any String structure $\ell$ on that Spin bundle. The volume normalization is available because $16\mid r$; twisting a splitting by a character nonzero on $t$ exchanges its two possible lifts.

The [matched complex restriction theorem](sigma-overlap-complex-restriction.md) proves that for every $K\le D$ containing $t$ and of rank at most four, the restriction of these **same fixed** data admits a complex description. Equal real characters can be paired into complex sign lines, the complex representation is special unitary, its induced Spin splitting is the prescribed restriction, and a $BU\langle6\rangle$ lift realifies to $\ell|_{BK}$. The complex structures on different $K$ need not coincide.

The [complex comparison](complex-sigma-clifford-comparison.md) computes the spectral sigma Thom class in such a description. Briefly, if $W$ is the paired complex representation, of dimension $N=r/2$, then $W-N$ belongs to the third power of the augmentation ideal of $R(K)$. Choose a decomposition into integral multiples of

\[
(1-\alpha)(1-\beta)(1-\gamma).
\]

The canonical cubical sections of the ideal $J=\mathcal I_C(0)$ give the Thom section for the resulting specified complex lift. If that lift differs from the required one, include its $H^3(BK;\mathbb Z)$ torsion correction. Thus the calculation is for the required lift, rather than an independently reset local reference. The spectral recipe follows [Ando–Hopkins–Strickland, §2.4.5, Corollary 2.52, and Theorem 2.59](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/musix2.pdf#page=23). Negative cube coefficients invert only nowhere-zero sections of invertible lines.

In the half-period convention $z_\alpha=(\alpha(g)+\alpha(h)\tau)/2$, write the resulting phase as $k_K(g,h)\in\mathbb F_2$. The complex calculation, including the chosen torsion correction, proves

\[
\begin{aligned}
k_K(g,h+h')+k_K(g,h)+k_K(g,h')&=M_K(g,h,h'),\\
k_K(g+g',h)&=k_K(g,h)+k_K(g',h),\\
k_K(g,g)&=Q(g),\\
k_K(g,h)+k_K(h,g)&=Q(g+h)+Q(g)+Q(h),
\end{aligned}
\tag{3}
\]

where $M_K(x,y,z)=\sum_pq_pp(x)p(y)p(z)$ for complex multiplicities $q_p$, and $Q(g)=|g|/8\pmod2$. Here $M_K$ is alternating and $M_K(t,x,y)=0$. In particular,

\[
\lambda_K(u)=k_K(t,u)=k_K(u,t)
\]

is linear, vanishes at $t$, and

\[
k_K(t+\beta,t+u)
=k_K(\beta,u)+\lambda_K(\beta)+\lambda_K(u).
\tag{4}
\]

The following construction makes these local formulas values of one global function, including where the full Euler class is zero.

## Partial Thom character

Use the sigma Thom class $U_\sigma(\rho_D,\ell)$, and map it to Morava $E$ theory for character evaluation. For $(g,h)\in D^2$, put $H=\langle g,h\rangle$ and split the underlying coordinate representation as

\[
\rho_D|_H=F\oplus N_H,
\qquad F=(\rho_D)^H,
\qquad f=\dim_{\mathbb R}F.
\]

The original ordered real coordinates frame $F$. The inclusion $v\mapsto(v,0)$ gives a genuine based Thom-space map, and its fixed frame gives a suspension identification:

\[
i:BH^F\longrightarrow BH^{F\oplus N_H},
\qquad
j_F:\Sigma^fBH_+\xrightarrow{\cong}BH^F.
\]

Define

\[
a_{g,h}=\operatorname{susp}^{-f}j_F^*i^*
 U_\sigma(\rho_D|_H,\ell|_{BH})\in E^{r-f}(BH),
\qquad
\Phi_{g,h}=\Xi_{g,h}(a_{g,h}).
\tag{5}
\]

If $L$ is the localized HKR coefficient ring, then $\Phi_{g,h}$ lies in $E^{r-f}(\mathrm{pt})\otimes_{E^0}L$. In the elliptic description this is the graded line $\omega^{-(N-f/2)}$. In particular, the real suspension removes $f$ degrees. When $F=0$, (5) is the full Euler evaluation. When $H=0$, it is the framed suspension unit.

This construction restricts naturally: computing first on a subgroup $K$ containing $H$ and then at the pair gives the same $F,N_H,i,j_F$, and the restriction of the same Thom class. No complex structure enters its definition.

Every $\Phi_{g,h}$ is nonzero. To see this, use a matched complex description on $\langle t,g,h\rangle$. Its spectral Thom class is a nowhere-zero section of the relevant tensor product of ideal lines. The partial section in (5) applies the ideal inclusions $J_p\to\mathcal O$ only at the nonzero two-torsion points corresponding to $N_H$; those inclusions are isomorphisms. For each plane in $F$ it retains $J_0=\omega$, then uses the framed suspension. Thus the result is a generator of its graded character line. This argument inverts no zero Euler factor and uses no division of scalar zero values.

## Local normalization

For pair holonomies $ab\in\mathbb F_2^2$, let $m_{ab}$ be their real multiplicities and put $q_{ab}=m_{ab}/2$. Every $m_{ab}$ is divisible by four, including for dependent pairs. Indeed,

\[
m_{11}=\frac{|g|+|h|-|g+h|}{2}\in4\mathbb Z,
\]

and the other multiplicities follow by subtraction from $|g|$, $|h|$, and $r$. Thus each $q_{ab}$ is even, $f=2q_{00}$, and $8\mid N$.

The invariant differential fixes the derivative-normalized Spin factor. For $y=e^{2\pi iz}$ it is

\[
f_\sigma(z)=(y^{1/2}-y^{-1/2})
\prod_{m>0}\frac{(1-q^my)(1-q^my^{-1})}{(1-q^m)^2}
=i\frac{\theta_1(z)}{\eta^3}.
\tag{6}
\]

Its linear term is $2\pi iz$, so its derivative frame is the suspension unit in that coordinate. See [AHS, §2.7, printed p.626](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/musix2.pdf#page=32) for the rigid section with its invariant differential and [Berwick-Evans–Tripathy, equation (54)](https://arxiv.org/html/1908.02868#S6.SS2) for this product normalization.

Use the standard theta product in the same graded differential line,

\[
\mathcal M_{g,h}
=\left(\frac{\theta_2}{\eta^3}\right)^{q_{10}}
 \left(\frac{\theta_4}{\eta^3}\right)^{q_{01}}
 \left(\frac{\theta_3}{\eta^3}\right)^{q_{11}}.
\tag{7}
\]

The fixed block contributes the derivative frame, equal to one. These expressions can be written on the common theta and differential cover; the spectral class and its map (5) have already been defined. The local algebraic cubical calculation, expressed in theta frames, identifies their ratio. It does not promote an unrelated analytic Euler expression to a spectral class.

In a matched complex description, the cubical exponential cancels the half-period exponential exactly as in the complex comparison. The $i$ constants from (6) and from $\theta_1(\tau/2)$ have product

\[
i^{N-q_{00}}i^{q_{01}}=1.
\tag{8}
\]

Indeed, $q_{00}+q_{01}=|t+g|/2$ is divisible by four and $q_{01}$ is even. The local sign in the induced complex frame is therefore exactly $(-1)^{k_K(g,h)}$, also when $q_{00}>0$.

Keeping the first factor in (8) is essential. For example, if $N=8$ and all four $q_{ab}$ equal two, each factor in (8) is $-1$. Omitting the first would incorrectly require an added $|\beta u|/4$ term. **There is no such additional term with the derivative normalization (6).** A common reversal of the invariant differential has no effect, since $N-q_{00}$ is even.

The quotient of (5) by (7), in the original fixed frame, is consequently a sign. Define its exponent $P_\ell(g,h)$ and set

\[
T_\beta(u)=P_\ell(t+\beta,t+u).
\tag{9}
\]

## Real frame transition

For a local complex description on $K$, let $\pi(i)$ be the new position of old coordinate $i$ after pairing equal characters, and define

\[
q_\pi(z)=\sum_{\substack{i<j\\\pi(i)>\pi(j)}}z_i z_j\pmod2.
\]

The pairing permutation can be chosen even by exchanging the two entries of one equal-character plane if necessary. Then the plane reversals used to match the prescribed Spin splitting can be chosen in even number, as in the matched restriction theorem. Record each reversal once relative to this oriented pairing, and let $\gamma$ select one original coordinate in each reversed plane.

At $(g,h)=(t+\beta,t+u)$, the fixed real subspace has support $\beta u$. The determinant of the permutation on that subspace is $(-1)^{q_\pi(\beta u)}$. A reversed plane changes its fixed suspension orientation precisely when its character $p$ satisfies $p(\beta)p(u)=1$. Its total contribution is

\[
\eta_\gamma(\beta,u)=\gamma\cdot(\beta u).
\]

A constant real frame transformation acts on the suspension sphere by its determinant sign, so it introduces no further cohomological unit. The normal zero section is the natural map of the same Thom spaces; its orientation is not changed or counted independently. The exact local expression for (9) is therefore

\[
\boxed{T_\beta(u)
=k_K(t+\beta,t+u)+q_\pi(\beta u)+\eta_\gamma(\beta,u).}
\tag{10}
\]

Different matched complex descriptions compute the same (5), so (10) agrees on overlaps. This is the required compatibility at vanishing full Euler values.

Write $E(a,b)=\sum_{i>j}a_i b_j$ in the original coordinate order, and write $E_{\mathrm{pair}}$ for the paired order. The determinant polynomial satisfies

\[
q_\pi(a+b)+q_\pi(a)+q_\pi(b)
=E(a,b)+E_{\mathrm{pair}}(a,b).
\tag{11}
\]

The plane-reversal term is symmetric bilinear and satisfies $\eta_\gamma(v,t+v)=0$. It vanishes on disjoint pairs. These facts account for every frame correction used below.

## One global reference section

The vacuum row $\lambda(u)=T_0(u)$ has no fixed block, so both frame corrections in (10) vanish. On $\langle t,u,v\rangle$, equations (3)–(4) prove that this single global function is linear and that $\lambda(t)=0$.

Choose one alternating bilinear form $A$ on $D$ with $A(t,u)=\lambda(u)$. Such a form exists by extending $t$ to a basis. Every such alternating form is the sign bicharacter of an $H^3(BD;\mathbb Z)$ torsion class. Change the global String structure by this class once.

This change acts on the Thom class itself. The proof of [Ando–French, Theorem 9.1, PDF p.16](https://arxiv.org/pdf/math/0308068#page=16) gives the Thom-class identity $U_{\ell+\delta}=U_\ell\pi^*\delta^*w$ before Euler pullback and identifies its character with discrete torsion. Therefore every partial pullback (5) changes by $(-1)^{A(g,h)}$, including the pairs where the full Euler value is zero. The fixed-bundle realification comparison identifies the same formula for the String lift; its degree-minus-one effect does not change these two-torsion signs.

For the new global structure, each matched local description has $k_K(t,x)=k_K(x,t)=0$. Equation (4) becomes $k_K(t+\beta,t+u)=k_K(\beta,u)$. Hence (10), together with (3) and (11), gives the complete Clifford laws

\[
\begin{aligned}
T_\beta(0)&=0,& T_0(u)&=0,\\
T_\beta(u+v)+T_\beta(u)+T_\beta(v)
 &=E(\beta u,\beta v),\\
T_{\beta+\delta}(u)+T_\beta(u)+T_\delta(u)
 &=E(\beta u,\delta u)+\frac{|\beta\delta u|}{2},\\
\frac{|\beta|}{8}+T_\beta(t+\beta)&=0.
\end{aligned}
\tag{12}
\]

Here is why these are global identities despite the local complex descriptions. For the row polarization use $K=\langle t,\beta,u,v\rangle$. In paired coordinates, the first identity of (3) has right side $E_{\mathrm{pair}}(\beta u,\beta v)$; (11) changes it to the required $E$. For fusion use $K=\langle t,\beta,\delta,u\rangle$. The complex phase is linear in its first input, and

\[
E_{\mathrm{pair}}(\beta u,\delta u)=|\beta\delta u|/2\pmod2.
\]

Equation (11) gives exactly the displayed fusion correction. The bilinear $\eta_\gamma$ changes neither law. Both subgroups have rank at most four. Finally, at $u=t+\beta$ both frame terms vanish, and (3) gives the integral-weight identity. The zero row and zero argument follow from the normalized $t$ rows. All these calculations evaluate the globally defined (5).

The [actual Clifford realization theorem](framed-clifford-phase.md) states that (12) is precisely an integral fusion section of the actual simple-current group of $V_{D^\perp}$. It therefore gives a genuine holomorphic framed extension. On a disjoint pair, the fixed space is zero, so (9) is the phase of the full sigma Euler term, and the actual character sign of this extension is $(-1)^{T_\beta(u)}$.

## Specified actual extension

Let $t^V_\beta(u)$ be the actual Clifford rows of the given extension $V$. The complete relative-family theorem gives

\[
t^V_\beta(u)=T_\beta(u)+B(\beta,u),
\]

where $B$ is symmetric bilinear and $B(v,t+v)=0$. Choose $\gamma\in\mathbb F_2^r$ representing the functional $B(t,-)$, and put

\[
B_0(\beta,u)=B(\beta,u)+\gamma\cdot(\beta u).
\]

Then $B_0$ is alternating and has $t$ in its radical: its diagonal is zero because $B(v,v)=B(v,t)$, and its $t$ row is zero by the choice of $\gamma$. A further global String change by its torsion class contributes

\[
B_0(t+\beta,t+u)=B_0(\beta,u).
\]

On disjoint pairs this equals $B(\beta,u)$, so the resulting sigma Euler signs are exactly the signs of $V$. At the other pairs the full Euler class vanishes, matching the forbidden-support terms of the framed character formula. This uses the actual full relative family, rather than freely chosen partial signs.

## Trace and divisibility

Put

\[
(x,y,z)=\left(\sqrt{\theta_3/\eta},\sqrt{\theta_4/\eta},\sqrt{\theta_2/\eta}\right).
\]

The [exact framed Fourier formula](framed-parity.md#fourier-expansion-of-an-actual-sector) is

\[
Z_V=\frac1{|D|}\sum_{\beta u=0}
(-1)^{t^V_\beta(u)}x^{r-|\beta|-|u|}y^{|u|}z^{|\beta|}.
\tag{13}
\]

The half-period convention used in (3) interchanges the two nontrivial framed indices: after the affine shift, $q_{10}=|u|/2$ and $q_{01}=|\beta|/2$. This does not change the sum. The actual singular-section monodromy identity gives

\[
t^V_\beta(u)+t^V_u(\beta)=|\beta u|/4=0\pmod2
\quad\text{when }\beta u=0.
\]

Thus (7) and the established signs give

\[
\begin{aligned}
\frac1{|D|}\sum_{g,h\in D}\Xi_{g,h}(e_\sigma(\rho_D,\ell))
&=\eta^{-r}\frac1{|D|}\sum_{\beta u=0}
(-1)^{t^V_u(\beta)}x^{r-|\beta|-|u|}y^{|\beta|}z^{|u|}\\
&=\eta^{-r}Z_V.
\end{aligned}
\tag{14}
\]

The denominator $|D|$ on the left is the normalized HKR trace of the actual $R$ class from the [Borel construction](tmf-k2-character-obstruction.md#euler-class-and-trace). The representation is over $D$, not its quotient by $t$, and no quotient averaging is substituted. For $r=48n$, $\eta^{-r}=\Delta^{-2n}$, so (14) proves (1).

The [proved coefficient image](tmf-k2-character-obstruction.md#coefficient-image) is

\[
\operatorname{im}\phi_2
=\Delta^{-2n}\left(A_n\mathbb Z_2+j\mathbb Z_2[[j]]\right).
\]

Writing $Z_V=\sum b_pj^p$, equation (1) gives $A_n\mid b_0$. The established character normalization has $b_0\equiv\dim V_n\pmod{24}$, and $A_n\mid4$, so $A_n\mid\dim V_n$. The independently proved [framed factor three](framed-arithmetic.md) gives (2). Since

\[
\frac{24}{\gcd(24,2n)}
=A_n\,3^{\max(0,1-v_3(n))},
\]

the target divisor follows.

The proof constructs a suitable String lift for the coordinate representation of a frame. It does not supply such a representation or a corresponding sigma class for an arbitrary unframed VOA. The universal research objective remains separate.

## Review

The complex spectral calculation and matched restriction theorem have their own completed whole-file reviews. The corrected general argument was then independently reviewed by the supervising reader and the Clifford-phase branch. A separate geometry reviewer passed the actual partial Thom map, its degree, all-pair nonvanishing, Thom-level String change, and fixed-lift frame transport; that reviewer delegated an independent finite audit of the normalization and permutation/reversal laws. All candidate reviews passed. The two initial proposals retaining the extra intersection correction are explicitly superseded.

The detailed review records are [the supervising review](../msg/root-global-phase-review-2026-10-06.md), [the Clifford review](../msg/fusion-review-global-phase-assembly-2026-10-06.md), [the topology review](../msg/root-thom-frame-independent-review-2026-10-06.md), and [the finite frame review](../msg/thom-frame-transition-independent-2026-10-06.md). The [author's full saved-file audit](../msg/modular-saved-framed-comparison-author-review-2026-10-06.md), [independent final saved-file audit](../msg/fusion-review-saved-framed-sigma-2026-10-06.md), and [research lead's final saved-file gate](../msg/root-saved-framed-comparison-review-2026-10-06.md) all passed, including the holonomy-index interchange and the divisor consequence. No mathematical correction was requested in the final saved-file review, and no frozen checker inventory was rerun.
