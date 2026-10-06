# Rank-six extension and anticommuting trace

For the canonical Pauli action and every positive even $n$, an actual strongly rational holomorphic magnetic extension of $V_{D_{24n}^+}^{C_2^6}$ exists for every coherent anomaly-trivialization class. These classes form a torsor for $(C_2)^{15}$. Every actual twisted trace whose two Pauli lifts anticommute is zero on each conformal-weight space, for every scalar normalization. This covers all $2016$ ordered pairs with $B(v,w)=1$, including every combination of quadratic types.

This is the newly authorized physical gate after the [frozen Spin and anomaly result](fusion-extraspecial-eight-spin-anomaly-gate-2026-10-06.md). That result and its proofs are unchanged. The present note constructs the extension and the actual intertwiners needed for these zero traces. It does not compute the current algebra or compare spectral sections, String data, or commuting mixed subgroups.

## Frozen input and notation

Let $R=(\mathbb R^2)^{\otimes3}$ be the real Pauli representation of $G=2_+^{1+6}$, with central parity $t=-I_8$. Put

\[
A=G/\langle t\rangle\cong C_2^6,
\qquad N=24n,\qquad r=12n,
\qquad L=D_N^+=D_N\cup(s_L+D_N),
\quad s_L=\tfrac12(1^N).
\]

Use the canonical Spin lift obtained from the complex representation $E=(R\otimes\mathbb C)^{\oplus3n}$ into $SU(N)$. Its positive-parity GSO action gives the faithful actual $A$ action on $V=V_L$. Denote the automorphism at $v$ by $g_v$. The quadratic form and its polarization are

\[
q(x,z)=\sum_i x_i z_i,\qquad
B(v,w)=q(v+w)+q(v)+q(w).
\]

The frozen gate proves that the full quotient anomaly is zero for the present canonical lift and even $n$. It also gives the actual twisted minima

\[
\rho(M_v)=
\begin{cases}
3n/4,&q(v)=1,\\
3n/2,&q(v)=0,\ v\ne0,
\end{cases}
\tag{1}
\]

where $M_v$ is the unique irreducible $g_v$-twisted $V$-module. In particular, all nonidentity twisted modules have strictly positive minimum for every allowed $n$; since $n\ge2$, their minima are at least $3/2$.

## Fixed point and positivity

Set $U=V^A$. The seed is a positive-definite even unimodular lattice VOA, and $A$ is finite solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) gives regularity, simplicity, and self-contragredience of $U$; its weight-zero space is the inherited vacuum line. Thus $U$ is strongly rational and of CFT type.

