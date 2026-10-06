# Quaternion centralizer trace in a lattice chart

**Result: the mixed twisted trace is zero, coefficientwise, for every $n\ge1$.** In the actual $I$-twisted module of the parity VOA, an intertwiner implementing the actual quaternion generator $J$ sends charge $p$ to $wp$, where $w$ swaps each adjacent pair. In the old lattice label this is $\lambda\mapsto w\lambda-2a$, not merely $\lambda\mapsto w\lambda$. There are no fixed charges. The conclusion is independent of every scalar normalization of the intertwiner, including the normalization ultimately chosen by a coherent quotient orbifold.

This supplies the bounded chart gate requested in [the quaternion assignment](root-quaternion-comparison-next-2026-10-06.md). The full quotient anomaly and the existence of a coherent $C_2^2$ orbifold are separate tasks. The vanishing here does not require their resolution, and does not require $n$ to be even.

## Actual Cartan action

Put

\[
N=24n,\qquad r=12n,\qquad
L=D_N^+=D_N\cup(s+D_N),\qquad s=(1/2)^N,
\]

where $D_N$ consists of the integer vectors of even coordinate sum. In the complex chart diagonalizing the first quaternion generator, take

\[
I=\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
\]

in each of the $r$ complex pairs, and set

\[
a=(1/4,-1/4)^r.
\]

The actual automorphism induced by $I$ on the parity VOA is $g=\exp(2\pi ia(0))$. Since

\[
2a=s+(0,-1)^r\in s+D_N\subset L,
\tag{1}
\]

one has $g^{-1}=g$. The membership in (1) uses that $r=12n$ is even. The automorphism is nontrivial: $a\notin L=L^*$.

Conjugation by the displayed signed matrix $J$ swaps the two entries of a diagonal matrix. Hence its action on the Cartan and on the corresponding Heisenberg currents is the ordinary coordinate swap $w$, with $wa=-a$. The minus sign in the matrix contributes to its action on charged states, but does not negate either Cartan coordinate. Therefore, for the actual VOA automorphism $J_0$,

\[
J_0gJ_0^{-1}=\exp(2\pi i(wa)(0))=g^{-1}=g.
\]

This verifies centralization on the whole VOA through its actual current action. It does not replace $J_0$ by an arbitrarily chosen bare lattice permutation.

## Li chart and the required translation

Write $V_L^{(u)}$ for the Li-twisted realization with momentum set $L+u$. Its charge on the old lattice state $e^\lambda$ is $p=\lambda+u$ and its ground energy is $p^2/2$. It has the usual integer-moded Heisenberg oscillators. For the sign convention in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5), $V_L^{(a)}$ is $g^{-1}$-twisted, and hence is also $g$-twisted here. Li twisting preserves irreducibility. Let

\[
M_g=V_L^{(a)}=\bigoplus_{\lambda\in L}\mathcal F_{\lambda+a}.
\]

Naturality of the Li operator gives

\[
J_0Y^{(a)}(v,z)J_0^{-1}=Y^{(-a)}(J_0v,z).
\tag{2}
\]

Thus $J_0$ initially transports the $+a$ chart into the $-a$ chart. Identifying the latter with the former while preserving physical charge requires

\[
\lambda-a=(\lambda-2a)+a.
\]

This translation is available precisely because $2a\in L$. It exchanges the integer and half-integer old-label cosets of $L$.

The required identification can be constructed with its cocycle coefficient retained. Choose a normalized bimultiplicative lattice cocycle $\epsilon$ and write $e^\mu e^\lambda=\epsilon(\mu,\lambda)e^{\mu+\lambda}$ in the lattice group algebra. Define

\[
T_{-2a}:V_L^{(-a)}\longrightarrow V_L^{(a)},
\qquad
T_{-2a}e^\lambda=\epsilon(\lambda,-2a)e^{\lambda-2a},
\tag{3}
\]

and let it preserve the Heisenberg creation operators. For a lattice exponential $e^\mu$, the Li-twisted field on the old label $\lambda$ has charge-changing coefficient $\epsilon(\mu,\lambda)$ and power $z^{(\mu,\lambda+u)}$. The powers in the two sides of (3) agree, because $\lambda-a=(\lambda-2a)+a$. The coefficients agree by

\[
\epsilon(\mu,\lambda)\epsilon(\lambda+\mu,-2a)
=\epsilon(\lambda,-2a)\epsilon(\mu,\lambda-2a).
\tag{4}
\]

