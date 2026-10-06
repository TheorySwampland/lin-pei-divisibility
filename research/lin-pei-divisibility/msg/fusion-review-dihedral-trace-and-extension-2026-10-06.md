# Dihedral twisted trace and actual extension

**Result: all six independent ordered-pair traces in the actual quotient $A=C_2^2$ vanish coefficientwise, for every scalar normalization and both reflection quantum signs.** For the Spin choice $\ell(r)=n\bmod2$, the full quotient anomaly vanishes and there is an actual strongly rational holomorphic extension of $V_{D_{24n}^+}^A$ for every $n\ge1$.

This resolves the physical trace and extension gates in [the dihedral assignment](root-dihedral-fermion-next-2026-10-06.md). It does not choose or compare global String trivializations and does not assert a spectral identity.

## Actual action and chart

Put $R=12n$, $N=2R=24n$, and

\[
L=D_N^+=D_N\cup(s_L+D_N),\qquad s_L=\tfrac12(1^N),
\]

where $D_N$ consists of the integral vectors with even coordinate sum. In each complex pair take

\[
r=\begin{pmatrix}i&0\\0&-i\end{pmatrix},\qquad
s=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
rs=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\tag{1}
\]

The direct sum of $R$ copies has determinant one, including on reflections because $R$ is even. It therefore gives the special-unitary Spin lift. Its parity element has the positive volume normalization, as in the frozen positive-GSO construction. On $V=V_L$, parity acts trivially and the central Spin element $-1$ acts by the quantum involution

\[
\tau|_{V_{D_N}}=1,\qquad \tau|_{V_{s_L+D_N}}=-1.
\]

Write $r_0,s_0,(rs)_0$ for the corresponding actual automorphisms of $V$. For $\varepsilon,\delta\in\mathbb F_2$, the changed Spin lift gives the three actual quotient involutions

\[
g=\tau^\varepsilon r_0,\qquad
h=\tau^\delta s_0,\qquad
k=gh=\tau^{\varepsilon+\delta}(rs)_0.
\tag{2}
\]

Here $\varepsilon=\ell(r)$ and $\delta=\ell(s)$. This is an actual $A=\{1,g,h,k\}$ action: the matrices satisfy the dihedral relation upstairs, their commutator is parity, and parity is trivial on $V$. None of the three nonidentity elements acts trivially on the current algebra, so the quotient action is faithful.

In the chart (1), $g$ is exactly the lattice inner involution with shift

\[
u_g=a+\varepsilon e_1,\qquad a=\tfrac14(1,-1)^R.
\tag{3}
\]

Indeed $r$ has the opposite-angle determinant-one path in each pair, while $\exp(2\pi i e_1(0))=\tau$ on the whole $V_L$. Moreover

\[
2a=s_L+(0,-1)^R\in L.
\tag{4}
\]

For a reflection, diagonalize its two eigenlines in each pair, ordering eigenvalues as $(+1,-1)$. In the resulting lattice chart its canonical shift is

\[
b=(0,1/2)^R.
\tag{5}
\]

There is no hidden quantum sign in (5). The terminal plane angles $(0,\pi)^R$ have total $R\pi$. Adjusting one angle by $-R\pi$ gives a determinant-one path and changes the Spin endpoint by $(-1)^{R/2}=(-1)^{6n}=1$. Blockwise unitary diagonalization also has determinant one after taking the even number $R$ of blocks, and can be carried out by the actual special-unitary action. The two canonical reflections are conjugate there: $\operatorname{diag}(e^{i\pi/4},e^{-i\pi/4})$ conjugates $s$ to $rs$ in each pair. Hence their quantum-modified shifts are

\[
u_h=b+\delta e_1,\qquad
u_k=b+(\varepsilon+\delta)e_1,
\tag{6}
\]

each in its own reflection eigenbasis. Also $2b=(0,1)^R\in D_N$, so these are involutions.

## Actual centralizer intertwiner

All three matrices in (1) anticommute pairwise. Thus in the eigenbasis of any one of them, either of the other two exchanges the two eigenlines in every pair. Its Cartan action is the same coordinate swap $w$, regardless of its scalar entries or quantum factor. This checks the reverse ordered pairs directly; it does not rely on conjugating a reflection to a quarter rotation.

Fix one twisted-sector automorphism $x\in\{g,h,k\}$ with its shift $u=u_x$ from (3) or (6), and an independent insertion $y\in\{g,h,k\}\setminus\{x\}$. Let $H$ be the actual automorphism $y$ in that chart. Its action on Heisenberg currents is $w$. The Li realization

\[
M_u=V_L^{(u)}=\bigoplus_{\lambda\in L}\mathcal F_{\lambda+u}
\tag{7}
\]

is the unique irreducible $x$-twisted module. The positive-shift convention initially gives the inverse twist, which is the same involution here. The construction and irreducibility follow from [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5). Its conformal energy is $\|\lambda+u\|^2/2$ plus a nonnegative integer oscillator degree.

Set

\[
d=wu-u.
\]