Choose one coherent trivialization of the zero anomaly. [Gannon–Riesen, Theorem 3.1 and its following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify the braided category of $U$-modules with $\mathcal Z(\operatorname{Vec}_A)$. Its $64^2=4096$ simple objects are invertible and have labels

\[
M_{(v,\chi)},\qquad v\in A,\quad \chi\in\widehat A.
\]

Each appears once in the restriction of the corresponding actual $M_v$. This conclusion uses the actual fixed-point VOA, whose regularity has just been verified.

Every nonvacuum simple $U$-module has positive conformal weight. For $v\ne0$, this follows from (1). For $v=0$ and $\chi\ne1$, the summand lies in $V$ and excludes its unique vacuum, so its weight is at least one. This checks positivity for all $4095$ nonvacuum simples, before constructing the desired extension.

## Magnetic holomorphic extension

By the positivity-dependent computation in [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4), each simple current has categorical dimension one and its self-braiding equals its actual conformal-weight twist. In the untwisted double the self-braiding of $(v,\chi)$ is $\chi(v)$. Hence

\[
e^{2\pi i\rho(M_{(v,\chi)})}=\chi(v).
\tag{2}
\]

The subgroup

\[
H_0=\{(v,1):v\in A\}
\]

has order $64$ and is isotropic for the actual conformal grading. An object $(w,\chi)$ is orthogonal to every $(v,1)$ precisely when $\chi(v)=1$ for every $v$, so $H_0^\perp=H_0$. Theorem 4.2 of the same source therefore supplies an actual strongly rational holomorphic VOA

\[
W_0\big|_U=\bigoplus_{v\in A}M_{(v,1)}.
\tag{3}
\]

Its vertex operation extends that of $U$, and its conformal vector and central charge $24n$ are inherited. This applies the same primary-source route as the [frozen quaternion existence proof](modular-quaternion-actual-extension-source-gate-2026-10-06.md), with the rank-six category and all positivity hypotheses explicitly verified.

## Every coherent trivialization class

Relative to the selected trivialization, any other one differs by a normalized $U(1)$-valued two-cocycle $b$. Its commutator

\[
\gamma_b(v,w)=\frac{b(v,w)}{b(w,v)}
\tag{4}
\]

is an alternating bicharacter. Since $A$ is elementary abelian, it takes values in $\{\pm1\}$. Divisibility of $U(1)$ identifies

\[
H^2(A,U(1))\cong\operatorname{Hom}(\Lambda^2 A,U(1))
\cong(C_2)^{\binom62}=(C_2)^{15}.
\tag{5}
\]

This also covers complex-valued trivializations modulo gauge: the positive-real factor of $\mathbb C^\times$ becomes the additive real module under logarithm, whose positive-degree finite-group cohomology vanishes by averaging. One can see the displayed parametrization explicitly: for any prescribed alternating binary form with upper-triangular coefficients $c_{ij}$, the cocycle $b(v,w)=(-1)^{\sum_{i<j}c_{ij}v_iw_j}$ has that commutator. A symmetric cocycle defines an abelian central extension by the divisible group $U(1)$ and splits, giving the kernel assertion.

In the original double coordinates, the magnetic subgroup for the changed trivialization is the graph

\[
H_b=\{(v,\gamma_b(v,-)):v\in A\}.
\tag{6}
\]

The graph is a subgroup because $\gamma_b$ is a bicharacter. Its self-braiding is $\gamma_b(v,v)=1$, so it is isotropic. Its monodromy between labels $v,w$ is $\gamma_b(v,w)\gamma_b(w,v)=1$, and its order is $64$ inside the nondegenerate group of order $4096$; therefore $H_b^\perp=H_b$. Applying the same positive extension theorem gives a holomorphic VOA $W_b$ for every class in (5).

Thus there are $2^{15}$ coherent-trivialization classes, each with an actual magnetic extension. This does not count nonisomorphic resulting VOAs or assert equality of their characters. Traces on commuting-lift pairs are outside the calculation below and can carry nontrivial discrete-torsion factors.

The coherent centralizer operators have the physical self-insertion $e^{2\pi iL_0}$. On $M_{(v,\chi)}$, both that conformal operator and the self-insertion act as $\chi(v)$ by (2). Changing the trivialization multiplies the latter by $\gamma_b(v,v)=1$, so this normalization is preserved.

## Uniform actual pair chart

Fix any ordered pair $v,w$ with $B(v,w)=1$. Choose its actual Pauli matrices $P,Q$ on $E$. They obey

\[
PQ=-QP,\qquad P^2=(-1)^{q(v)}I,
\qquad Q^2=(-1)^{q(w)}I.
\tag{7}
\]

Let $\lambda=i$ when $q(v)=1$, and $\lambda=1$ when $q(v)=0$. The $+\lambda$ and $-\lambda$ eigenspaces of $P$ have equal dimension $r=12n$. Choose an orthonormal basis $f_j$ of the first and put $f'_j=Qf_j$. Unitarity of $Q$ and (7) make these an orthonormal basis of the second. In the ordered pairs $(f_j,f'_j)$,

\[
P=\begin{pmatrix}\lambda&0\\0&-\lambda\end{pmatrix},
\qquad
Q=\begin{pmatrix}0&(-1)^{q(w)}\\1&0\end{pmatrix}.
\tag{8}
\]

A scalar multiple makes this unitary basis change special unitary without changing either conjugated matrix. Hence it is an actual Spin/VOA conjugacy through the supplied $SU(N)$ action. Work in the transported lattice chart of $V_L$.

When $q(v)=1$, the canonical twisted element has parameter

\[
a=(1/4,-1/4)^r;
\]

when $q(v)=0$, its parameter is

\[
c=(0,1/2)^r.
\]

These are the actual canonical parameters: the first path is traceless, while the second has the even Spin correction $(-1)^{6n}=1$, as proved in the frozen first gate. The source type determines the parameter; the insertion type $q(w)$ only changes the retained off-diagonal sign in (8).

Let $\sigma$ swap the coordinates in each pair. Conjugation by the actual $Q$ in (8) acts on the Cartan by $\sigma$ for either value of $q(w)$. Denote its actual bosonic VOA automorphism by $H=g_w$. Its action on lattice ground lines is

\[
He^\mu=\eta_H(\mu)e^{\sigma\mu},\qquad \mu\in L.
\tag{9}
\]

The coefficients $\eta_H$ belong to this actual Spin-image automorphism. They retain all matrix signs and lattice-cocycle phases; they are not set equal to one. Although $Q$ can square to parity upstairs, $H^2=1$ on the positive GSO VOA.

## Actual twisted-module intertwiner

Use the positive-shift Li realization

\[
M_u=\bigoplus_{\mu\in L}\mathcal F_{\mu+u},
\qquad u=a\text{ or }c.
\tag{10}
\]

The inverse-twist convention is harmless since $g_v$ is an involution and $2u\in L$. Li's construction and irreducibility are recalled in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5).

Put $d=\sigma u-u$. The two cases are

\[
d=-2a\quad(q(v)=1),\qquad
d=2a\quad(q(v)=0).
\tag{11}
\]

Both are spinor vectors of $L$: $2a=s_L+(0,-1)^r$ and $r$ is even. Also $\sigma d=-d$.

Choose a normalized bimultiplicative lattice cocycle $\epsilon_L$. Naturality of Li twisting sends the actual $H$ from $M_u$ to $M_{\sigma u}$, with covariance covering the automorphism $H$ of $V$. The identity-covering isomorphism back to the chosen chart is

