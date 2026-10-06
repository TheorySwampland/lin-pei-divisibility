# Stable neighbor for balanced order nine

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result. The Markdown style skill is applied. This note constructs actual stable unimodular neighbors of a balanced order-nine lattice. A diagonal neighbor has an exact factor $j$ in its lattice character throughout the branch $3\nmid n$. When the fixed rank is eight, a larger family of neighbors has the same property, and its complete theta average is determined. The finite Fourier projection isolates the remaining correlation, but the missing factor three for the original lattice remains unproved.

## Hypothesis and result

Let $L$ be positive definite, even, and unimodular of rank $24n$, with $n\ge1$. Let $\nu$ have exact order nine and characteristic polynomial

\[
\chi_\nu=\Phi_1^r\Phi_3^r\Phi_9^t,
\qquad r>0,\qquad t>r.
\tag{1}
\]

Assume that

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

is an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift. Assume that a Gram matrix of $K$ is $9G_0$, with $G_0$ integral and unimodular at three. These are the full hypotheses of the [balanced reduction](order-nine-balanced-quadratic.md), with the additional restriction $r>0$. For any positive even unimodular lattice $X$ of rank $24m$, write $Z_X=\Theta_X/\Delta^m=P_X(j)\in\mathbb Z[j]$, with the classical $j=E_4^3/\Delta$.

The established structural conclusions are

\[
\begin{gathered}
K=J(9),\qquad F=L^{\nu^3}=B(3),\qquad
B^\tau=J(3),\qquad \tau=\nu|_F,\\
r=8a,\qquad t=r+4c,\qquad n=3a+c,\qquad
a\ge1,\quad c>0,\quad c\equiv a\pmod3,
\end{gathered}
\tag{2}
\]

where $J,B$ are positive even unimodular of ranks $r,3r$, and $\tau$ also denotes the order-three isometry of $B$ obtained by rescaling. The original shift is conjugate away. Put $C=L\cap F_{\mathbb Q}^{\perp}$. Its action is pure $\Phi_9^t$, and the original unimodular gluing gives an equivariant anti-isometry

\[
\gamma:(A_F,q_F)\longrightarrow(A_C,-q_C),
\qquad A_F=F^*/F\cong B/3B.
\tag{3}
\]

There is a nonempty family of stable maximal singular subgroups $H\subset A_F$ whose actual inverse-image lattices satisfy

\[
\begin{gathered}
F_H=J\perp D_H,\qquad
L_H=F_H\perp C_H=J\perp D_H\perp C_H,\\
\operatorname{rank}D_H=2r,\qquad
\operatorname{rank}C_H=6t=24(n-a),\\
[L:L\cap L_H]=[L_H:L\cap L_H]=3^{3r/2}.
\end{gathered}
\tag{4}
\]

Every displayed lattice is positive and even; $J,D_H,C_H,L_H$ are unimodular. The extended action has the original rational profile, acts fixed-point-freely with order three on $D_H$, and is pure $\Phi_9^t$ on $C_H$. Its fixed lattice is $J$. Its standard lift has an actual canonical holomorphic orbifold $W_H$ satisfying

\[
24\mid\dim(W_H)_n.
\tag{5}
\]

For $r=8$, every member has $F_H\cong E_8^3$, and its ordinary lattice character satisfies

\[
Z_{L_H}=jP_{C_H}(j),\qquad P_{L_H}(0)=0,
\qquad j=E_4^3/\Delta.
\tag{6}
\]

Below, an additional actual neighbor $M_R$ realizes the diagonal of the residual theta vectors, with both neighbor indices $3^r$. Whenever $3\nmid n$, it satisfies $Z_{M_R}\in j\mathbb Z[j]$. The complete average over the $2240$ rank-eight choices of $H$ and an exact decomposition of the original theta series are proved.

