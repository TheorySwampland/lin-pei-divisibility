# Balanced order-nine quadratic reduction

The full [entry](../ENTRY.md) governs this continuation. The Markdown style skill is applied. This note treats the balanced case with fixed Gram matrix nine times a matrix unimodular at three. It proves an exact reduction to a coefficient of the original lattice character. It does not prove that this coefficient always has the required divisibility.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift, $\nu$ has exact order nine, and

\[
\chi_\nu=\Phi_1^r\Phi_3^r\Phi_9^t.
\]

Assume that a Gram matrix of $K$ is $9C$, with $C$ integral and unimodular at three, and put $\ell=t-r>0$. Write the lattice character in the classical $j$ coordinate as

\[
Z_L=\frac{\Theta_L}{\eta^{24n}}=P_L(j),\qquad
j=\frac{E_4^3}{\Delta},\qquad P_L\in\mathbb Z[j].
\tag{1}
\]

Then the actual canonical holomorphic orbifold $W=V_L^{\operatorname{orb}(g)}$ satisfies

\[
\boxed{9\dim W_n\equiv P_L(0)\pmod{27}.}
\tag{2}
\]

In particular $9\mid P_L(0)$, and the established divisor eight for order-nine lattice orbifolds gives

\[
\boxed{24\mid\dim W_n\quad\Longleftrightarrow\quad27\mid P_L(0).}
\tag{3}
\]

When $3\nmid n$, this is exactly the remaining factor-three question in Lin–Pei divisibility for this family. When $3\mid n$, the existing divisor eight already implies the required Lin–Pei divisor. The case $\ell=0$ also has $3\mid n$ and requires no additional argument.

The proof includes the smallest possible defect $D=9$. In that case individual primitive insertion traces need not be divisible by three; a cancellation with the selected cube sectors is essential.

## Local splitting and shift

Set $R=\mathbb Z_{(3)}$. The fixed discriminant group has exponent dividing nine and has no prime divisor other than three. Thus the Gram assumption implies

\[
K\cong J(9),\qquad J\text{ positive definite, even, and unimodular},
\qquad \det K=3^{2r}.
\tag{4}
\]

Here $J(9)$ means that its Gram matrix is multiplied by nine. Indeed dividing the Gram matrix of $K$ by nine gives an integral even matrix of determinant one. Consequently $r=8a$ for an integer $a\ge0$.