\[
T_d:M_{\sigma u}\longrightarrow M_u,
\qquad
T_de^\mu=\epsilon_L(\mu,d)e^{\mu+d},
\tag{12}
\]

with unchanged Heisenberg creation operators. The charges agree because $\mu+\sigma u=(\mu+d)+u$. Covariance on lattice exponential fields follows from

\[
\epsilon_L(\nu,\mu)\epsilon_L(\mu+\nu,d)
=\epsilon_L(\mu,d)\epsilon_L(\nu,\mu+d),
\tag{13}
\]

and the equality of their charge-dependent powers of the field variable. The Heisenberg fields have the same zero-mode charge and unchanged creation operators, completing the covariance check.

Thus an actual centralizer intertwiner on the actual twisted module is

\[
\mathcal H=T_dH,
\qquad
\mathcal He^\mu
=\eta_H(\mu)\epsilon_L(\sigma\mu,d)e^{\sigma\mu+d}.
\tag{14}
\]

It satisfies $\mathcal H Y_{M_u}(v,z)\mathcal H^{-1}=Y_{M_u}(Hv,z)$ and maps physical charge $p=\mu+u$ to $\sigma p$.

Its scalar square is retained exactly:

\[
\mathcal H^2=\kappa I,
\qquad \kappa=\eta_H(d)\epsilon_L(-d,d).
\tag{15}
\]

Indeed, compatibility of the actual $H$ with the lattice cocycle gives $\epsilon_L(\sigma\mu,d)\eta_H(\sigma\mu+d)=\eta_H(\sigma\mu)\eta_H(d)\epsilon_L(\mu,\sigma d)$. Combine this with $H^2=1$, $\sigma d=-d$, and bimultiplicativity. The oscillator action squares to the identity. Every other intertwiner for this same actual insertion differs from (14) by a nonzero scalar, by irreducibility.

For clarity, the construction also retains quantum modifications explicitly. Multiplying a source by $\tau^\varepsilon$ replaces $u$ by $u+\varepsilon e_1$ and $d$ by $d+\varepsilon(e_2-e_1)$, which is still spinorial. Multiplying the insertion by $\tau^\delta$ changes $\eta_H$ by its actual charged-state character, with unchanged Cartan swap. The present canonical construction has $\varepsilon=\delta=0$, but no step has suppressed the quantum contribution as a supposedly harmless overall scalar.

## No fixed charge and every anticommuting pair

Every old label $\mu\in L$ has integral differences $\mu_{2j-1}-\mu_{2j}$. Its physical pair difference in the two source charts is respectively

\[
\mu_{2j-1}-\mu_{2j}+\tfrac12,
\qquad
\mu_{2j-1}-\mu_{2j}-\tfrac12.
\tag{16}
\]

Both are half-integral, so no physical charge is fixed by $\sigma$. An extra integer source displacement from a quantum factor cannot change this obstruction. Equivalently, the old-label map in (14) exchanges the two cosets of $D_N$ in $L$.

Each conformal-weight space is finite-dimensional and has finitely many charge blocks. The actual intertwiner preserves conformal weight and sends each block to a distinct block. Hence every diagonal block vanishes, regardless of the oscillator matrix or the coefficients retained in (14). Therefore

\[
\boxed{
\operatorname{Tr}_{M_v}\!\left(\zeta\mathcal H_w
q^{L_0-N/24}\right)=0
\quad\text{whenever }B(v,w)=1,
}
\tag{17}
\]

for every nonzero scalar $\zeta$. The same holds on every conformal-weight residue class, in particular after integral-weight projection. Thus it applies to every coherent scalar normalization supplied by every extension choice above.

For each nonzero $v$, the nondegenerate symplectic form has exactly $32$ labels $w$ with $B(v,w)=1$. This covers all $63\cdot32=2016$ ordered pairs with anticommuting lifts. The proof is uniform in both values of $q(v)$ and both values of $q(w)$; it requires no identification of a restricted Spin lift with a separately normalized quaternion or dihedral action.

The trace calculation leaves $B(v,w)=0$ pairs undetermined. In particular it supplies neither the comparison on commuting mixed $C_4\times C_2$ subgroups nor a character-independence statement across all $H^2(A,U(1))$ choices.

## Independent extension check

The [independent rank-six extension review](walsh-review-extraspecial-eight-extension-2026-10-06.md) verifies all $4096$ simple-module sectors, positivity, the primary theorem hypotheses, and the alternating-bicharacter graph for every one of the $2^{15}$ coherent-trivialization classes. Its full saved proof has been read and passes without correction. The same reviewer then read this entire trace-and-extension constituent and returned [whole-file PASS](walsh-review-extraspecial-eight-extension-2026-10-06.md#whole-file-physical-constituent-review), including every quadratic-type combination, exact cocycle covariance, scalar square, both quantum modifications, and all $2016$ zero traces. That complete saved review has also been read; no correction was required.