None of these statements proves $27\mid P_L(0)-P_{L_H}(0)$ or $27\mid P_L(0)-P_{M_R}(0)$. The [balanced reduction](order-nine-balanced-quadratic.md#result) makes $27\mid P_L(0)$ equivalent to $24\mid\dim W_n$ for the original orbifold $W$; when $3\nmid n$, this is precisely its remaining Lin–Pei condition. That transfer remains unproved.

## Stable finite subgroup

The proved [equivariant finite classification](order-nine-cube-companion.md#equivariant-finite-form) identifies $B/3B$ with $r$ regular triples over $\mathbb F_3$, with ordinary bilinear form the dot product. If $Q(x)=x\cdot x$, its lattice quadratic numerator is $Q_B=\tfrac12Q=2Q$ over $\mathbb F_3$. Thus the discriminant forms, indexed using (3), are

\[
q_F=\frac{2Q}{3},\qquad q_C=-q_F=\frac Q3\pmod{\mathbb Z}.
\tag{7}
\]

They have the same singular subspaces. The factor one half and the complement sign distinguish these quadratic numerators from ordinary bilinear entries.

On a triple use $\tau(x_0,x_1,x_2)=(x_2,x_0,x_1)$, and put $u=(1,1,1)$, $v=(1,-1,0)$. Over $\mathbb F_3$, set

\[
\delta=\tau-1,\qquad N=\delta^2=1+\tau+\tau^2,\qquad
R=\operatorname{im}N.
\tag{8}
\]

The identities $Nx=(x_0+x_1+x_2)u$, $\tau u=u$, and $\tau v=v-u$ give

\[
\begin{gathered}
R=\bigoplus_{i=1}^r\mathbb F_3u_i=\ker\delta,\qquad \dim R=r,\\
R^\perp=\ker N=\operatorname{im}\delta,\qquad
\dim(R^\perp/R)=r.
\end{gathered}
\tag{9}
\]

The subspace $R$ is totally singular. The classes of the $v_i$ form a basis of $R^\perp/R$, with ordinary bilinear matrix $-I_r$. The residual quadratic numerator is $+\sum_i z_i^2$ on the $F$-side and $-\sum_i z_i^2$ on the $C$-side. The induced action of $\tau$ is the identity.

The residual form is split: in each block of four coordinates, $(1,1,1,0)$ and $(1,-1,0,1)$ are independent, singular, and orthogonal for either sign. Their direct sum over $r/4$ blocks has dimension $r/2$. For any maximal singular subspace $U\subset R^\perp/R$, let $H$ be its full inverse image. Then

\[
R\subset H=H^\perp,\qquad \dim H=3r/2,\qquad \tau H=H.
\tag{10}
\]

Stability follows from the identity action on the residual quotient. No canonical choice of $U$ is required.

## Actual overlattice and fixed lattice

Define

\[
F_H=\{x\in F^*:x+F\in H\},\qquad
C_H=\{y\in C^*:y+C\in\gamma(H)\}.
\tag{11}
\]

A singular discriminant subgroup gives an even integral overlattice, whose discriminant group is the subgroup's perpendicular quotient. Equation (10) therefore makes both lattices unimodular. Each index over its original lattice is $3^{3r/2}$. Equivariance and stability extend the original actions without changing their rational profiles.

The fixed-lattice calculation is global. Write $S_0=B^\tau=J(3)$. This fixed subgroup is primitive in $B$. Since $B$ is unimodular, restriction of integral linear forms to $S_0$ is surjective, giving

\[
\pi_{S_0}B=S_0^*,\qquad
NB=3\pi_{S_0}B=3S_0^*=S_0.
\tag{12}
\]

Here $N=1+\tau+\tau^2$ denotes the integral norm operator, whose reduction is (8). The final equality uses $S_0=J(3)$ and unimodularity of $J$. Reducing (12) modulo $3B$ shows that the image of $S_0$ is exactly $R$. This does not assert a global splitting into the local regular triples.

In the scaled Euclidean realization $F^*=(1/\sqrt3)B$, its entire fixed lattice is $(1/\sqrt3)S_0\cong J$. Its labels lie in $R\subset H$, so

\[
F_H^\tau=J.
\tag{13}
\]

The unimodular sublattice $J$ splits orthogonally from the integral lattice $F_H$. Its complement $D_H$ is positive even unimodular of rank $2r$, with a fixed-point-free order-three action. Its order is exactly three because $r>0$. The pure $\Phi_9^t$ action on $C_H$ has order exactly nine because $t>0$.

Put $M=F\perp C$. Modulo $M$, the original lattice is the graph of $\gamma$ on $A_F$, and $L_H$ is $H\oplus\gamma(H)$. Their intersection is the graph of $\gamma|_H$. The three subgroup orders are $3^{3r}$, $3^{3r}$, and $3^{3r/2}$, respectively. This proves both indices and all lattice assertions in (4).

## Actual orbifold reference

The [balanced shift argument](order-nine-balanced-quadratic.md#local-splitting-and-shift) conjugates the original $g$ to a standard lift. The extended action on $L_H$ has the same oscillator profile and zero fixed momentum available. Its odd-order standard lift has order nine and the same primitive conformal minimum

\[
\rho=\frac{3r+7t}{27},
\]

so it retains type zero. Every nonidentity power moves the pure $\Phi_9^t$ component and has positive oscillator energy. The same cyclic-orbifold existence theorem used in the [actual cube companion](order-nine-cube-companion.md#actual-gluing) supplies $W_H$.

Choose the standard lift on $V_{L_H}=V_J\otimes V_{D_H\perp C_H}$ with identity action on $V_J$. Every twisted sector retains the holomorphic factor $V_J$, as does its selected subspace. Since $J$ has positive rank and is unimodular, there are $x,y\in J$ with $(x,y)=1$: take a primitive $x$ and represent an integral functional taking value one on it. Their commuting Heisenberg zero modes are semisimple and have integral joint charges in every sector. The [intrinsic integral-current criterion](voa-route.md#integral-charge-torus-criterion) gives (5).

This provides an actual satisfying reference. Both the cube-fixed lattice and the fixed lattice have changed, so the nonidentity twining characters need not agree with the original ones. The exact character comparison for the earlier cube-fixed companion cannot be applied to $L_H$.

## Rank-eight consequence and boundary

Assume $r=8$. Then $a=1$, $J\cong E_8$, and $n=3+c$ with $c>0$, $c\equiv1\pmod3$. The [rank-sixteen classification](../msg/2026-10-06-rank16-swap-review.md#underlying-lattice) leaves $E_8^2$ and $D_{16}^+$ for $D_H$. Every automorphism of $D_{16}^+$ preserves its $D_{16}$ root system and is a signed coordinate permutation. An order-three signed permutation has coordinate cycles of length one or three. Since $16\equiv1\pmod3$, at least one coordinate is a one-cycle, whose sign must be positive. Its vector $2e_i\in D_{16}$ is nonzero and fixed. Thus $D_{16}^+$ cannot support the required fixed-point-free action, and

\[
D_H\cong E_8^2,\qquad F_H\cong E_8^3,\qquad
\Theta_{F_H}=E_4^3.
\tag{14}
\]

Since $C_H$ has rank $24(n-1)$, its lattice character is $P_{C_H}(j)\in\mathbb Z[j]$. Dividing the product theta series by $\Delta^n=\eta^{24n}$ proves (6). The zero is a constant coefficient in the polynomial variable $j$, not a constant coefficient in the $q$-expansion or a vanishing orbifold critical dimension.

The original $B$ need not be $E_8^3$ merely from its fixed-lattice condition. The primary [Höhn–Mason classification, Table 1 row 22 and the cyclic-subgroup table in Section 4](https://arxiv.org/html/1505.06420#S4) records an actual order-three Leech-lattice isometry with fixed rank eight and genus $3^{+8}$. These two entries were directly checked in the [narrow arithmetic review](../msg/2026-10-06-arithmetic-balanced-neighbor-review.md#narrow-primary-source-check).

The scaling inference uses all eight Smith factors being three: a Gram matrix is $G=3G_1$, where $G_1$ is integral of determinant one. Its diagonal is even because that of $G$ is even and three is odd. Hence $G_1$ is positive even unimodular of rank eight and represents $E_8$. This gives an actual pair with $B$ Leech and $B^\tau=E_8(3)$. It does not construct an ambient balanced order-nine $L$ for that pair, and it does not affect (14) for the new $F_H$.

## Complete rank-eight incidence

Continue with $r=8$. Put $A=A_F\cong\mathbb F_3^{24}$, $V=R^\perp/R$, and let $\pi:R^\perp\to V$. Write $\bar Q$ for its induced quadratic numerator. Let $\mathcal H$ contain the inverse images of all maximal singular four-spaces in the split eight-dimensional space $V$, including both families.

Write a split space of dimension $2d$ as $\mathbb F_3^d\oplus\mathbb F_3^d$ with quadratic form $x\cdot y$. It has $3^d+(3^d-1)3^{d-1}$ singular vectors, so its singular-line count is

\[
s_d=\frac{(3^d-1)(3^{d-1}+1)}2.
\]

A singular line has a split perpendicular quotient of dimension $2d-2$: choose a hyperbolic partner and remove that hyperbolic plane. If $M_d$ counts maximal singular $d$-spaces, line incidence gives

\[
M_0=1,\qquad
M_d\frac{3^d-1}{2}=s_dM_{d-1},\qquad
M_d=(3^{d-1}+1)M_{d-1}.
\tag{15}
\]

Thus $M_1=2$, $M_2=8$, $M_3=80$, and $M_4=2240$. The initial two counts both axes of a hyperbolic plane, so both families are included. For a fixed totally singular $k$-space, its perpendicular quotient gives $N_k=M_{4-k}$. Therefore

\[
N_0=2240,\qquad N_1=80,\qquad N_2=8.
\tag{16}
\]

For original labels $a,b\in A$, the exact incidence kernel is

\[
\sum_{H\in\mathcal H}\mathbf1_H(a)\mathbf1_H(b)
=\begin{cases}
N_{\dim\langle\pi(a),\pi(b)\rangle},
&a,b\in R^\perp\text{ and }\langle\pi(a),\pi(b)\rangle
\text{ is totally singular},\\
0,&\text{otherwise}.
\end{cases}
\tag{17}
\]

Containment of both labels is exactly containment of their residual span, of dimension zero, one, or two. In odd characteristic the test is that both residual vectors are singular and mutually orthogonal.

## Exact theta average

Index both theta vectors by $a\in A$ using the original gluing: let $f_a$ be the theta series of the corresponding $F$-coset, and $c_a$ that of the corresponding $C$-coset under $\gamma$. Then $\Theta_L=\sum_{a\in A}f_ac_a$. For $v\in V$, define

\[
F_v=\sum_{\substack{a\in R^\perp\\\pi(a)=v}}f_a,\qquad
C_v=\sum_{\substack{a\in R^\perp\\\pi(a)=v}}c_a.
\tag{18}
\]

The complete average is

\[
\begin{aligned}
\mathcal S
&=\sum_{H\in\mathcal H}\Theta_{F_H}\Theta_{C_H}\\
&=\sum_{\substack{v,w\in V\\\langle v,w\rangle\text{ totally singular}}}
N_{\dim\langle v,w\rangle}F_vC_w.
\end{aligned}
\tag{19}
\]

No original label outside $R^\perp$ contributes. These terms are products of fiber sums, not products restricted to equal original labels. Single incidence and (14) give

\[
\begin{gathered}
\sum_H\Theta_{C_H}
=2240C_0+80\sum_{\substack{v\ne0\\\bar Q(v)=0}}C_v
=80\left(\sum_{\bar Q(v)=0}C_v+27C_0\right),\\
\mathcal S=80E_4^3\left(\sum_{\bar Q(v)=0}C_v+27C_0\right),\qquad
\sum_{\bar Q(v)=0}F_v+27F_0=28E_4^3.
\end{gathered}
\tag{20}
\]

The last identity follows by summing $\Theta_{F_H}=E_4^3$ over all $2240$ members and dividing by $80$. As a lattice-character identity,

\[
\boxed{\frac{\mathcal S}{\Delta^n}
=j\sum_{H\in\mathcal H}P_{C_H}(j)\in j\mathbb Z[j].}
\tag{21}
\]

Integrality of each polynomial follows from full-level modularity and its integral Fourier expansion, by successively subtracting powers of $j=q^{-1}+744+\cdots$. Thus the average has polynomial constant exactly zero. The balanced formula for the original orbifold is not being applied to these neighbors.

## Actual orbit congruence

Let $F_R,C_R$ be the even overlattices given by adjoining $R,\gamma(R)$. Their discriminant module is $V$, and (18) gives their discriminant-coset theta series. The proof of (12)–(13) also gives $F_R^\tau=J$. Every fixed vector of $F_R^*$ lies in $J\otimes\mathbb Q$ and pairs integrally with $J$, so $J^*=J$ gives $(F_R^*)^\tau=J$.

The residual action is the identity. Every nonfixed vector of $F_R^*$ therefore has an orbit of length three within its residual coset, and all fixed vectors lie in the zero coset. On $C_R^*$, pure $\Phi_9^t$ implies that the cube fixes no nonzero vector, so every nonzero vector has an orbit of length nine within its residual coset. Hence

\[
\begin{gathered}
F_v\equiv0\pmod3\quad(v\ne0),\qquad F_0\equiv\Theta_J\pmod3,\\
C_v\equiv0\pmod9\quad(v\ne0),\qquad C_0\equiv1\pmod9.
\end{gathered}
\tag{22}
\]

These are coefficientwise congruences in $\mathbb Z[[q^{1/3}]]$. In particular $F_vC_w$ is divisible by $27$ when $v,w\ne0$. The original contribution $\sum_{\pi(a)=v}f_ac_a$ correlates the labels within one fiber; it is not $F_vC_v$. Equation (22) does not itself give another factor three for that original contribution.

## Actual diagonal neighbor

The following construction works for every $r$ in (2). Use $V=R^\perp/R$ and the fiber sums (18) for this general rank. Identify $A_C$ with the opposite form on $A=A_F$ using $\gamma$, and define

\[
G_R=\{(a,b)\in R^\perp\oplus R^\perp:b-a\in R\}
\subset A\oplus A^-.
\tag{23}
\]

Writing $b=a+s$ with $s\in R$ shows that $G_R$ has dimension $2r+r=3r$. It is totally singular because $q_A(a)-q_A(a+s)=-b_A(a,s)-q_A(s)=0$. It is stable under the original action. Thus it is maximal singular and defines an actual positive even unimodular overlattice $M_R$ of $F\perp C$, with the same rational profile.

Its intersection with the original diagonal graph consists of $(a,a)$ for $a\in R^\perp$, of dimension $2r$. Since both full subgroups have dimension $3r$,

\[
[L:L\cap M_R]=[M_R:L\cap M_R]=3^r.
\tag{24}
\]

A fixed vector has zero rational $C$-component and lies in $(F^*)^\tau=J$. Conversely every such vector has first label in $R$, so the pair of labels $(a,0)$ belongs to $G_R$. Therefore

\[
M_R^\nu=J,\qquad M_R=J\perp E_R,
\tag{25}
\]

where $E_R$ is positive even unimodular. This is an actual orthogonal splitting. Summing the original cosets in (23) gives

\[
\Theta_{M_R}=\sum_{v\in R^\perp/R}F_vC_v.
\tag{26}
\]

There is no normalization factor in (26). Intrinsically, use the embedded fixed lattice $J$ above, so that $K=3J$, and put

\[
L_0=\{x\in L:(x,J)\subset\mathbb Z\}.
\]

The discriminant condition for $L_0$ is $a\in R^\perp$ on the original graph. Adjoining $J$, whose labels are exactly $R$ on the first side, therefore gives $M_R=L_0+J$. In particular this diagonal neighbor is determined by the actual fixed-lattice embedding.

The polynomial factorization holds throughout the remaining target branch. Write $r=8a$. The two factors of (25) have theta weights $4a$ and $4(3n-a)$. Their integral triangular expansions are

\[
\begin{aligned}
\Theta_J
&=\sum_{i=0}^{\lfloor a/3\rfloor}d_iE_4^{a-3i}\Delta^i,\\
\Theta_{E_R}
&=\sum_{k=0}^{\lfloor(3n-a)/3\rfloor}
e_kE_4^{3n-a-3k}\Delta^k,
\qquad d_i,e_k\in\mathbb Z.
\end{aligned}
\tag{27}
\]

These are the standard bases in weights divisible by four: the identity $E_6^2=E_4^3-1728\Delta$ gives spanning, and the distinct leading terms $q^i$ give independence and integrality by successive subtraction. If $3\nmid a$, then

\[
\left\lfloor\frac a3\right\rfloor+
\left\lfloor\frac{3n-a}{3}\right\rfloor=n-1.
\]

Every product term in (27) consequently has total $\Delta$-degree at most $n-1$ and contains at least $E_4^3$. The balanced relations give $n\equiv c\equiv a\pmod3$, so $3\nmid a$ is equivalent to $3\nmid n$. Therefore

\[
3\nmid n\quad\Longrightarrow\quad
Z_{M_R}=jQ_R(j),\qquad Q_R\in\mathbb Z[j],
\qquad P_{M_R}(0)=0.
\tag{28}
\]

For $r=8$, this reduces to $\Theta_J=E_4$ and the complementary basis $E_4^{3n-1-3k}\Delta^k$, every term of which contains $E_4^2$. Equation (28) supplies no modulo-$27$ comparison with $L$. No zero-constant assertion is needed or made here for $3\mid n$.

## Finite Fourier projection and remaining comparison

Continue with general $r=8a$ in (2), so $|A|=3^{3r}$ and $|R|=3^r$. On functions on $A$, define

\[
(P_Rf)(x)=\frac{\mathbf1_{R^\perp}(x)}{3^r}
\sum_{s\in R}f(x+s).
\tag{29}
\]

Translation averaging over $R$ and multiplication by $\mathbf1_{R^\perp}$ are commuting symmetric idempotents, since $R\subset R^\perp$. Their product $P_R$ is the symmetric idempotent onto functions supported on $R^\perp$ and constant on its $R$-cosets. Its image has dimension $3^r$.

For the normalized finite Fourier transform

\[
(\mathcal Ff)(x)=3^{-3r/2}\sum_{a\in A}
e^{-2\pi i b_A(a,x)}f(a),
\tag{30}
\]

character orthogonality exchanges the two factors of $P_R$, proving $\mathcal FP_R=P_R\mathcal F$. Multiplication by $e^{2\pi i q_A(x)}$, the Weil $T$-operator, also commutes with $P_R$, because $q_A(x+s)=q_A(x)$ on $R^\perp$. These statements hold with opposite phases on the dual theta vector. The operator commutes with $\tau$, which preserves $R$, $R^\perp$, and the quadratic form.

Every $\mathbf1_H$ lies in $\operatorname{im}P_R$. In fact $\mathcal F\mathbf1_H=3^{-3r/2}|H|\mathbf1_{H^\perp}=\mathbf1_H$. Thus every neighbor theta sum is unchanged by projecting its theta vector. Finite Fourier transformation does not turn these probes into probes of $\ker P_R$, which has dimension $3^{3r}-3^r$ and is preserved by the Weil operators and $\tau$.

Set $f_\perp=f-P_Rf$, $c_\perp=c-P_Rc$, and use the ordinary bilinear pairing $\langle f,c\rangle=\sum_af_ac_a$. Symmetry and idempotence give

\[
\boxed{\Theta_L
=\frac1{3^r}\sum_{v\in V}F_vC_v
+\langle f_\perp,c_\perp\rangle
=3^{-r}\Theta_{M_R}+\langle f_\perp,c_\perp\rangle.}
\tag{31}
\]

The factor $3^{-r}$ comes from the $3^r$ original labels in each fiber; it is $3^{-8}$ when $r=8$. The complementary pairing retains both labels outside $R^\perp$ and variation within each fiber. The rank-eight average (19), including its finite Fourier transforms, supplies no value for it.

The actual diagonal neighbor makes this last statement more precise. Dividing (31) by $\Delta^n$ gives

\[
P_\perp(j):=\frac{\langle f_\perp,c_\perp\rangle}{\Delta^n}
=P_L(j)-3^{-r}P_{M_R}(j)\in\mathbb Z[1/3][j].
\tag{32}
\]

When $3\nmid n$, equation (28) gives $P_\perp(0)=P_L(0)\in\mathbb Z$. Thus the missing condition is exactly $27\mid P_\perp(0)$. The other coefficients of $P_\perp$ need not be integral. Equivalently, $3^rP_\perp\in\mathbb Z[j]$ has constant coefficient requiring divisibility by $3^{r+3}$; clearing the denominator does not supply that divisibility.

For $r=8$, the incidence counts satisfy $N_0\equiv N_1\equiv N_2\equiv8\pmod9$, and the marginal products satisfy (22). These facts concern retained data. Establishing the transfer requires further control of the original correlation or another integral identity. Because the rational projection contains a denominator $3^r$, its invariant-space decomposition is not an integral impossibility theorem. No actual counterexample or new divisibility theorem for the original balanced family is asserted.

## Review

The finite construction and actual $L_H$ were independently checked in the [complete neighbor review](../msg/2026-10-06-square-balanced-neighbor-review.md) and the [arithmetic review](../msg/2026-10-06-arithmetic-balanced-neighbor-review.md); the latter includes the narrow primary-source check. The [complete incidence count](../msg/2026-10-06-beta-order-nine-r8-incidence.md) and [theta-average review](../msg/2026-10-06-glue-order9-neighbor-average-review.md) independently check the counts, single-incidence identities, Fourier projection, and actual orbit congruences.

The assembled source, including all thirty-two equations, the actual diagonal neighbor, and the general-parameter polynomial factorization, passed the [independent formal review](../msg/2026-10-06-beta-balanced-neighbor-formal-review.md), the [supervising arithmetic review](../msg/2026-10-06-arithmetic-balanced-neighbor-formal-review.md), and the [research lead's complete review](../msg/root-balanced-neighbor-whole-review-2026-10-06.md). An additional focused reader independently passed the complete formal source. The author read back the complete final saved version. Final author, independent, supervisory, and research-lead mathematical status: **PASS**. This note is frozen with $27\mid P_\perp(0)$ explicitly unresolved in the target branch. No frozen predecessor proof or certificate was changed.
