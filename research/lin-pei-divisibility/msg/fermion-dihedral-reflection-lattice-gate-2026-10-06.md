# Dihedral reflection lattice gate

Reviewer: pfaffian_bridge. Date: 2026-10-06. **Result: PASS.** This audit determines the actual reflection action, its quantum-involution alternative, both twisted minima, and their integral cyclic orbifold lattices. It does not address the global String trivialization or spectral comparison.

Put $m=12n$, $n\ge1$, and write

\[
L=D_{2m}^{+},\qquad V=V_L,\qquad K=D_m\perp D_m.
\]

For each $D_m$, use the discriminant labels

\[
0=D_m,\qquad v=e_1+D_m,\qquad
s=(1/2)^m+D_m,\qquad c=s+v.
\]

Since $m$ is divisible by four, these labels form $C_2^2$. In particular, $s+s=c+c=v+v=0$. Relative to $K$,

\[
L/K=\{00,vv,ss,cc\}.
\tag{1}
\]

## Canonical Spin reflection

The complexified real plane representation of $D_8$, repeated $m=12n$ times, has trivial determinant, so defines an actual representation into $SU(2m)$. Its canonical lift to $\operatorname{Spin}(4m)$ is therefore a group homomorphism and obeys the exact dihedral relations. Diagonalize a reflection by an $SU(2m)$ conjugacy, obtaining complex eigenvalues $+1$ on the first $m$ coordinates and $-1$ on the second $m$ coordinates.

In this chart put

\[
a=(0^m,(1/2)^m).
\]

The canonical special-unitary lift acts on $V_L$ as

\[
g_0=\exp(2\pi i a(0)).
\tag{2}
\]

There is no extra quantum sign in (2). Indeed, $\sum a_j=m/2=6n$ is even. Choosing any coordinate $j$, the vector

\[
a'=a-6n e_j
\]

has sum zero and defines a path in the special-unitary torus to the same reflection. Its Spin endpoint differs from the endpoint defined by $a$ by $(-1)^{6n}=1$. Equivalently, on the lattice VOA their ratio is $\tau^{6n}=1$, where

\[
\tau=\exp(2\pi i e_j(0))
\]

is the quantum involution, independent of $j$.

For completeness, the parity element $r^2$ is $-I$ on these $2m$ complex coordinates. A traceless path with $m$ angles $+\pi$ and $m$ angles $-\pi$ differs from the all-positive volume path by $m$ full turns. Since $m$ is even, its Spin endpoint is the positive global volume. The selected half-spin extension is the one in $D_{2m}^{+}$, with $2m=24n$ divisible by eight.

The other reflection Spin choice acts by

\[
g_1=\tau g_0=\exp(2\pi i b(0)),
\qquad b=a+e_j.
\tag{3}
\]

Take $j$ in the first block for the calculations below. Both actions have exact order two. Their squares are trivial since $2a,2b\in L=L^*$; each acts nontrivially on a root exponential with one coordinate in each block. Their restrictions to the even fermion VOA agree.

## Fixed lattice

The character of (2) on a momentum $x\in L$ is

\[
e^{2\pi i\langle a,x\rangle}
=(-1)^{\sum_{j=m+1}^{2m}x_j}.
\]

The exponent is an integer even on the half-integral coset because $m$ is even. On the second-block labels $0,s$, it is even; on $v,c$, it is odd, since $m/2=6n$ is even. It follows from (1) that

\[
L^{(0)}=\{x\in L:\langle a,x\rangle\in\mathbb Z\},
\qquad
L^{(0)}/K=\{00,ss\}.
\tag{4}
\]

The quantum involution is $+1$ on the integral cosets $00,vv$ of (1), and $-1$ on the half-integral cosets $ss,cc$. Thus

\[
L^{(1)}/K=\{00,cc\},
\qquad V^{g_\epsilon}=V_{L^{(\epsilon)}}.
\tag{5}
\]

The last identity uses the full lattice VOA: the Heisenberg algebra is fixed, and an exponential is fixed exactly when its lattice momentum belongs to the indicated kernel.

## Actual twisted momentum

Use the actual Li $\Delta(-a,z)$ realization, as recalled in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1). Its physical momenta are $L-a$, and its conformal weights are