The [regular splitting criterion](order-nine-fixed-trace.md#regular-splitting-criterion) gives, over $\mathbb Z_3$,

\[
L\otimes\mathbb Z_3\cong\mathbb Z_3[C_9]^r\perp N,
\qquad N\cong\mathbb Z_3[\zeta_9]^{\ell}
\quad\text{as modules}.
\tag{5}
\]

No orthogonal decomposition into the individual cyclotomic rank-one modules is asserted. From the rank and type-zero conditions one obtains

\[
\ell=4c,\qquad n=3a+c,\qquad c>0,\qquad c\equiv a\pmod3.
\tag{6}
\]

To check the last condition, first remove the shift. The odd-order standard-lift convention gives $9h\in K$. Equation (4) implies $h\in K^*=K/9$. Since $\pi_KL=K^*$, choose $\lambda\in L$ with $\pi_K\lambda=h$. Replacing $h$ by $h-\lambda$ does not change its torus automorphism. This new vector lies in the moving space and is removed by torus conjugation, since $1-\nu$ is invertible there. Hence $g$ is conjugate to a standard lift of $\nu$. The conjugation fixes every Heisenberg quadratic state used below. Its unshifted primitive conformal minimum is

\[
\rho_g=\frac{3r+7t}{27};
\]

the condition $9\rho_g\in\mathbb Z$ is $c\equiv a\pmod3$. Standard lifts and their odd powers are described in [Gemünden–Keller, Theorem 3.3 and Corollary 3.4](https://arxiv.org/html/1802.10581v1).

Project onto one $\mathbb Z_3[\zeta_9]$ summand of $N$, extend by zero, and symmetrize with respect to the perfect lattice form. Rational approximation in the affine space of commuting self-adjoint operators, with all constituent traces prescribed, gives an operator $S$ satisfying

\[
S^*=S,\qquad S\nu=\nu S,\qquad S(L\otimes R)\subset L\otimes R,
\]

\[
S|_{V_1\oplus V_3}=0,\qquad
\operatorname{Tr}_{\mathbb Q(\zeta_9)}(S|_{V_9})=1,
\qquad \operatorname{Tr}S=6.
\tag{7}
\]

Equivalently, $S$ has trace one on each primitive ninth-root eigenspace and zero on every other eigenspace. These are rational linear conditions: one can prescribe $\operatorname{Tr}(S\nu^j)$ for $0\le j\le8$. The adjoint preserves them. The rational approximation is the one justified in [the fixed-part trace note](order-nine-fixed-trace.md#annihilating-the-fixed-space); no embedding of $\mathbb Q_3$ into $\mathbb C$ is used. The resulting $S$ need not be idempotent.

Put $F=L^{\nu^3}$. The same splitting also gives

\[
\operatorname{rank}F=3r,\qquad \det F=3^{3r}.
\tag{8}
\]

For detail, let $\mathcal A=\mathbb Z_3[C_9]$, and use an invertible group-Gram matrix for the regular summand in (5). Its $\nu^3$-fixed submodule has basis $(1+\nu^3+\nu^6)\nu^j e_i$, with $j=0,1,2$. Its ordinary Gram matrix is three times the group-Gram matrix reduced to $\mathcal A/(\nu^3-1)\cong\mathbb Z_3[C_3]$. The reduced group-Gram matrix is still invertible, and the coefficient pairing on this group ring is perfect. Hence the remaining matrix is a three-adic unit. The pure ninth-cyclotomic complement has no cube-fixed vectors. Since a cube-fixed discriminant has only prime divisor three, this proves (8). In fact $F$ is globally $B(3)$ for an even unimodular lattice $B$ of rank $3r$.

The primitive and cube defect dimensions, and the cube fixed dimension from [the shifted quadratic note](lattice-order-nine-shift-quadratic.md#cube-defect-and-exact-fixed-dimension), are therefore

\[
D=3^{\ell/2},\qquad D_3=3^{3\ell/2},\qquad k=t-r=\ell.
\tag{9}
\]

## Critical identity

For dual bases $\beta_i,\beta_i^*$ of the rational lattice space, define

\[
a_S=\frac12\sum_i\beta_i(-1)(S\beta_i^*)(-1)\mathbf1,
\qquad q_S(x)=\frac12 B(x,Sx).
\tag{10}
\]

This is an invariant quadratic state. The difference $a_S-\omega/(4n)$ is primary of weight two. Its holomorphic one-point function has zero Fourier constant, giving

\[
\operatorname{Tr}_{W_n}o(a_S)=\frac14\dim W_n.
\tag{11}
\]

The same identity holds for the seed VOA $V_L$. The proof, using scalar weight-two modularity and the residue at the cusp, is given in [the quadratic trace note](lattice-order-nine-quadratic.md#quadratic-state-and-critical-trace). The modularity input is [Gemünden–Keller, Theorem 2.3](https://arxiv.org/html/1802.10581v1).

Write $\mathcal O$ for the integral closure of $R$ in an algebraic field containing the eigenvalues of $S$ and all the finite-order sector eigenvalues. To obtain the missing factor three from (11), the relevant requirement is a total insertion trace in $3R$, rather than merely an integral trace.

## Twisted contribution above the smallest defect

Suppose first that $\ell\ge8$. Since $S$ annihilates every primitive and cube fixed space, all its twisted momentum terms vanish. The primitive anomaly is $7/27$, and its oscillator eigenvalues belong to $\frac19\mathcal O$. Each primitive selected critical trace is consequently in

\[
3^{\ell/2-3}\mathcal O\subset3\mathcal O.
\tag{12}
\]

Here the full integer-weight part of a primitive twist is selected, so no averaging denominator is introduced.

For a cube twist, the anomaly is $1/3$, and the oscillator denominator is at most three. The finite defect eigenspace divisibility proved in [the shifted quadratic note](lattice-order-nine-shift-quadratic.md#cube-defect-and-exact-fixed-dimension) is $3^{\lceil k/2\rceil-1}$ on each fixed-momentum component. Nonfixed momentum orbits retain the full factor $D_3$. Equation (9) therefore puts each selected critical trace in

\[
3^{\ell/2-2}\mathcal O\subset3\mathcal O.
\tag{13}
\]

Thus the sum of all nonidentity selected insertion traces belongs to $3\mathcal O$ for $\ell\ge8$. The proof for $\ell=4$ requires the exact calculation below.

## Smallest-defect cancellation

Let $\ell=4$. Equation (6) gives

\[
a=3z+1,\qquad r=24z+8,\qquad t=24z+12,\qquad n=9z+4,
\qquad z\ge0.
\tag{14}
\]

Use $\varphi(x)=\prod_{m\ge1}(1-x^m)$ and

\[
\mathcal L(x)=\sum_{m\ge1}\sigma_1(m)x^m,\qquad
G(x)=\Theta_J(x)\frac{\varphi(x^3)^4}{\varphi(x)^{24z+12}}.
\tag{15}
\]

All these series have integral coefficients. Put

\[
\begin{aligned}
b_z&=[x^z]G(x)\bigl(7+3\mathcal L(x)-9\mathcal L(x^3)\bigr),\\
d_z&=[x^z]G(x)\bigl(1+3\mathcal L(x)-9\mathcal L(x^3)\bigr),\\
g_z&=[x^z]G(x).
\end{aligned}
\tag{16}
\]

For any primitive twist, set $x=q^{1/9}$. Its normalized uninserted character and insertion ratio are

\[
H=9x^{-z}G(x),\qquad
\frac{A}{H}=\frac7{27}+
\frac{\mathcal L(x)-3\mathcal L(x^3)}9.
\tag{17}
\]

The six primitive selected critical traces sum to $2b_z$.

It remains to compute the selected cube traces, including their phases. Let $T_{ij}$ denote the canonical type-zero trace with twist $i$ and insertion $g^j$. The standard-lift twining formula is

\[
T_{01}(\tau)=\Theta_J(9\tau)
\frac{\eta(3\tau)^4}{\eta(9\tau)^{24z+12}}.
\tag{18}
\]

Use $\gamma=\left(\begin{smallmatrix}1&0\\3&1\end{smallmatrix}\right)$, $u=\tau+1/3$, and $\zeta=e^{2\pi i/3}$. The exact eta transformations are

\[
\eta(3\gamma\tau)=e^{-\pi i/12}(3\tau+1)^{1/2}\eta(3\tau),
\qquad
\eta(9\gamma\tau)=u^{1/2}\eta(u).
\tag{19}
\]

The first uses $3\gamma\tau=1-1/(3\tau+1)$; the second uses $9\gamma\tau=3-1/u$. Since $J$ is even unimodular of rank $8a$, its theta transformation supplies $u^{4a}$. The powers of $u$ cancel in (18), leaving $9e^{-\pi i/3}$. Substituting the eta $q$-prefactors and using canonical modular covariance gives

\[
T_{31}(\tau)=T_{01}(\gamma\tau)
=9\zeta^{-z-1}q^{-z}G(\zeta q).
\tag{20}
\]

There is no unspecified sector phase in this equation. The canonical labels and type-zero modular action are those of [EMS, Theorem 5.13](https://arxiv.org/html/1507.08142v3).

For the weight-two transformation use the square-bracket state

\[
a_S-\tfrac14\mathbf1.
\]

This is distinct from the primary state $a_S-\omega/(4n)$ used in (11). The vacuum correction is $\operatorname{Tr}S/24=1/4$. Its $T_{01}$ insertion ratio is

\[
\frac{E_2(3\tau)-3E_2(9\tau)}8.
\tag{21}
\]

Under $\gamma$, the two $E_2$ anomalies cancel. Dividing the transformed ratio by $(3\tau+1)^2$ gives

\[
\frac1{12}+\mathcal L(\zeta q)-3\mathcal L(q^3).
\]

Restoring the ordinary-state vacuum term $1/4$ yields

\[
\frac{A_{31}}{T_{31}}
=\frac13+\mathcal L(\zeta q)-3\mathcal L(q^3).
\tag{22}
\]

Consequently

\[
\operatorname{CT}A_{31}=3\zeta^{-1}d_z,
\qquad \operatorname{CT}A_{32}=3\zeta d_z.
\tag{23}
\]

The second identity is complex conjugation on the critical cube eigenspaces. Their $g$ eigenvalues have order dividing three because their conformal weight is integral.

Let $U=\operatorname{CT}A_{30}$. Equation (9) gives $D_3=729$. Since $S$ kills $F$, only its cube anomaly $1/3$ and oscillator terms occur, and the ordinary full cube insertion coefficients lie in $\frac13\mathbb Z$ before multiplication by this defect. Thus

\[
U\in243\mathbb Z.
\tag{24}
\]

Selection among the three cube eigenvalues gives $U/3-d_z$. The selected $g^6$ sector has the same insertion trace by contragredient duality: it is dual to the selected $g^3$ sector, and the zero mode of the quasiprimary state $a_S$ is self-transpose. The total of all eight nonidentity selected traces is therefore

\[
2b_z+2(U/3-d_z)=12g_z+2U/3\in3\mathbb Z.
\tag{25}
\]

This completes the twisted divisibility for every $\ell>0$ allowed by (6). For example, at $z=0$, the primitive sum is $14$, the two cube contributions sum to $160$, and their combined trace is $174$.

## Untwisted momentum orbit

The remaining contribution has a concrete long-orbit obstruction. Define

\[
\Theta_S(q)=\sum_{\lambda\in L}q_S(\lambda)q^{Q(\lambda)},
\quad Q(\lambda)=B(\lambda,\lambda)/2,
\quad P(q)=\prod_{m\ge1}(1-q^m)^{-1},
\quad E(q)=\mathcal L(q).
\]

Since $S$ kills $F$, it kills every momentum orbit of length one or three. On each length-nine orbit $q_S$ is constant and belongs to $R$. Hence

\[
\Theta_S\in9R[[q]].
\tag{26}
\]

Put

\[
A=P(q)^{3r+6t},\qquad
B=P(q)^{3r-3t}P(q^3)^{3t},\qquad
C=P(q^3)^{r-t}P(q^9)^t.
\tag{27}
\]

These are the oscillator trace series for the identity, a cube, and a primitive power respectively. They have integral coefficients, including when an exponent is negative. The elementary congruences $P(q)^3\equiv P(q^3)\pmod3$ imply

\[
A-B\in9\mathbb Z[[q]],\qquad B-C\in3\mathbb Z[[q]].
\tag{28}
\]

For the first, $A/B=(P(q)^3/P(q^3))^{3t}$, and raising a series in $1+3q\mathbb Z[[q]]$ to a multiple of three gives a series in $1+9q\mathbb Z[[q]]$.

A length-nine momentum orbit contributes, after taking invariants, one copy of the full Fock space. Its inserted trace series, with momentum and vacuum powers suppressed, is

\[
q_S(\lambda)A+6EA.
\tag{29}
\]

The first term has no residual factor of nine. For a length-three orbit the selected oscillator insertion is

\[
2EA+2(3E(q^3)-E)B
=2E(A-B)+6E(q^3)B\in3\mathbb Z[[q]].
\tag{30}
\]

Here the cube of the standard lift acts trivially on the momentum vector. On a fixed momentum, the selected oscillator insertion is

\[
\frac23E(A-B)+2E(q^3)(B-C)+6E(q^9)C
\in3\mathbb Z[[q]].
\tag{31}
\]

To verify these formulas, the unprojected oscillator insertions are $6EA$, $3(3E(q^3)-E)B$, and $(9E(q^9)-3E(q^3))C$. They follow by taking the logarithmic oscillator trace with the six eigenvalue traces prescribed in (7). Averaging on an orbit uses its stabilizer of order one, three, or nine. Equations (28) remove the only denominator in (31).

Let $U_0=\operatorname{Tr}_{(V_L^g)_n}o(a_S)$. Combining all momentum orbits gives

\[
U_0\equiv\operatorname{CT}\frac{\Theta_S}{9\eta^{24n}}\pmod{3R}.
\tag{32}
\]

This congruence exposes why ordinary orbit length alone does not establish the additional factor three: taking invariants on a length-nine momentum orbit leaves the first term of (29).

## Weighted seed coefficient

Set

\[
C_L=\operatorname{CT}(E_2Z_L).
\tag{33}
\]

The seed ordinary insertion series is

\[
\frac{\Theta_S}{\eta^{24n}}+6EZ_L.
\]

Apply (11) to $V_L$ and use $E_2=1-24E$. This gives the exact identity

\[
\operatorname{CT}\frac{\Theta_S}{\eta^{24n}}=\frac14C_L.
\tag{34}
\]

In particular (26) implies $C_L/36\in R$, so the division in the next congruence is legitimate. Equations (32) and (34) give

\[
U_0\equiv C_L/36\pmod{3R}.
\tag{35}
\]

All twisted contributions sum to $3\mathcal O$ by (12)–(25), while the total in (11) and (35) are rational. Intersecting $3\mathcal O$ with $\mathbb Q$ gives $3R$. Multiplying the resulting congruence by 36 proves

\[
9\dim W_n\equiv C_L\pmod{27}.
\tag{36}
\]

Thus the sector calculation has reduced the problem to an ordinary integral modular coefficient.

## Atkin moment

For the classical $j$ of (1), let $\mu_m=\operatorname{CT}(E_2j^m)$. Then

\[
\mu_0=1,\qquad\mu_1=720,\qquad
\mu_m\equiv0\pmod{27}\quad(m\ge2).
\tag{37}
\]

Here is a proof for every $m$, rather than a finite coefficient check. For $m\ge1$, the weakly holomorphic weight-two form $E_4^{3m-1}E_6/\Delta^m$ has zero constant coefficient. The Ramanujan identity $3DE_4=E_2E_4-E_6$, where $D=q\,d/dq$, therefore gives

\[
\mu_m=720\operatorname{CT}
\left(E_4^{3m-1}\frac{\sum_{d\ge1}d\sigma_3(d)q^d}{\Delta^m}\right).
\tag{38}
\]

Since $E_4\equiv1\pmod3$, $\sigma_3(d)\equiv\sigma_1(d)\pmod3$, and

\[
\tau(d)\equiv d\sigma_1(d)\pmod3,
\]

one obtains

\[
\mu_m/9\equiv2\operatorname{CT}\Delta^{1-m}\pmod3.
\tag{39}
\]

The classical tau congruence is explicitly recorded in [Berndt–Ono, *Ramanujan's Unpublished Manuscript on the Partition and Tau Functions with Proofs and Commentary*, equation (11.8), printed p. 22](https://uva.theopenscholar.com/files/ken-ono/files/044_8.pdf#page=22). For any nonzero integer $e$, write $e=3^a u$ with $3\nmid u$. Frobenius and $\Delta=q\varphi(q)^{24}$ give

\[
\Delta^e\equiv q^{3^a u}
\varphi(q^{3^{a+1}})^{8u}\pmod3.
\tag{40}
\]

Its exponents are $3^a u$ modulo $3^{a+1}$, so its constant coefficient vanishes modulo three. This argument applies also to negative $e$, as a Laurent-series identity. Equations (39)–(40) prove (37), including $\mu_1\equiv18\pmod{27}$. The exact value $\mu_1=720$ follows from $j=q^{-1}+744+\cdots$ and $E_2=1-24q-\cdots$.

For every integral polynomial $P$ this yields

\[
\operatorname{CT}(E_2P(j))\equiv P(0)+18P'(0)\pmod{27}.
\tag{41}
\]

## Theta simplification

The integral triangular basis for weight $12n$ writes

\[
\Theta_L=\sum_{j=0}^n c_j E_4^{3(n-j)}\Delta^j,
\qquad c_j\in\mathbb Z,
\]

\[
P_L(j)=\sum_{j'=0}^n c_{j'}j^{n-j'},
\qquad P_L(0)=c_n,\quad P_L'(0)=c_{n-1}.
\tag{42}
\]

Integrality follows recursively from the unit leading coefficient of each basis element. Momentum orbits of length three or nine show

\[
\Theta_L\equiv\Theta_K=\Theta_J(q^9)\pmod3.
\tag{43}
\]

Since $\Theta_J$ has weight $4a$, its own integral triangular expansion is

\[
\Theta_J=\sum_{i=0}^{\lfloor a/3\rfloor}
d_i E_4^{a-3i}\Delta^i,\qquad d_i\in\mathbb Z.
\]

Reducing (42)–(43) modulo three and using Frobenius gives

\[
\sum_{j=0}^n c_j\Delta^j
\equiv\sum_{i=0}^{\lfloor a/3\rfloor}d_i\Delta^{9i}\pmod3.
\tag{44}
\]

Substitution of $\Delta(q)=q+O(q^2)$ into a polynomial over $\mathbb F_3$ is injective, by its least nonzero $q$-order. Therefore $c_j\equiv0\pmod3$ whenever $j>9\lfloor a/3\rfloor$.

Write $a=3u+v$, $0\le v\le2$. By (6),

\[
n-1-9\lfloor a/3\rfloor=3v+c-1>0.
\tag{45}
\]

For $v=0$ the least positive $c$ is three; for $v=1,2$ the lower bounds are one and two. Thus both $c_n$ and $c_{n-1}$ are divisible by three. Equation (41) now simplifies to

\[
C_L\equiv P_L(0)\pmod{27}.
\tag{46}
\]

Together with (36), this proves (2) and (3).

## Formal limitation

The missing statement $27\mid P_L(0)$ concerns actual lattices. The genus-one modular and orbit congruences used above do not force it by themselves. To see the precise limitation, formally change only

\[
Z_L\longmapsto Z_L+72,
\qquad \Theta_L\longmapsto\Theta_L+72\Delta^n.
\tag{47}
\]

This preserves modular weight, vacuum coefficient, integral character coefficients, and the seed critical divisor 24. It also preserves the orbit constraint $D\Theta_L\in9\mathbb Z[[q]]$: long orbits have length nine, short moving orbits lie in $F=B(3)$ and have norm exponent divisible by three, and fixed orbits have norm exponent divisible by nine.

Keep every nonidentity uninserted twisted or twining function fixed. Since $(0,0)$ is its own modular orbit, the change in (47) preserves weight-zero genus-one covariance. Each untwisted eigenspace character increases by $8q^0$, and the orbifold character also increases by $8q^0$. Hence nonnegative genus-one character coefficients are preserved. No assertion is made about positivity of every coefficient of the changed theta series or about realization by a lattice or VOA.

The compatible formal weighted change is

\[
\Theta_S\longmapsto\Theta_S+18E_2\Delta^n.
\tag{48}
\]

It preserves (26) and the harmonic theta combination $\Theta_S-(4n)^{-1}D\Theta_L$, since $D\Delta^n=nE_2\Delta^n$. The ordinary seed insertion increases by 18, while its square-bracket insertion for $a_S-\mathbf1/4$ is unchanged. The selected critical insertion increases by two. Meanwhile $C_L$ and $P_L(0)$ increase by 72, which is not divisible by 27. Thus the modular covariance, insertion identity, and orbit divisibilities recorded here admit formal changes that alter the desired residue. This is a limitation of those constraints, not an actual counterexample.

## Actual check and review

The [pure ninth-cyclotomic construction](order-nine-pure-ninth.md) supplies an actual example with

\[
n=7,\qquad(r,s,t)=(8,8,24),\qquad \ell=16,
\]

\[
P_L(j)=j^3(j^2-1440j+155520)^2,
\qquad P_L(0)=0.
\]

Its independently certified values are

\[
\dim W_7=30418115583100042944,
\qquad C_L=261965431524896870400.
\tag{49}
\]

Both sides of (2) vanish modulo 27, and the critical dimension is divisible by 24. This verifies the reduction on an actual balanced example with $3\nmid n$; it does not settle the family.

The accompanying [exact series certificate](order_nine_balanced_check.py) checks the Atkin moments through degree 20, the $n=7$ coefficient in (49), and the smallest-defect cancellation identity for integral test series. Those finite checks supplement the general proofs above and are not used in place of them.

The author, supervising literature agent, independent rank-120 reviewer, and local-algebra integration reviewer passed the complete saved note and certificate. The latter three independently reran the certificate successfully. Two additional focused readers passed the assembled mathematical argument. The independent checks covered the exact eta phases and canonical labels, the square-bracket correction, smallest-defect cancellation, untwisted momentum-orbit formulas, all-degree Atkin congruence, theta degree bound, formal limitation, and actual example coefficient. The local-algebra reviewer also independently verified (8) and reopened the primary Berndt–Ono source. Final review status: **PASS**. The note and certificate are frozen with the remaining actual-lattice congruence explicitly unresolved.
