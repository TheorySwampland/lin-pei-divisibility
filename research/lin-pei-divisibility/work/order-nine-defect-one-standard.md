# Order-nine defect-one standard lift

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note treats the standard-shift remainder of the odd defect-one branch. The local orthogonal decomposition supplies a rank-seven summand. Multiplying its projection by the symmetric part of the isometry gives trace one and zero absolute trace on both moving cyclotomic constituents. The sum of all six primitive insertion series is then integral. No predecessor is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine. Here $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b,
\qquad W=V_L^{\operatorname{orb}(g)}.
\]

Let $D$ be the primitive twisted defect and $d_0$ the rank modulo three of a Gram matrix of $K$. Suppose

\[
D=1,\qquad d_0=0,\qquad r>s,\qquad
k:=t-b\equiv3\pmod6,\qquad h\in K^*.
\tag{1}
\]

Then

\[
\boxed{24\mid\dim W_n.}
\tag{2}
\]

This conclusion includes every local module pattern, including the rank-27 pattern in the neighbor theorem when the shift belongs to $K^*$.

## Torus normalization

Put $t(x)=e^{2\pi i x_0}$ for $x\in L\otimes\mathbb Q$. Unimodularity and primitivity of $K$ give

\[
\pi_KL=K^*,\qquad
\pi_K=\frac19\sum_{j=0}^8\nu^j.
\tag{3}
\]

One way to see surjectivity is to extend each integral functional on the primitive subgroup $K$ to $L$, then represent it by the unimodular pairing on $L$.

Choose $\ell\in L$ with $\pi_K\ell=h$. The vector $\ell-h$ lies in the rational moving space. The operator $\nu^{-1}-1$ is invertible there, so choose rational $\beta$ satisfying

\[
(\nu^{-1}-1)\beta=\ell-h.
\]

The lift acts on the Heisenberg torus by $\nu$, while $t(\ell)=1$ because $B(\ell,L)\subset\mathbb Z$. Consequently

\[
t(\beta)g\,t(\beta)^{-1}
=\widehat\nu\,t\bigl(h+\nu^{-1}\beta-\beta\bigr)
=\widehat\nu\,t(\ell)=\widehat\nu.
\tag{4}
\]

Conjugation identifies the twisted modules and their canonical selected constituents, hence identifies the holomorphic orbifolds. It therefore suffices to prove (2) with

\[
h=0,\qquad g=\widehat\nu.
\tag{5}
\]

This step normalizes the actual automorphism, not only its primitive character.

## Rank-seven summand