\[
N+\tfrac12\lVert x-a\rVert^2,\qquad x\in L,\quad N\in\mathbb Z_{\ge0}.
\]

Modulo $K$, translation by $-a$ is translation by $0s$, since $s$ has order two. Therefore

\[
(L-a)/K=\{0s,s0,vc,cv\}.
\tag{6}
\]

For the alternate choice (3), translation is by $vs$, and

\[
(L-b)/K=\{0c,c0,vs,sv\}.
\tag{7}
\]

Each list includes both seed lattice cosets, with their affine shift included. It is the momentum decomposition of the entire irreducible twisted module.

The smallest conformal energies in a single $D_m$ coset are

\[
\rho(0)=0,\qquad \rho(v)=\tfrac12,\qquad
\rho(s)=\rho(c)=\frac{m}{8}.
\tag{8}
\]

For $s,c$, this follows because each coordinate has absolute value at least $1/2$, and sign choices of either required parity attain the bound. Thus (6) and (7) both have exact lowest weight

\[
\boxed{\rho(g_0)=\rho(g_1)=\frac{m}{8}=\frac{3n}{2}.}
\tag{9}
\]

These are actual lattice minima, with nonnegative integral oscillator additions. Their order-two cyclic types are both

\[
4\rho=6n\equiv0\pmod2.
\]

## Integral sector and orbifold lattice

The discriminant quadratic values, expressed as conformal weights modulo one, are

\[
q(0)=0,\qquad q(v)=\tfrac12,\qquad
q(s)=q(c)=\frac{m}{8}=\frac{3n}{2}\pmod1.
\tag{10}
\]

Consequently the integral-weight part of (6) consists of $0s,s0$ when $n$ is even, and $vc,cv$ when $n$ is odd. Combining with the fixed part (4) gives the canonical reflection orbifold lattice $T_0$:

\[
T_0/K=
\begin{cases}
\{00,ss,0s,s0\},&n\text{ even},\\
\{00,ss,cv,vc\},&n\text{ odd}.
\end{cases}
\tag{11}
\]

Similarly, the integral-weight part of (7) consists of $0c,c0$ when $n$ is even, and $vs,sv$ when $n$ is odd. Hence

\[
T_1/K=
\begin{cases}
\{00,cc,0c,c0\},&n\text{ even},\\
\{00,cc,sv,vs\},&n\text{ odd}.
\end{cases}
\tag{12}
\]

These descriptions fix the cyclic phase branch by integrality of conformal weight. They are not obtained by selecting an arbitrary eigenvalue of a normalized action on the twisted module.

Every displayed glue set is a subgroup of order four on which the quadratic form vanishes. For example, for odd $n$, $ss+cv=vc$ and $q(cv)=q(vc)=(3n+1)/2\in\mathbb Z$. Since $\det K=16$, each resulting even overlattice has determinant $16/4^2=1$. Thus $T_0,T_1$ are positive definite even unimodular lattices.

The fixed and integral twisted spaces are exactly the lattice Fock spaces for these overlattices. Their lattice vertex operators realize the cyclic extension, so the actual reflection orbifolds are $V_{T_0}$ and $V_{T_1}$. Equivalently, each is the even unimodular neighbor of $L$ across the indicated index-two fixed lattice; the order-two simple-current extension is unique up to rescaling its nontrivial summand.

For even $n$, (11) is

\[
T_0=D_m^+\perp D_m^+.
\]

Equation (12) gives two copies of the other spinor extension $D_m\cup(c+D_m)$, which is isometric to $D_m^+$.

## Conjugacy of the two choices

Negate one coordinate in each of the two $m$-blocks. This isometry fixes the labels $0,v$ and exchanges $s,c$ in each factor. It preserves the seed glue (1), so is an isometry $u$ of $L$. It sends (11) to (12).

This isometry also proves conjugacy of the actual automorphisms. If the negated second-block coordinate is $\ell$, then

\[
ua=a-e_\ell.
\]

For the first-block coordinate $j$ used in (3), the difference

\[
(a-e_\ell)-(a+e_j)=-e_\ell-e_j
\]

