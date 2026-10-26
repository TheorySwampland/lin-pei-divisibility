# Finite-weight charge return

Research date: 2026-10-27, continuing from clean commit `58fa43f`. The [entry](../ENTRY.md) and current next step were reread. In the standard unimodular lattice VOA, a primitive oscillator state in a nonzero charge sector can be returned to its ground state using actual neutral labels whose weights do not exceed the oscillator weight. Since the absolute ground weight of a nonzero charge is positive, every label has strictly smaller absolute weight than the input. This gives the charged part of the first-deviation induction for the [unrestricted wild selector](unrestricted-wild-global-selector.md).

The return is a finite integral expression in actual modes. It does not assume that an order contains the full neutral Fock lattice, and it does not invoke residual density or a limiting projection.

## Actual input

Let \(R=\mathbb Z_{(p)}\), let \(F=\mathbb Q\), and let \(\Lambda\) be a positive-definite even unimodular lattice. Use the standard actual integral lattice vertex order

\[
L=\bigoplus_{\gamma\in\Lambda}L_\gamma,
\qquad
L_\gamma=\mathcal S e^\gamma,
\qquad
h_\gamma=\frac{(\gamma,\gamma)}2,
\tag{1}
\]

where \(\mathcal S\) is the neutral symmetric-function lattice. The oscillator grade \(n\) of \(z e^\gamma\), with \(z\in\mathcal S_n\), gives absolute grade \(h_\gamma+n\). The standard form on every \(\mathcal S_n\) is perfect. The supplied positive Möbius distributions \(L_1^{[j]}=L_1^j/j!\) preserve \(\mathcal S\).