For the two chart types this is

\[
\begin{aligned}
d_g&=-2a+\varepsilon(e_2-e_1),\\
d_{\rm refl}&=2a+\gamma(e_2-e_1),\qquad \gamma\in\{0,1\}.
\end{aligned}
\tag{8}
\]

Both belong to the spinor coset $s_L+D_N$ by (4), because $e_2-e_1\in D_N$. In particular $d\in L$ and $wd=-d$. The integer shift representing the quantum modification has not changed this membership.

Choose a normalized bimultiplicative lattice cocycle $\epsilon_L$. Naturality of Li twisting gives

\[
H Y^{(u)}(v,z)H^{-1}=Y^{(wu)}(Hv,z).
\tag{9}
\]

An actual twisted-module isomorphism over the identity is

\[
T_d:M_{wu}\longrightarrow M_u,\qquad
T_d e^\lambda=\epsilon_L(\lambda,d)e^{\lambda+d},
\tag{10}
\]

with unchanged Heisenberg creation operators. It preserves physical charge since $\lambda+wu=(\lambda+d)+u$. Its covariance on lattice exponential fields follows from

\[
\epsilon_L(\mu,\lambda)\epsilon_L(\lambda+\mu,d)
=\epsilon_L(\lambda,d)\epsilon_L(\mu,\lambda+d),
\tag{11}
\]

and the equal field exponents $\langle\mu,\lambda+wu\rangle=\langle\mu,\lambda+d+u\rangle$. Covariance on the Heisenberg fields is immediate from their common charge and creation operators.

The actual untwisted $H$ has ground-line action $H e^\lambda=\eta_H(\lambda)e^{w\lambda}$, with its own nonzero charged-state coefficients. Combining (9) and (10) constructs

\[
\mathcal H=T_dH,\qquad
\mathcal H e^\lambda
=\eta_H(\lambda)\epsilon_L(w\lambda,d)e^{w\lambda+d}.
\tag{12}
\]

This satisfies $\mathcal H Y^{(u)}(v,z)\mathcal H^{-1}=Y^{(u)}(Hv,z)$ and sends the physical charge $p=\lambda+u$ to $wp$. Thus (12) constructs the actual centralizer intertwiner with its lattice cocycle retained; it is not a formal momentum permutation substituted for the VOA action.

Every other intertwiner for this same actual insertion differs by a nonzero scalar, by irreducibility. The square can be retained explicitly:

\[
\mathcal H^2=\kappa\,\mathrm{id},\qquad
\kappa=\eta_H(d)\epsilon_L(-d,d).
\tag{12a}
\]

Indeed cocycle compatibility for the actual $H$ gives $\epsilon_L(w\lambda,d)\eta_H(w\lambda+d)=\eta_H(w\lambda)\eta_H(d)\epsilon_L(\lambda,wd)$. The coefficient of $\mathcal H^2e^\lambda$ is therefore $\eta_H(\lambda)\eta_H(w\lambda)\eta_H(d)\epsilon_L(\lambda,wd)\epsilon_L(\lambda+wd,d)=\eta_H(d)\epsilon_L(-d,d)$, using $H^2=1$, $wd=-d$, and bimultiplicativity. The oscillator action returns to the identity because $w^2=1$. In particular the actual quantum factor remains in $\eta_H$ throughout. One may rescale by $\kappa^{-1/2}$ to normalize the square locally, or use the scalar supplied by a coherent global orbifold. Neither choice affects the following conclusion.

## Fixed-charge obstruction and all six traces

Every $\lambda\in L$ has either all integral or all half-integral coordinates, so $\lambda_{2j-1}-\lambda_{2j}$ is always an integer. For a rotation shift it gives

\[
p_{2j-1}-p_{2j}
=\lambda_{2j-1}-\lambda_{2j}+\tfrac12
+\varepsilon\,\mathbf1_{j=1},
\tag{13}
\]

while for a reflection shift it gives

\[
p_{2j-1}-p_{2j}
=\lambda_{2j-1}-\lambda_{2j}-\tfrac12
+\gamma\,\mathbf1_{j=1}.
\tag{14}
\]

Neither can vanish. Hence $(L+u)^w$ is empty in every relevant sector, including both quantum choices. Equivalently, (12) exchanges the integral and spinor old-label cosets because $d$ is spinorial.

Each conformal-weight space has finitely many charge blocks, and the actual intertwiner preserves conformal weight. Equations (13)–(14) show that it sends every charge block to a different block. Therefore every diagonal block, and thus every graded matrix trace, vanishes, irrespective of the oscillator matrix or the coefficients in (12):

\[
\boxed{\operatorname{Tr}_{M_x}\!\left(\zeta\mathcal H_yq^{L_0-N/24}\right)=0
\quad(x,y\in\{g,h,k\},\ x\ne y).}
\tag{15}
\]

This holds for every nonzero scalar $\zeta$. It also holds after projection to any conformal-weight residue, including the integral-weight part. These are precisely the six independent ordered quotient pairs whose dihedral lifts fail to commute. The trace proof itself holds for either value of $\varepsilon$; the following extension gate chooses the good value.