belongs to $D_{2m}\subset L$. Since $L$ is unimodular, the corresponding toral automorphism is trivial. Any VOA lift $\widehat u$ of the lattice isometry therefore satisfies

\[
\widehat u\,g_0\,\widehat u^{-1}=g_1.
\tag{13}
\]

Thus both quantum choices have isometric actual orbifold lattices and the same ordinary character. Choosing $e_j$ in the second block instead changes $b$ by a vector of $D_{2m}$ and gives the same automorphism and twisted momentum set.

## Smallest parameter check

At $n=1$, $m=12$, the nontrivial glue cosets in (11) have smallest conformal energies $3,2,2$. They add no roots to $D_{12}\perp D_{12}$. Its root count is $2\cdot2\cdot12\cdot11=528$, and its rank is $24$, so

\[
\dim(V_{T_0})_1=\dim(V_{T_1})_1=552.
\]

The central-charge-24 lattice character is consequently $j-192$, as proposed. More generally, none of the glue cosets in (11) or (12) adds a root for any $n\ge1$, so the reflection orbifold has root system $D_{12n}\perp D_{12n}$.

## Global reflection-sign conjugacy

The two choices of reflection character are conjugate on the full dihedral action, while fixing its rotation choice. In the original direct sum of $24n$ real defining planes, choose one oriented plane with basis $e_1,e_2$ and put $U=e_1e_2$ in the Clifford algebra. Its orthogonal image is $-I$ on that plane and $+I$ on the others.

Write $R,S$ for the actual Spin lifts of the repeated rotation and reflection. Their conjugation of the chosen Clifford two-form gives

\[
RUR^{-1}=U,\qquad SUS^{-1}=-U,
\]

because the rotation preserves the plane orientation and the reflection reverses it. Therefore

\[
URU^{-1}=R,\qquad USU^{-1}=-S.
\]

The same equations hold after multiplying either generator lift by a central sign. Thus the two Spin characters with a fixed value on the rotation and opposite values on the reflection yield conjugate full Spin/GSO actions. The conjugating VOA automorphism has square $\tau$, because $U^2=-1$ in Spin. This conjugacy preserves the positive global half-spin extension, since $U\in\operatorname{Spin}(48n)$.

## Whole-file review

Independently reviewed the complete saved [clifford-dihedral-spin-reflection-gate-2026-10-06.md](clifford-dihedral-spin-reflection-gate-2026-10-06.md). **Verdict: PASS; no correction required.**

The four Spin lifts, their positive parity normalization, and faithfulness of the full GSO quotient action are correct. The orientation sign in identifying the complexification with two real-plane copies is $-1$ per pair and cancels over the even number $m=12n$ of pairs. The rotation parameter is conjugate by an even signed Weyl transformation to the frozen quartic canonical branch, so choosing $\varepsilon_r=n\bmod2$ is exactly the good rotation choice. The two canonical reflections are conjugate within the repeated connected rotation group; their global character changes are therefore $\varepsilon_s$ and $\varepsilon_r+\varepsilon_s$, as stated.

The definite twisted-sector scalar in the main note is also correct. In its notation $b_\delta=b+\delta e_1$, with $e_1$ in the zero-shift block, so

\[
\frac12b_\delta^2=\frac{3n}{2}+\frac{\delta}{2}.
\]

On old momentum $x\in L$, oscillator and lattice weights are integral. Thus

\[
e^{2\pi iL_0^{\rm tw}}
=e^{2\pi i b_\delta^2/2}e^{-2\pi i(b_\delta,x)}
=(-1)^{n+\delta}e^{2\pi i(b_\delta,x)}.
\]

The final equality holds because $2b_\delta\in L=L^*$, so the pairing phase is its own inverse. Hence the displayed action $\Phi_\delta=(-1)^{n+\delta}g_{\mathrm{bare},\delta}$ selects precisely the integral twisted summand; no vacuum phase was suppressed.

All fixed and twisted cosets, both minima, the odd and even glue lists, and their actual lattice extension structures agree with the independent derivation above. The individual involution conjugacy and the stronger full dihedral reflection-sign conjugacy both hold on the full VOA. The final scope statement correctly leaves the global quotient anomaly, String-trivialization restriction, and spectral comparison to separate work.
