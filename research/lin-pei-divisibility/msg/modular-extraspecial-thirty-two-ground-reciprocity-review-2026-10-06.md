# Actual ground reciprocity in the real thirty-two Pauli family

**The bounded reciprocity argument passes.** Let $n>0$ be even and use the canonical anomaly-free real thirty-two Pauli action on $V=V_{D_{24n}^+}$. For every coherent actual centralizer normalization, and for anisotropic labels $v,w$ with $B(v,w)=0$, the ground characters satisfy

\[
\boxed{\lambda_v(w)=\lambda_w(v).}
\tag{1}
\]

Here $\lambda_v(w)$ is the common scalar by which the actual coherent operator $\phi_v(w)$ acts on the two-dimensional ground space of the actual $v$-twisted module. The argument below proves that it is a common scalar and fixes the raw reference on that ground space. It does not assign its individual sign, a common critical parity, or a String class.

## Established physical input

Put $N=24n$, $L=D_N^+$, and $A=C_2^{10}$. The entire [actual anomaly and extension proof](fusion-extraspecial-thirty-two-anomaly-and-extension-2026-10-06.md) supplies the following input. The canonical Spin lift gives an actual faithful anomaly-free action. Its fixed-point VOA $U=V^A$ is strongly rational and self-contragredient, and every nonvacuum simple $U$-module has positive conformal weight. In a coherent trivialization, its simple currents are labeled by $(v,\chi)\in A\times\widehat A$, with ordinary group fusion, and their conformal twists are $\chi(v)$. The actual unique twisted module decomposes as

\[
M_v=\bigoplus_{\chi\in\widehat A}M_{(v,\chi)},
\qquad
\phi_v(w)|_{M_{(v,\chi)}}=\chi(w).
\tag{2}
\]

The actual operators $\phi_v$ form a genuine representation of $A$. These are the physical source's equations (20)–(23), together with its positivity table. No numerical off-diagonal ground phase is assumed in this input.

The complete [Spin sign proof](modular-extraspecial-thirty-two-spin-sign-gate-2026-10-06.md) fixes every canonical anisotropic word as the positive principal quarter branch in an oriented real chart. In real dimension $2N$, its Clifford scalar is $2^{-N/2}>0$.

## One simultaneous oriented chart

The case $v=w$ in (1) is tautological. Assume that $v,w$ are distinct anisotropic labels and $B(v,w)=0$. Their canonical real Pauli matrices $J_v,J_w$ commute, square to $-I$, and have trace zero. Moreover $J_vJ_w$ is, up to sign, the matrix with nonzero label $v+w$, and hence has trace zero.

Choose the positive complex structure $J_v$. Its complex orientation agrees with the fixed real orientation by the actual Spin sign proof. In this complex vector space of dimension $N$, the commuting $J_w$ is unitary with eigenvalues $+i,-i$. If their complex multiplicities are $r_+,r_-$, the real trace of $J_vJ_w$ is $2(r_--r_+)$, so $r_+=r_-=N/2=12n$. Diagonalizing $J_w$ inside $U(N)$ preserves $J_v$ and the real orientation. This gives one simultaneous chart with principal parameters

\[
u=(1/4)^N,
\qquad
a=((1/4)^{N/2},(-1/4)^{N/2}),
\qquad u\cdot a=0.
\tag{3}
\]

The principal Spin representatives for both parameters have scalar $2^{-N/2}>0$. Each therefore equals the corresponding canonical Spin word in this chart: two Spin lifts of the same orthogonal matrix differ only by scalar $-1$, and the actual word's scalar is positive. Thus (3) fixes the two actual seed automorphisms simultaneously, including their scalar Spin signs.

## Raw insertion and intrinsic ground scalar

In this chart, realize $M_v$ on lattice momenta $L+u$ and $M_w$ on $L+a$. The shift sign convention does not matter for these modules because $2u,2a\in L$. For example $2a$ differs from $(1/2)^N$ by an integer vector whose coordinate sum is $-N/2$, which is even.

The principal raw operator on $M_v$ is $T_{u,a}=\exp(2\pi i a\cdot p)$ on momentum $p$, acting trivially on the Heisenberg oscillators. Vertex operators of lattice charge $l\in L$ shift $p$ by $l$, so conjugating them by $T_{u,a}$ multiplies them by $\exp(2\pi i a\cdot l)$. It therefore implements the actual inner seed automorphism with parameter $a$. It squares to one, since $2a\in L$, $L$ is integral, and $a\cdot u=0$. The reciprocal raw operator has the same property. Its trace is

\[
F_{u,a}(\tau)
=\frac1{\eta(\tau)^N}
\sum_{p\in L+u}e^{2\pi i a\cdot p}q^{p^2/2},
\qquad q=e^{2\pi i\tau}.
\tag{4}
\]

The two minimum momenta in $L+u$ are exactly $u,-u$, each of weight $N/32=3n/4$. Equation (3) makes both raw insertion eigenvalues one. The minimum momenta of $L+a$ are similarly $a,-a$, and the reciprocal raw insertion $T_{a,u}$ is also one on both. One may see the second claim directly by changing signs in the second half of the coordinates, an isometry of $L$.