Let $R=\mathbb Z_{(3)}$. The [fixed arithmetic and rational regular splitting](order-nine-even-defect-one.md#fixed-arithmetic-and-rational-decomposition) give

\[
k=r-s>0,\qquad s\ge b,\qquad
K_R=K^{(1)}\perp K^{(2)},
\qquad\operatorname{Gram}(K_R)=3C_1\perp9C_2,
\tag{6}
\]

where $C_1,C_2$ are unimodular over $R$, with $C_2$ of rank $b$. They also give a rational integral orthogonal splitting

\[
L_R=M_{\mathrm{reg}}\perp M',\qquad
M_{\mathrm{reg}}\cong R[C_9]^b,
\qquad (M')^\nu=K^{(1)}.
\tag{7}
\]

The complete [local module reduction](order-nine-defect-one-neighbor.md#local-module-classification) and [orthogonal decomposition](order-nine-defect-one-neighbor.md#orthogonal-decomposition) apply independently of the shift. They show that, after completion at three, $M'$ is an orthogonal sum of blocks

\[
A_3^a\perp N_7^p\perp D_{10}^{q},
\qquad q\text{ even},\qquad k=p+q,
\tag{8}
\]

where the $D_{10}$ summands are paired into orthogonal blocks $D_{10}^2$. Here $A_3$ has profile $(1,1,0)$, $N_7$ has profile $(1,0,1)$, and $D_{10}$ has profile $(2,1,1)$. The rank-seven block is the cyclic lattice

\[
N_7=\mathbb Z_3[z]/((z-1)\Phi_9(z)).
\]

The cited proof supplies a perfect invariant symmetric reference pairing for $N_7$, and uses integral orthogonalization to obtain (8) for the actual lattice form. Thus (8) supplies self-adjoint integral block projections, not merely a module direct sum.

Since $k$ is odd and $q$ is even, $p$ is positive and odd. Choose the orthogonal projection $P_3$ onto one $N_7$ block, extended by zero on the regular summand and every other block. Define

\[
S_3=\frac12(\nu+\nu^{-1})P_3.
\tag{9}
\]

Both factors commute, and $\nu^*=\nu^{-1}$. Since two is a unit at three, $S_3$ is an integral self-adjoint operator commuting with $\nu$. It vanishes on the regular summand and on the full rational $\Phi_3$ constituent. Its trace on the fixed line of $N_7$ is one. The trace of either $\nu$ or $\nu^{-1}$ on one $\Phi_9$ constituent is the sum of primitive ninth roots, which is zero. Therefore

\[
t_1(S_3)=1,\qquad t_3(S_3)=0,\qquad
t_9(S_3)=0,\qquad\operatorname{Tr}S_3=1.
\tag{10}
\]

Write $V_i$ for the rational $\Phi_i$ constituent. Here $t_i$ denotes its absolute trace, after extending scalars when necessary.

## Rational insertion and momentum

Use the [affine rational-realization argument](order-nine-fixed-trace.md#annihilating-the-fixed-space) to replace $S_3$ by a rational operator $S$. Impose the exact rational linear conditions

\[
S^*=S,\qquad S\nu=\nu S,\qquad
S|_{M_{\mathrm{reg}}\otimes\mathbb Q}=0,
\qquad S|_{V_3}=0,
\qquad t_1(S)=1,\qquad t_9(S)=0.
\tag{11}
\]

The displayed three-adic operator is a solution. A consistent affine system over $\mathbb Q$ has a rational point and a rational basis for its translation space, so its rational points are dense in its three-adic solution space. A sufficiently close rational solution preserves $L_R$. Thus

\[
S(L_R)\subset L_R,\qquad
t_3(S)=t_9(S)=0,\qquad\operatorname{Tr}S=1.
\tag{12}
\]

Exact idempotence and constant individual ninth-root traces are unnecessary. Only the absolute trace conditions in (12) enter the six-sector sum.

Put $Q(x)=B(x,x)/2$ and $q_S(x)=B(x,Sx)/2$. Equations (6)–(7) give

\[
K^*\otimes R=\tfrac13K^{(1)}\perp\tfrac19K^{(2)}.
\]

The operator preserves $K^{(1)}$ and annihilates $K^{(2)}$. For $\lambda\in K^*$ write $\lambda=\kappa_1/3+\kappa_2/9$ with $\kappa_i\in K^{(i)}$. Then

\[
q_S(\lambda)=\frac{B(\kappa_1,S\kappa_1)}{18}
\in\tfrac13R,
\tag{13}
\]

because the fixed pairing on $K^{(1)}$ has all its values in $3R$. In particular the six identical weighted momentum contributions have integral coefficients over $R$.

## Exact primitive sum

For the standard lift all six primitive momentum cosets are $K^*$. Define their common ordinary and weighted theta series by

\[
\Theta=\sum_{\lambda\in K^*}q^{Q(\lambda)},\qquad
\Theta_S=\sum_{\lambda\in K^*}q_S(\lambda)q^{Q(\lambda)}.
\tag{14}
\]

Let $\mathcal F(q)$ be the common oscillator product and $\rho_{\mathrm{osc}}$ its minimum. The defect is one. With ordinary normalization $q^{-n}$, write the inserted character in a primitive twist as

\[
A_u=q^{\rho_{\mathrm{osc}}-n}\mathcal F(q)
\left\{\Theta_S+\Theta\bigl(\delta_u(S)+\mathcal E_u(S;q)\bigr)\right\},
\qquad u\in(\mathbb Z/9)^\times.
\tag{15}
\]

Here $\delta_u$ is the vacuum anomaly and $\mathcal E_u$ the oscillator insertion ratio for the invariant Heisenberg quadratic state $a_S$. The [exact primitive formula](order-nine-defect-three-correction.md#exact-primitive-residue) is independent of the defect. With $\mathcal L(y)=\sum_{m\ge1}\sigma_1(m)y^m$, it gives

\[
\begin{aligned}
\sum_u\mathcal E_u
={}&6t_1(S)\mathcal L(q)
+t_3(S)\bigl(\mathcal L(q^{1/3})-3\mathcal L(q)\bigr)\\
&+\frac{t_9(S)}9
\bigl(\mathcal L(q^{1/9})-3\mathcal L(q^{1/3})\bigr),\\
\sum_u\delta_u
={}&\frac{t_3(S)}3+\frac{7t_9(S)}{27}.
\end{aligned}
\tag{16}
\]

For clarity, the sums use absolute constituent traces because primitive powers visit each primitive ninth-root frequency once, and each nonzero third-root frequency three times. They do not require the individual eigenspace traces of $S$ to coincide. The anomaly coefficient on a primitive ninth-root eigenspace is $\sum_{j\in\{1,2,4,5,7,8\}}j(9-j)/(4\cdot81)=7/27$.

Substituting (12) into (15)–(16) yields the exact identity

\[
\boxed{\sum_u A_u
=6q^{\rho_{\mathrm{osc}}-n}\mathcal F(q)
\bigl(\Theta_S+\Theta\mathcal L(q)\bigr).}
\tag{17}
\]

The ordinary theta and oscillator product have integral coefficients, and (13) implies $6\Theta_S\in R[[q^{1/9}]]$. Thus every coefficient of (17) lies in $R$. Fractional powers are allowed; coefficient extraction at the critical degree is well defined.

The [canonical type-zero convention](order-nine-primitive-sum.md#primitive-insertion-sum) identifies the full integer-weight part of each primitive twisted module with its selected constituent. Hence the constant coefficient of (17) is the sum of the six actual selected critical insertion traces. No factor $1/9$ or $1/3$ is introduced by this selection.

## Cube endpoint and conclusion

Let $F=L^{\nu^3}$ and $\pi_F=(1+\nu^3+\nu^6)/3$. After (5), momenta in either cube twist belong to $F^*=\pi_FL$. For $\lambda\in L$, commutation and self-adjointness give

\[
q_S(\pi_F\lambda)
=\frac16\sum_{j=0}^2 B(\lambda,S\nu^{3j}\lambda)
\in\tfrac13R.
\tag{18}
\]

The cube vacuum anomaly is $t_9(S)/18=0$. Oscillator frequencies have denominator at most three, and the eigenvalues of $S$ are integral over $R$ because $S$ preserves $L_R$. Hence all cube insertion eigenvalues lie in $\frac13\mathcal O$, where $\mathcal O$ is the integral closure of $R$ in a field containing the needed algebraic eigenvalues.

The cube fixed-label dimension is $k=t-b\ge3$. The [selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) supplies a factor

\[
3^{\lceil k/2\rceil-1}\ge3
\tag{19}
\]

on every fixed-momentum eigenspace. Nonfixed momentum orbits retain the full cube defect, at least $3^{\lceil k/2\rceil}\ge9$. These factors clear the denominator in (18) and the oscillator contribution, including $k=3$. Therefore each selected cube critical insertion trace belongs to $\mathcal O$.

The untwisted invariant critical insertion trace is integral by the [stable integral-lattice argument](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice). Combining it with (17) and (19), the total critical insertion trace belongs to $\mathcal O$. The quadratic primary identity and (12) give

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n
=\frac1{24}\dim W_n\in\mathcal O.
\tag{20}
\]

This number is rational, so it belongs to $\mathcal O\cap\mathbb Q=R$. Consequently $3\mid\dim W_n$. The [established factor eight](lattice-order-nine-projection.md#primitive-inserted-trace) proves (2).

## Completion and review

Within the fixed-Gram range $D=1$, $d_0=0$, $r>s$, the rank identity forces $k=r-s$ to be a positive multiple of three. The [even defect-one theorem](order-nine-even-defect-one.md#result) covers even $k$ for every actual shift. For odd $k$, the [neighbor theorem](order-nine-defect-one-neighbor.md#result) proves the Lin–Pei divisor when $h\notin K^*$, and (2) covers $h\in K^*$. Thus these three results give the Lin–Pei divisor for every actual shift in this fixed-Gram range. The exceptional pattern in the neighbor theorem remains subject to its stated weaker conclusion; this note does not strengthen that nontrivial-shift case.

The complete saved note has passed author, supervising literature, and normal-form review, covering all (1)–(20), torus conjugacy, the shift-independent orthogonal input, rational realization, the exact primitive frequency and anomaly sums, canonical selection, the cube endpoint, and the completion scope. The local-algebra reviewer and an independent focused reader also passed the full construction before assembly; the research lead passed a preliminary whole-file check. All twelve local links and the consecutive equation labels were checked. The imported local orthogonal decomposition has passed the research lead's whole-file, source, and exact-matrix review in the frozen neighbor note. This version is frozen for the research lead's final review. No universal VOA conclusion is inferred from this lattice-orbifold theorem.