## Twisted minimum and full anomaly

The even number $R$ of sign changes identifying (3) with the all-positive quarter chart preserves $D_N^+$. The frozen quartic calculation with $m=3n$ therefore gives

\[
\rho(M_g)=\frac{3n+\varepsilon}{4},\qquad
\operatorname{type}(g)=n+\varepsilon\pmod2.
\tag{16}
\]

For either reflection, exactly $R$ coordinates of a momentum in $L+b+\gamma e_1$ are half-integral and the other $R$ are integral, in either old-label coset. Thus its norm is at least $R/4$. This bound is attained in the integral old-label coset: cancel $\gamma e_1$, choose all half-coordinate values to be $+1/2$ except for a number congruent to $\gamma$ modulo two chosen as $-1/2$, and set all integral-coordinate values to zero. The resulting old label has even coordinate sum. Since $R\ge12$, either parity choice is available. Consequently

\[
\rho(M_h)=\rho(M_k)=\frac R8=\frac{3n}{2},\qquad
\operatorname{type}(h)=\operatorname{type}(k)=0.
\tag{17}
\]

These are actual Li-twisted minima, not just fermion vacuum estimates. For an involution the cyclic anomaly is its type $4\rho\bmod2$, as in [van Ekeren–Möller–Scheithauer, Section 5](https://arxiv.org/html/1507.08142#S5).

Here the three restrictions detect the entire quotient anomaly. With degree-two integral generators $u,v$ dual to $g,h$,

\[
H^4(BA;\mathbb Z)=\mathbb F_2\{u^2,uv,v^2\}.
\]

This is the integral Künneth calculation for $BC_2\times BC_2$. A class $A_0u^2+B_0uv+C_0v^2$ restricts to $A_0$, $C_0$, and $A_0+B_0+C_0$ on the $g,h,k$ lines, respectively. Thus all three restrictions vanish only for the zero class. More explicitly, (16)–(17) give

\[
[\omega_{\varepsilon,\delta}]=(n+\varepsilon)(u^2+uv).
\tag{18}
\]

In particular, $\varepsilon=n\bmod2$ makes the full class in $H^3(A,U(1))\cong H^4(BA;\mathbb Z)$ zero, for either $\delta$. This statement concerns the quotient anomaly itself, not its inflation to $D_8$.

## Actual holomorphic extension

Fix $\varepsilon=n\bmod2$, either $\delta$, and one coherent trivialization of the zero anomaly. The frozen [quaternion extension source gate](modular-quaternion-actual-extension-source-gate-2026-10-06.md) applies after its positivity input is replaced by (16)–(17).

For completeness, put $U=V^A$. The positive-definite unimodular lattice VOA $V$ is strongly rational and holomorphic. Since $A$ is solvable, [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) gives regularity and self-contragredience of $U$; its unique weight-zero vector is inherited from $V$. Thus $U$ is strongly rational. [Gannon–Riesen, Theorem 3.1 and its restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify its braided category with $\mathcal Z(\operatorname{Vec}_A)$ under the chosen trivialization. Its sixteen simples are $(x,\chi)$, each occurring in the restriction of the unique $x$-twisted module.

All nonvacuum simple $U$-modules have strictly positive conformal weight. In the untwisted sector only $U$ contains the vacuum, so the others have weight at least one. For the three twisted sectors, (16)–(17) give positive minima for every $n\ge1$; in the good branch the rotation minimum is already $1$ at $n=1$, while both reflection minima are $3/2$. No twisted zero-weight exception occurs.

Positivity gives categorical dimension one and identifies self-braiding with the actual conformal-weight twist by the proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4). In the untwisted double that self-braiding is $\chi(x)$. Hence the subgroup

\[
H_{\mathrm{mag}}=\{(x,1):x\in A\}
\]

has integral conformal weight. Its orthogonal complement is itself, since its monodromy with $(y,\chi)$ is $\chi(x)$. Theorem 4.2 of the same source therefore constructs the actual strongly rational holomorphic VOA

\[
W\big|_U=\bigoplus_{x\in A}M_{(x,1)}.
\tag{19}
\]

It has the inherited conformal vector and central charge $24n$. The choice of coherent trivialization determines the labels in (19); no uniqueness across choices is claimed. Equation (15) applies to the actual intertwiners supplied by any such coherent choice because it holds for every scalar. The global String compatibility and spectral comparison remain separate gates.

## Independent check

The [independent anomaly and extension review](walsh-review-dihedral-anomaly-extension-2026-10-06.md) passes the reflection chart, both exact reflection minima, the full rank-two anomaly detector, all simple-module positivity, and the actual extension theorem hypotheses. It also gives explicit minimizing vectors in both reflection old-label cosets. Its primary theorem statements were reopened, and no additional descendant or research branch was used. The present note supplies the actual cocycle-corrected intertwiners and all six trace vanishings.