The Heisenberg zero modes also agree on the common charge, and their nonzero modes are unchanged. Hence (3) is an actual twisted-module isomorphism over the identity of $V_L$.

Because $J_0$ acts on the Cartan by $w$, its action on the one-dimensional Fock ground line is

\[
J_0e^\lambda=\eta_J(\lambda)e^{w\lambda}
\]

for nonzero coefficients $\eta_J(\lambda)$ belonging to the actual chosen automorphism. Combining (2) and (3) constructs an actual centralizer intertwiner

\[
\mathcal J=T_{-2a}J_0,
\qquad
\mathcal J e^\lambda
=\eta_J(\lambda)\epsilon(w\lambda,-2a)e^{w\lambda-2a}.
\tag{5}
\]

It satisfies $\mathcal JY^{(a)}(v,z)\mathcal J^{-1}=Y^{(a)}(J_0v,z)$. Its action on physical momentum is exactly

\[
p=\lambda+a\longmapsto (w\lambda-2a)+a=w(\lambda+a)=wp.
\tag{6}
\]

The coefficients in (5) need not be one. Keeping them is essential to constructing the actual intertwiner, although the vanishing argument below does not depend on their values.

## Scalar normalization

Any two intertwiners implementing the same actual $J_0$ on the irreducible module $M_g$ differ by a scalar, by Schur's lemma. Thus a canonical or coherent physical normalization has the form $\zeta\mathcal J$ for some nonzero scalar; in a unitary realization it is a phase.

One can even retain the square explicitly. If $J_0^2=1$ on the parity VOA, as in the given quotient action, the cocycle compatibility of $\eta_J$ and (5) give

\[
\mathcal J^2=\eta_J(-2a)\epsilon(2a,-2a)\,\operatorname{id}.
\tag{7}
\]

A scalar can normalize this square to one. Choosing such scalars consistently for the entire quotient group is part of the separate global extension problem. No particular value of $\zeta$, or unproved global coherence, is assumed here. The trace below is zero for every value of that scalar and for all the retained cocycle coefficients.

## No fixed charge

For $p=a+z$, $z\in D_N$, equality of the two coordinates in even one pair would require

\[
\frac14+z_{2j-1}=-\frac14+z_{2j},
\qquad z_{2j}-z_{2j-1}=\frac12,
\]

which is impossible. For $p=a+s+z$, the same condition is

\[
\frac34+z_{2j-1}=\frac14+z_{2j},
\qquad z_{2j}-z_{2j-1}=\frac12,
\]

and is again impossible. Thus

\[
(L+a)^w=\varnothing.
\tag{8}
\]

Equivalently, the old-label map in (5) exchanges the two cosets of $D_N$ in $L$: $w$ preserves them and subtraction of the spinor vector $2a$ exchanges them. In particular it has no fixed old label. Dropping this translation would incorrectly create apparent fixed labels.

## Coefficientwise trace

The intertwiner commutes with the twisted conformal grading, because $J_0$ preserves the conformal vector. Each conformal grade is finite-dimensional and decomposes into finitely many Heisenberg charge blocks. Equation (6) maps every such block to a distinct block by (8). Every diagonal block of its matrix is therefore zero, regardless of its action on the oscillator multiplicity spaces. Hence

\[
\boxed{\operatorname{Tr}_{M_g}\left((\zeta\mathcal J)q^{L_0-N/24}\right)=0}
\tag{9}
\]

coefficientwise for every scalar normalization $\zeta$.

The same argument applies on any selected conformal-weight residue class, in particular the integral-weight part used by a type-zero cyclic quotient. Equivalently, multiplying the insertion by a function of $L_0$ cannot create a diagonal charge block.

The insertion corresponding to $IJ$ has the same Cartan swap: the $I$ factor acts diagonally on charges. The same argument gives its zero trace in the $I$-twisted module. Relabeling the quaternion axes gives the corresponding chart for any ordered pair of distinct nonidentity quotient elements. Thus all six independent ordered pairs in $Q_8/\{\pm1\}$ have zero twisted trace. The conclusion is already true for odd $n$; only the separate anomaly and global extension gate uses the proposed even-$n$ restriction.

## Verification boundary

The independent [quaternion chart review](walsh-review-quaternion-twisted-chart-2026-10-06.md) confirms the signed Cartan action, both shifted cosets, the correction $-2a$, and scalar-independent coefficientwise vanishing. This note adds the explicit cocycle-corrected isomorphism (3) and actual intertwiner (5). No frozen cyclic-four calculation was rerun. No coherent noncyclic orbifold is inferred solely from this local trace calculation.
