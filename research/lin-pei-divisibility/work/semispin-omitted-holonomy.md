# Vanishing of a nonliftable Semispin trace

Status: author saved-file readback and root's sole independent complete proof and source review **PASS**; frozen. Every commuting pair in the Semispin action on $V_{D_{24n}^+}$ whose Spin lifts do not commute has zero actual twisted trace. This generalizes the omitted-pair calculations in the [quaternion](quaternion-fermion-sigma-comparison.md#omitted-holonomy) and [dihedral](dihedral-fermion-sigma-comparison.md#omitted-holonomy-trace) examples. It supplies no String structure or sigma comparison for the remaining pairs.

## Statement

Put $N=24n$, $n\geq1$, and write

\[
D_N=\{x\in\mathbb Z^N:\textstyle\sum_i x_i\in2\mathbb Z\},
\qquad s=(1/2)^N,
\qquad L=D_N^+=D_N\cup(s+D_N).
\]

The lattice VOA $B=V_L$ is the positive-half-spin extension of the even algebra of $2N$ real fermions. Its current action factors through

\[
\operatorname{Semispin}(2N)
=\operatorname{Spin}(2N)/\langle\omega\rangle,
\]

where $\omega$ is the volume element acting as $+1$ on the selected half-spin module, as in the [normalizer lift](frame-normalizer-lift.md#common-base-corollary).

Let $h,k$ be commuting finite-order elements of this Semispin group. Choose Spin lifts $a,b$. Suppose

\[
[a,b]=\omega.
\tag{1}
\]

This condition does not depend on the lifts. Let $B(h)$ be the actual irreducible $h$-twisted module and $\varphi_h(k)$ any nonzero intertwiner implementing $k$ on it. Then

\[
\boxed{
\operatorname{Tr}_{B(h)}\!\left(\varphi_h(k)q^{L_0-n}\right)=0.
}
\tag{2}
\]

Every homogeneous trace vanishes. The assertion is independent of the scalar normalization of $\varphi_h(k)$. It needs neither an anomaly-free group action nor an orbifold extension.

## Normal form and central coset

Apply [Borel–Friedman–Morgan, Lemma 6.1.7, PDF p. 52](https://arxiv.org/pdf/math/9907007#page=52) to the $\omega$-pair $(a,b)$ in the compact, connected, simply connected group $\operatorname{Spin}(2N)$. After simultaneous conjugation, there is a maximal torus $T$ such that

\[
a\in T,\qquad b\in N_{\operatorname{Spin}(2N)}(T).
\tag{3}
\]

Simultaneous conjugation is an actual automorphism of the VOA and transports its twisted modules, so it does not change the required vanishing. Identify the Cartan space with $\mathbb R^N$ in the standard type-$D_N$ normalization. Its Spin exponential has period lattice $D_N$; the general coroot-lattice convention is fixed in [the same source, §1.1, PDF p. 5](https://arxiv.org/pdf/math/9907007#page=5). Write

\[
a=\exp(2\pi i v),\qquad v\in\mathbb Q^N,
\qquad w=b|_{\operatorname{Lie}(T)}\in W(D_N).
\tag{4}
\]

Here $w$ is a signed permutation with an even number of sign changes. The rational choice of $v$ follows from the finite order of $a$.

In these coordinates, $\exp(2\pi i s)=\omega$. This can be checked on the representations that distinguish the center. On vector weights $\pm e_i$ it acts by $-1$. A half-spin weight has the form $(\pm1/2)^N$; if it has $j$ minus signs, its eigenvalue is

\[
\exp\bigl(\pi i(N/2-j)\bigr)=(-1)^j,
\]

because $N/2=12n$ is even. Thus it acts by $+1$ on the positive half-spin representation, and by $-1$ on the other one. This is precisely the chosen volume element.

Since $\omega$ has order two, (1) gives $bab^{-1}=\omega a$. Equations (3)–(4) therefore imply

\[
\boxed{wv-v\in s+D_N.}
\tag{5}
\]

In particular, every coordinate of $wv-v$ is half-integral. This is the needed consequence of the almost-commuting normal form; no enumeration of orthogonal blocks or finite subgroups is required.

## Actual charge action

The induced automorphism of $B$ is $h=\exp(2\pi i v(0))$. Use Li's shifted module with the convention $Y_h(u,z)=Y(\Delta(-v,z)u,z)$, as in [Chigira–Lam–Miyamoto, Proposition 3.1 and its following construction, PDF p. 5](https://arxiv.org/pdf/2104.03098#page=5). The actual Heisenberg charges in $B(h)$ are

\[
p=\lambda-v,\qquad\lambda\in L.
\tag{6}
\]

Thus $B(h)$ is a direct sum of Heisenberg Fock spaces $\mathcal F_p$ with these charges. This describes the full twisted module, including both cosets of $L$.

The automorphism $k$ normalizes the chosen Cartan and acts there by $w$. It commutes with $h$ on the actual VOA, so transport by $k$ preserves the unique irreducible $h$-twisted module. Hence $\varphi_h(k)$ exists. Its covariance with the Cartan zero modes forces

\[
\varphi_h(k):\mathcal F_p\longrightarrow\mathcal F_{wp}.
\tag{7}
\]

More explicitly, covariance gives $\varphi_h(k)u(0)\varphi_h(k)^{-1}=(wu)(0)$ for each Cartan vector $u$; applying this identity to a simultaneous charge vector gives (7). These are the zero modes in the twisted module, so its charge is $p$, rather than the unshifted label $\lambda$.

There is no conflict between (7) and the shifted lattice in (6). Put $\delta=wv-v\in s+D_N\subset L$. Then

\[
w(\lambda-v)=(w\lambda-\delta)-v,
\]

and $w\lambda-\delta\in L$, since the Weyl group preserves $L$. The insertion exchanges the integer and half-integer cosets of the unshifted lattice labels.

Suppose that (7) had a fixed charge. Equation (6) would then give

\[
w\lambda-\lambda=wv-v.
\tag{8}
\]

For every $\lambda\in L$, all its coordinates are either integers or half-integers. A signed permutation preserves that property, so every coordinate of $w\lambda-\lambda$ is an integer. In fact $w\lambda-\lambda\in D_N$, because the Weyl group acts trivially on the weight-lattice quotient by the root lattice. By (5), every coordinate on the right side of (8) is half-integral. Hence (8) is impossible.

Finally, $\varphi_h(k)$ preserves each conformal grade. Such a grade is finite-dimensional and decomposes into finitely many charge blocks. Equation (7) sends every one of these blocks to a different block, so the operator has zero trace on that grade. This proves (2). Multiplying the intertwiner by a scalar, or restricting to any collection of conformal grades such as the integral grades, preserves this conclusion.

## Orbifold contribution

Let $H\leq\operatorname{Semispin}(48n)$ be any finite group with a coherent anomaly trivialization and an actual holomorphic magnetic extension $W$. In its actual normalized character average, put

\[
T_{h,k}=\operatorname{Tr}_{B(h)}\!\left(\varphi_h(k)q^{L_0-n}\right).
\]

A commuting pair in $H$ has Spin commutator either $1$ or $\omega$. Therefore (2) gives the exact formula

\[
\boxed{
Z_W=\frac1{|H|}
\sum_{\substack{hk=kh\\[\tilde h,\tilde k]=1}}
T_{h,k},
\qquad
\frac1{|H|}
\sum_{\substack{hk=kh\\[\tilde h,\tilde k]=\omega}}
T_{h,k}=0.
}
\tag{9}
\]

Both conditions are independent of the choices of Spin lifts. In particular, the total contribution of the nonliftable pairs to the critical coefficient is exactly zero, and has every required $2$-adic divisor. This covers the finite $2$-group orbifold presentations furnished by the normalizer corollary.

The result identifies the actual omitted traces. It does not descend an ordinary sigma Euler class through the central quotient, produce a String trivialization, or compare the surviving trace phases with sigma characters. The arithmetic of that surviving normalized sum remains a separate requirement.

## Review

The author read the complete saved proof. The root independently checked all nine numbered displays, including simultaneous conjugation, the positive-volume central character, the Spin exponential period lattice, the sign in Li's shift, covariance on the physical Cartan charges, finite-dimensional grade traces, and the normalization of the actual magnetic average. The root directly checked Borel–Friedman–Morgan's normal-form lemma and Chigira–Lam–Miyamoto's statement of Li's construction. No anomaly cancellation, equivariant GSO comparison, or String structure is used in the vanishing proof. Complete review passed without a mathematical correction.