Both $T_{u,a}$ and $\phi_v(w)$ implement the same automorphism on the irreducible twisted module. Their quotient commutes with every twisted vertex operator and is scalar by Schur's lemma. Since the raw ground action is the identity, that scalar is precisely the common actual ground eigenvalue $\lambda_v(w)$. It lies in $\{\pm1\}$ because $\phi_v$ is a genuine representation of the elementary abelian group. Therefore, writing $Z_{v,w}$ for the actual coherent twisted trace,

\[
Z_{v,w}=\lambda_v(w)F_{u,a},
\qquad
Z_{w,v}=\lambda_w(v)F_{a,u}.
\tag{5}
\]

The principal logarithm and its ground normalization are essential here. Replacing $a$ by $a+d$, even for $d\in D_N$ giving the same exact Spin element, can multiply the operator on $L+u$ by $e^{2\pi i d\cdot u}$; for $d=e_1+e_2$ this is $-1$. Equality of Spin elements alone would not fix the twisted intertwiner. The specified principal chart gives identity on the ground, while $\lambda_v(w)$ is defined intrinsically from the actual operator. Any other simultaneous principal chart has the same identity action on the ground and leads to the same comparison scalar.

## Exact raw modular identity

Poisson summation for the even unimodular lattice $L$, together with the eta transformation, gives

\[
F_{u,a}(-1/\tau)=e^{2\pi i u\cdot a}F_{a,-u}(\tau)
=F_{a,-u}(\tau).
\tag{6}
\]

The square-root factors cancel between the theta function and $\eta^N$ in the same convention. There is no remaining phase because $u\cdot a=0$.

Let $D$ change signs in the second half of the coordinates. It preserves $L$: its number $N/2=12n$ of sign changes is even. It sends $(a,u)$ to $(u,a)$ and $(a,-u)$ to $(u,-a)$. Let $P$ interchange the two coordinate halves; it also preserves $L$, fixes $u$, and sends $-a$ to $a$. Reindexing the sums in (4) consequently proves

\[
F_{a,u}=F_{u,a},
\qquad F_{a,-u}=F_{u,-a}=F_{u,a},
\qquad F_{u,a}(-1/\tau)=F_{u,a}(\tau).
\tag{7}
\]

This raw function is not identically zero: its leading term is $2q^{3n/4-n}$, since both ground eigenvalues are one.

## Actual Zhu normalization and reciprocity

[Van Ekeren–Möller–Scheithauer, Theorem 3.4](https://arxiv.org/html/1507.08142v3#S3) applies to a simple, rational, $C_2$-cofinite, self-contragredient VOA of CFT type with group-like fusion and positive conformal weights for all nonvacuum simples. It identifies the actual Zhu matrix as $\mathcal S_{\alpha\beta}=|D|^{-1/2}e^{-2\pi i b_\Delta(\alpha,\beta)}$. All hypotheses hold for $U$ by the physical input. The conformal twists and ordinary fusion in (2) give $e^{2\pi i b_\Delta((v,\chi),(r,\psi))}=\chi(r)\psi(v)$. Hence

\[
\mathcal S_{(v,\chi),(r,\psi)}
=\frac1{|A|}\chi(r)^{-1}\psi(v)^{-1}.
\tag{8}
\]

This is an assertion about the actual trace transformation, not a normalization inferred solely from a braided equivalence. The source's preceding Propositions 3.2–3.3 fix the vacuum coefficient to the positive number $|D|^{-1/2}$ and determine all other entries.

Let $C_{v,\chi}(\tau)$ be the character of $M_{(v,\chi)}$. Using (2), (8), and ordinary character orthogonality gives

\[
\begin{aligned}
Z_{v,w}(-1/\tau)
&=\frac1{|A|}\sum_{r,\psi}\sum_\chi
\chi(w)\chi(r)^{-1}\psi(v)^{-1}C_{r,\psi}(\tau)\\
&=\sum_\psi\psi(v)^{-1}C_{w,\psi}(\tau)
=Z_{w,v}(\tau).
\end{aligned}
\tag{9}
\]

In the last step the characters have order at most two. This derivation uses the actual Zhu transformation on the simple-module traces and does not require their specialized scalar characters to be linearly independent.

Combining (5), (7), and (9) now gives $\lambda_v(w)F_{u,a}=\lambda_w(v)F_{u,a}$. The nonzero leading term proves (1). Every coherent trivialization satisfies the same physical input, so the conclusion holds for every coherent choice, without selecting numerical reference signs.

## Review and boundary

The author independently verified the whole proposed argument, read the entire Spin and physical constituents, directly checked the primary Zhu theorem and its preceding normalization propositions, and read this entire saved proof back. The [saved independent review](modular-extraspecial-thirty-two-common-cartan-review-2026-10-06.md) derives the simultaneous oriented chart, the principal-logarithm issue, both ground phases, and all raw modular equalities, then reads this entire nine-display proof and directly checks the actual Zhu theorem and physical hypotheses: **PASS**, with no correction. The supervising modular reader also read the entire proof and returned **PASS**. The conclusion is actual reciprocal compatibility only. Applying it to a finite Gauss invariant requires that invariant's separate algebraic theorem and does not by itself determine an absolute parity.