The [integral neutral transport](irrational-charge-maximal-order.md#integral-neutral-fock-transport) supplies

\[
\Delta_\eta(z)
=\exp\left(\sum_{s\ge1}
\frac{(-1)^{s-1}\eta(s)}s z^{-s}\right)
=\sum_{r\ge0}\Delta_{\eta,r}z^{-r}.
\tag{2}
\]

Each \(\Delta_{\eta,r}\) preserves the integral Fock lattice and lowers oscillator weight by \(r\). This follows on its integral spanning series from

\[
\Delta_\eta(z)\prod_i S_{\alpha_i}(t_i)
=\prod_i(1+t_i/z)^{(\eta,\alpha_i)}
\prod_i S_{\alpha_i}(t_i).
\tag{3}
\]

In particular both signs of \(\eta\) are integral. Identifying \(L_\gamma\) with \(\mathcal S\) as an underlying graded module, the inverse transport identity is

\[
b_s^{(0)}
=\sum_{r\ge0}
(\Delta_{-\gamma,r}b)_{s-r}^{(\gamma)}.
\tag{4}
\]

The sum is finite for each homogeneous label \(b\). Superscripts indicate the neutral action on the vacuum or charge-\(\gamma\) Fock sector; the right-hand terms are the ordinary actual neutral modes on that charged sector.

## Return with bounded label weight

Let \(z\in\mathcal S_n\) be primitive. Perfectness supplies \(a\in\mathcal S_n\) with

\[
\langle a,z\rangle=u\in R^\times.
\tag{5}
\]

The actual vacuum annihilator is

\[
q_a^{(0)}
=(-1)^n\sum_{j\ge0}
(L_1^{[j]}a)_{2n-j-1}^{(0)},
\qquad
q_a^{(0)}z=u\mathbf1.
\tag{6}
\]

Apply (4) to every label in (6). The resulting finite integral operator is

\[
\boxed{
T_{\gamma,a}
=(-1)^n\sum_{j,r\ge0}
\bigl(\Delta_{-\gamma,r}L_1^{[j]}a\bigr)
_{2n-j-r-1}^{(\gamma)},
\qquad
T_{\gamma,a}(z e^\gamma)=u e^\gamma.
}
\tag{7}
\]

Every nonzero label in this sum belongs to

\[
\mathcal S_{n-j-r},
\qquad 0\le n-j-r\le n.
\tag{8}
\]

Its mode lowers absolute weight by exactly \(n\), because

\[
(n-j-r)-(2n-j-r-1)-1=-n.
\tag{9}
\]

Thus (7) never requires a neutral label of weight greater than \(n\). For \(n=0\), the formula is the vacuum identity operator after multiplying by a unit. No positive coordinate distribution beyond the integral Möbius distributions in (6) is needed.

Consequently, if a graded mode-closed order \(B\) contains every \(\mathcal S_j\) for \(0\le j\le n\), then for any \(c\in\mathbb Z\),

\[
p^c z e^\gamma\in B
\quad\Longrightarrow\quad
p^c e^\gamma\in B.
\tag{10}
\]

Indeed every label of (7) belongs to \(B\), its coefficient \((-1)^n\) is integral, and \(u^{-1}\in R\). The implication does not require the remaining neutral grades to lie in \(B\).

## Pinned ground bound

Fix a primitive functional \(\ell:\Lambda\to\mathbb Z\), a reduced rational slope \(a/q\), and

\[
f(\gamma)=\left\lceil\frac{a\ell(\gamma)}q\right\rceil,
\qquad
K=\{\gamma:\ell(\gamma)\in q\mathbb Z\}.
\tag{11}
\]

Suppose the finite starting hull contains the opposite exponential pins of the [wild rational construction](wild-rational-charge-order.md#a-finite-seed-set-can-fix-the-wild-slope). Their actual leading products contain

\[
p^{a\ell(\kappa)/q}e^\kappa
\qquad(\kappa\in K),
\tag{12}
\]

with their original unit cocycle factors. In particular they contain \(p^{-a\ell(\gamma)}e^{-q\gamma}\) for every \(\gamma\in\Lambda\).

In any normalized containing order \(B\), a pure ground state \(p^c e^\gamma\in B\) must satisfy

\[
\boxed{c\ge f(\gamma).}
\tag{13}
\]

To prove this, take \(q\) copies of the ground state and use successive leading exponential products. They give a unit multiple of \(p^{qc}e^{q\gamma}\). Returning against the old state \(p^{-a\ell(\gamma)}e^{-q\gamma}\) then gives a unit multiple of

\[
p^{qc-a\ell(\gamma)}\mathbf1\in B_0=R\mathbf1.
\tag{14}
\]

Thus \(qc-a\ell(\gamma)\ge0\), which is (13). This finite return uses no neutral extraction or neutral-containment hypothesis.

## First charged deviation

Let

\[
A=\bigoplus_{\gamma\in\Lambda}p^{f(\gamma)}L_\gamma
\tag{15}
\]

be the rounded order, and let \(B\) be a normalized containing order with the same grades as \(A\) below an absolute weight \(m\). Suppose \(B_m\) is split into its actual charge components. For every \(\gamma\ne0\),

\[
\boxed{B_m\cap(L_\gamma)_F\subseteq p^{f(\gamma)}(L_\gamma)_m.}
\tag{16}
\]

For a nonzero state in the left side, write it uniquely up to an integral unit as \(p^c z e^\gamma\), with \(z\in\mathcal S_n\) primitive and \(n=m-h_\gamma\). Positive definiteness gives \(h_\gamma>0\), so \(n<m\). Every neutral label in (7) therefore lies in a grade where \(B\) already equals \(A\), and hence belongs to \(B\). Equation (10) extracts \(p^c e^\gamma\), and (13) gives \(c\ge f(\gamma)\). This proves (16) for every vector, including those with arbitrary oscillator components.

The only separate ingredient needed for applying (16) to an arbitrary containing order is an exact charge decomposition preserving that order. The finite pinned charge-projector argument supplies this in the wild prime-power case. The neutral component at the first differing grade requires its own lower-product argument; (16) does not assume that conclusion.
