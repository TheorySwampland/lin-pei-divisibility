# Order-nine primitive-sector sum

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note completes the defect-nine case with excess fixed rank by summing the six primitive sectors before testing integrality. No predecessor note is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$. Let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h\in K\otimes\mathbb Q,
\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s,
\qquad D=3^e
\]

for its rational profile and primitive twisted defect. Then the canonical holomorphic orbifold $W$ satisfies

\[
\boxed{D\ge9\quad\Longrightarrow\quad24\mid\dim W_n.}
\tag{1}
\]

There is no conformal-weight cutoff and no restriction on the actual allowed fixed shift. Let $d_0$ denote the rank modulo three of a Gram matrix of $K$. The [smaller-defect shift theorem](order-nine-small-defect-shift.md#result) already proves (1) when $d_0>0$. The proof below treats the remaining case

\[
d_0=0,\qquad B(K,K)\subset3\mathbb Z.
\tag{2}
\]

The same proof also gives $24\mid\dim W_n$ when $r=s$, $d_0=0$, $D\ge9$, and the commuting integral trace ideal at three is $\mathbb Z_3$. In this supplementary case a unit-trace operator is an explicit hypothesis.

There is also a defect-three conclusion without any comparison between $r$ and $s$:

\[
D\ge3,\qquad
d_0=1\ \text{or}\ \bigl(d_0=2\text{ and }3h\in K^*\bigr)
\quad\Longrightarrow\quad24\mid\dim W_n.
\]

Its proof is given below.

## Integral operator and cyclotomic trace

Put $R=\mathbb Z_{(3)}$. Since $r\ne s$, the [local trace classification](order-nine-fixed-trace.md#result), together with its rational-realization argument, supplies a rational operator $S$ such that

\[
S^*=S,\qquad S\nu=\nu S,\qquad
S(L\otimes R)\subset L\otimes R,
\qquad \operatorname{Tr}S\in R^\times.
\tag{3}
\]

In the supplementary balanced case, the assumed trace ideal supplies the same operator by symmetrization and rational realization.

Set $q_S(x)=B(x,Sx)/2$, and let $V_3,V_9$ denote the rational $\Phi_3,\Phi_9$ constituents. Write

\[
t_3=\operatorname{Tr}(S|_{V_3}),\qquad
t_9=\operatorname{Tr}(S|_{V_9}).
\]

The intersections of these rational constituents with the local lattice are $S$-stable full lattices, so $t_3,t_9\in R$. In fact

\[
\boxed{t_9\in3R.}
\tag{4}
\]

To see this, complete at three. The lattice

\[
M_9=(L\otimes\mathbb Z_3)\cap(V_9\otimes\mathbb Q_3)
\]

is free over the DVR $\mathcal O_9=\mathbb Z_3[\zeta_9]$. The operator $S$ is an $\mathcal O_9$-linear endomorphism of $M_9$, so its relative matrix trace belongs to $\mathcal O_9$. The absolute field traces of the basis $1,\zeta_9,\ldots,\zeta_9^5$ are $6,0,0,-3,0,0$. Therefore its absolute trace belongs to $3\mathbb Z_3$. Since $t_9$ is rational, this proves (4).

Let $\mathcal O$ be the integral closure of $R$ in an algebraic field containing the eigenvalues of $S$ and the finite-order sector eigenvalues. The operator eigenvalues are integral over $R$ by (3).

## Common primitive character

The odd-order standard-lift convention gives $v=9h\in K$. Equation (2) implies

\[
3h=v/3\in K^*.
\tag{5}
\]

For every $a\in(\mathbb Z/9)^\times$, the $g^a$-twisted momenta form $K^*-ah$, up to the harmless global sign convention for the shift. All six cosets agree with $K^*-h$ up to sign, by (5). Consequently both series

\[
\Theta(q)=\sum_{\beta\in K^*-h}q^{Q(\beta)},\qquad
\Theta_S(q)=\sum_{\beta\in K^*-h}q_S(\beta)q^{Q(\beta)}
\tag{6}
\]

are common to the six primitive sectors. Here $Q(x)=B(x,x)/2$, and the weighted equality uses $q_S(-\beta)=q_S(\beta)$.

The fixed discriminant has exponent dividing nine. Thus $9\beta\in K$ for every momentum in (6). Since $S$ preserves $K\otimes R$, equation (2) gives

\[
q_S(9\beta)\in3R,
\qquad\Theta_S\in\tfrac1{27}R[[q^{1/81}]].
\tag{7}
\]

Only this denominator bound is used; the displayed fractional-power ring may be larger than necessary.

The rational characteristic polynomial of $\nu^a$ is the same for every primitive $a$. Hence the uninserted oscillator product $\mathcal F(q)$, oscillator minimum $\rho_{\mathrm{osc}}$, and defect $D$ are also common. With ordinary character normalization $q^{-n}$, all six uninserted twisted characters equal

\[
H_a=Dq^{\rho_{\mathrm{osc}}-n}\mathcal F(q)\Theta(q).
\tag{8}
\]

The standard-lift and character conventions are those in [Gemünden–Keller, Theorems 3.3, 3.7–3.8 and Corollary 3.4](https://arxiv.org/html/1802.10581v1). The shifted momentum coset is stated for arbitrary unimodular $L$ in [Möller–Scheithauer, Section 2.2, printed p. 7](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf#page=7). A primitive power has the same fixed lattice $K$, and the corresponding power of the standard lift is trivial on $K$, so (8) introduces no extra momentum shift.

## Primitive insertion sum

Let $a_S$ be the invariant Heisenberg quadratic state associated with $S$. Denote its twisted vacuum anomaly in the $a$-th primitive sector by $\delta_a(S)$, and its oscillator insertion ratio by $\mathcal E_a(q)$. The ordinary inserted character is

\[
A_a=Dq^{\rho_{\mathrm{osc}}-n}\mathcal F(q)
\left\{\Theta_S(q)+\Theta(q)\bigl(\delta_a(S)+\mathcal E_a(q)\bigr)\right\}.
\tag{9}
\]

Every oscillator frequency lies in $\frac19\mathbb Z$, and every operator eigenvalue lies in $\mathcal O$. Therefore

\[
\mathcal E_a(q)\in\tfrac19\mathcal O[[q^{1/9}]].
\tag{10}
\]

No bound on an individual vacuum anomaly is needed. For a $\nu$-eigenvalue $e^{2\pi i u}$, its contribution is its $S$-trace times $\{au\}(1-\{au\})/4$. Summing over the six primitive $a$ gives zero for fixed eigenvalues, $1/3$ for either primitive third root, and $7/27$ for each primitive ninth root. The last value follows from

\[
\frac{1}{4\cdot81}\sum_{b\in\{1,2,4,5,7,8\}}b(9-b)
=\frac{84}{324}=\frac7{27}.
\]

Thus

\[
\boxed{\sum_{a\in(\mathbb Z/9)^\times}\delta_a(S)
=\frac{t_3}{3}+\frac{7t_9}{27}.}
\tag{11}
\]

Combining (7)–(11), the total primitive insertion is

\[
\sum_a A_a
=Dq^{\rho_{\mathrm{osc}}-n}\mathcal F(q)
\left\{6\Theta_S+
\Theta\left(\frac{t_3}{3}+\frac{7t_9}{27}+\sum_a\mathcal E_a\right)\right\}.
\tag{12}
\]

Every coefficient of this sum lies in $\mathcal O$ when $D\ge9$. Indeed $6D/27\in R$ clears the momentum denominator, $D/9\in R$ clears every oscillator denominator, and (4) makes $D(t_3/3+7t_9/27)$ integral over $R$.

For type-zero order nine, the full integer-weight part of a primitive twisted module is precisely its canonical selected constituent: the canonical action of $g^a$ equals $e^{2\pi iL_0}$, and $a$ is invertible modulo nine. Therefore the constant coefficient of (12) is the sum of the six actual selected critical insertion traces. No averaging denominator occurs. The canonical action convention follows from [EMS, Theorem 5.13](https://arxiv.org/html/1507.08142v3).

## Cube sector and conclusion

Write $A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b$ and $w=r-s$. Equation (2) gives $a_1+b=r$. The defect formulas yield

\[
2e=s+t-(a_1+2b),\qquad
k=t-b=2e+w\ge7,
\tag{13}
\]

since $e\ge2$ and the rank identity implies $w\in3\mathbb Z_{>0}$. In the supplementary balanced case $w=0$ and $k=2e\ge4$. Here $k$ is the fixed dimension of the induced order-three action on the cube's finite symplectic label group.

Put $F=L^{\nu^3}$ and $\pi_F=(1+\nu^3+\nu^6)/3$. Since $L$ is unimodular, a cube momentum can be written $\beta=\pi_F\lambda-av/3$, with $\lambda\in L$ and $a=1$ or $2$. Commutation and self-adjointness give

\[
q_S(\pi_F\lambda)=\frac16\sum_{j=0}^2 B(\lambda,S\nu^{3j}\lambda)\in\tfrac13R.
\]

The cross term is $-aB(\lambda,Sv)/3\in\frac13R$. Equation (2) also gives $q_S(v)\in3R$, so the remaining term $a^2q_S(v)/9$ belongs to $\frac13R$. Thus $q_S(\beta)\in\frac13R$. The cube anomaly is $t_9/18\in\frac13R$ by (4), and its oscillator frequencies have denominator at most three. All insertion eigenvalues therefore lie in $\frac13\mathcal O$.

The [selected cube multiplicity theorem](lattice-order-nine-shift-quadratic.md#selected-cube-multiplicity) gives a factor $3^{\lceil k/2\rceil-1}\ge3$ on every fixed-momentum eigenspace. Nonfixed momentum orbits retain the full cube defect, whose dimension is at least $3^{\lceil k/2\rceil}\ge9$. Hence each selected cube critical insertion trace belongs to $\mathcal O$, in both the main and supplementary cases.

The untwisted invariant insertion trace is integral by the stable-lattice argument in the [shifted quadratic theorem](lattice-order-nine-shift-quadratic.md#untwisted-invariant-lattice). Its primary weight-two identity gives

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n.
\tag{14}
\]

The primitive sum, both cube traces, and the untwisted trace lie in $\mathcal O$. The right side of (14) is rational, so it lies in $\mathcal O\cap\mathbb Q=R$. Since $\operatorname{Tr}S$ is a unit at three, $3\mid\dim W_n$. The established divisor eight proves the supplementary balanced conclusion and completes (1) under (2); the smaller-defect shift theorem supplies the other fixed-Gram ranks for $r>s$.

## Fixed unit part at defect three

For this section allow any rational profile $(r,s,t)$, with the same actual order-nine and type-zero assumptions, and suppose $d_0\in\{1,2\}$. Use the rational orthogonal splitting from [the smaller-defect shift theorem](order-nine-small-defect-shift.md#fixed-unit-part),

\[
K\otimes R=U_R\perp K_1,
\qquad \operatorname{rank}U_R=d_0,
\qquad \det U_R\in R^\times,
\qquad B(K_1,K_1)\subset3R.
\]

Write $v_U=P_Uv$, where $v=9h$ and $P_U$ is the rational orthogonal projection. The actual type-zero norm congruence proved there gives $Q(v)\in3\mathbb Z$, hence $Q(v_U)\in3R$. If $d_0=1$, its nondegenerate rank-one quadratic form modulo three forces $v_U\in3U_R$. If $d_0=2$, the condition $3h=v/3\in K^*$ is equivalent to $v_U\in3U_R$: the complement $K_1$ already pairs into $3R$, while the form on $U_R$ is unimodular. The local pairing condition is global because $B(v/3,K)\subset\frac13\mathbb Z$ has no denominator at any other prime. Thus the condition has no dependence on the chosen unit complement.

In both cases take $S=P_U$. It has unit trace $d_0$, preserves $L\otimes R$, and is supported on the fixed space. All twisted anomalies vanish and its oscillator frequencies are integral. Also $3h\in K^*$, so the six primitive ordinary and weighted momentum series again coincide up to sign.

For a primitive momentum $\beta\in K^*-ah$, its projection to $U_R\otimes\mathbb Q$ belongs to $\frac13U_R$: projection of $K^*$ lies in $U_R$, and $v_U\in3U_R$. Therefore $q_S(\beta)\in\frac19R$. The six identical momentum contributions have total multiplicity $6D$, which clears this denominator already for $D\ge3$. Their oscillators are integral individually, so the primitive aggregate is integral.

For a cube momentum $\beta=\pi_F\lambda-av/3$, with $a=1$ or $2$,

\[
P_U\beta=P_U\lambda-av_U/3\in U_R.
\]

Hence every cube insertion eigenvalue is integral before selection. Restricting to the selected subspace introduces no denominator, so no lower bound on $k$ is needed. The untwisted integral trace and (14) now give $3\mid\dim W_n$; the established divisor eight proves the stated defect-three conclusion.

## Scope and review

The common character factor in (8) is essential: it lets the vacuum anomalies be summed before coefficient extraction. The argument does not assert that every individual primitive critical trace is integral. Primitive defect one, and defect-three cases outside the stated fixed-unit criterion, remain outside these conclusions. The balanced case whose local trace ideal is divisible by three is also not settled here.

The author, supervising literature agent, and two independent reviewers passed the complete saved note, including the common character factor, cyclotomic trace divisibility, anomaly sum, primitive selection, balanced supplement, and assembled defect-three corollary. The source checks reopened the standard-lift conventions, the twisted-module formula for arbitrary unimodular lattices, and the canonical type-zero projection. The fixed-unit corollary also received separate review from the shifted-quadratic author and its local-adjoint reviewer. Final review status: **PASS**. The proof is algebraic and requires no numerical certificate.
