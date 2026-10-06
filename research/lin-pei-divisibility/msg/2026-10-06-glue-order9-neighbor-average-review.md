# Order-nine neighbor average review

This review records the exact average over the balanced rank-eight stable neighbors and its scope. The input is the actual discriminant module and theta vector, together with the established identification of every fixed-side neighbor with \(E_8^3\). No lattice or theta-series inventory is used. The Markdown style skill is applied.

## Incidence identity

Let \(A\cong\mathbb F_3^{24}\) be the discriminant group, let \(\tau\) cycle each of its eight coordinate triples, and put

\[
R=\operatorname{im}(\tau-1)^2=\ker(\tau-1),
\qquad \dim R=8.
\]

The subspace \(R\) is totally singular, \(\dim R^\perp=16\), and
\(V=R^\perp/R\) is a split quadratic space of dimension eight. The induced action of \(\tau\) on \(V\) is the identity. Write \(\pi:R^\perp\to V\), and let \(\mathcal H\) consist of the inverse images \(H=\pi^{-1}(W)\) of all maximal totally singular four-spaces \(W\subset V\), including both families.

Use the original gluing anti-isometry to index the two theta vectors by the same \(a\in A\), writing their entries as \(f_a\) and \(c_a\). Define

\[
F_v=\sum_{\substack{a\in R^\perp\\\pi(a)=v}}f_a,
\qquad
C_v=\sum_{\substack{a\in R^\perp\\\pi(a)=v}}c_a.
\tag{1}
\]

For a fixed totally singular \(d\)-space in \(V\), the number of maximal singular four-spaces containing it equals the total number in its split quotient of dimension \(8-2d\). Thus the three relevant counts are

\[
N_0=2(3+1)(3^2+1)(3^3+1)=2240,
\qquad N_1=80,\qquad N_2=8.
\tag{2}
\]

These also follow from the elementary line-incidence recurrence \(M_d=(3^{d-1}+1)M_{d-1}\), \(M_0=1\); the complete double count is recorded in the [independent incidence note](2026-10-06-beta-order-nine-r8-incidence.md).

The exact neighbor average is consequently

\[
\begin{aligned}
S&=\sum_{H\in\mathcal H}
\left(\sum_{a\in H}f_a\right)
\left(\sum_{b\in H}c_b\right)\\
&=\sum_{\substack{v,w\in V\\\langle v,w\rangle\text{ totally singular}}}
N_{\dim\langle v,w\rangle}F_vC_w.
\end{aligned}
\tag{3}
\]

There is no contribution from an original label outside \(R^\perp\), or from a residual pair whose span is not totally singular. In particular, (3) is a product of fiber sums; it is not a sum restricted to equal original labels.

For every \(H\), the actual fixed-side neighbor \(F_H\cong E_8^3\) has theta series \(E_4^3\). Single incidence gives

\[
\sum_H\Theta_{C_H}
=2240C_0+80\sum_{\substack{v\ne0\\\bar Q(v)=0}}C_v
=80\left(\sum_{\bar Q(v)=0}C_v+27C_0\right).
\tag{4}
\]

Hence the additional exact identities are

\[
\boxed{S=80E_4^3\left(\sum_{\bar Q(v)=0}C_v+27C_0\right)},
\qquad
\boxed{\sum_{\bar Q(v)=0}F_v+27F_0=28E_4^3}.
\tag{5}
\]

The second follows by summing \(\Theta_{F_H}=E_4^3\) over all 2240 members and dividing the resulting identity by 80.

Each even unimodular neighbor \(C_H\) has rank \(24(n-1)\), so its lattice character is

\[
\frac{\Theta_{C_H}}{\Delta^{n-1}}=P_{C_H}(j)\in\mathbb Z[j],
\qquad j=\frac{E_4^3}{\Delta}.
\]

The integral polynomial follows from modularity and the integral Fourier expansion, by successively subtracting the appropriate integer multiples of powers of \(j\). Thus the exact average also satisfies

\[
\boxed{\frac{S}{\Delta^n}=j\sum_{H\in\mathcal H}P_{C_H}(j)}.
\tag{5a}
\]

Its constant coefficient as a polynomial in \(j\) is exactly zero. This is a lattice-character statement; it asserts neither a zero constant coefficient in the \(q\)-expansion nor a vanishing orbifold critical coefficient. The frozen balanced formula for \(\dim W\) is not applied to these neighbors.

## Invariant projection

On functions on \(A\), define

\[
(P_Rf)(x)=\frac{\mathbf1_{R^\perp}(x)}{|R|}
\sum_{r\in R}f(x+r),\qquad |R|=3^8.
\tag{6}
\]

Translation averaging over \(R\) and multiplication by \(\mathbf1_{R^\perp}\) are commuting symmetric idempotents: the support set \(R^\perp\) is stable under translation by \(R\). Their product \(P_R\) is therefore the symmetric idempotent onto the functions supported on \(R^\perp\) and constant on its \(R\)-cosets. Its image has dimension \(|V|=3^8\).

For the normalized finite Fourier operator

\[
(\mathcal Ff)(x)=3^{-12}\sum_{a\in A}
e^{-2\pi i b_A(a,x)}f(a),
\]

Fourier transformation exchanges these two commuting factors, so \(\mathcal FP_R=P_R\mathcal F\). Multiplication by \(e^{2\pi i q_A(x)}\), the Weil \(T\)-operator, commutes with \(P_R\) because
\(q_A(x+r)=q_A(x)\) for \(x\in R^\perp\), \(r\in R\). The same statements hold with the opposite Fourier and quadratic phases for the dual theta vector. The operator \(P_R\) also commutes with \(\tau\), since \(\tau\) preserves \(R\), \(R^\perp\), and their quadratic form.

Every \(\mathbf1_H\) belongs to \(\operatorname{im}P_R\). Accordingly every neighbor theta sum, and hence (3), is unchanged by replacing either theta vector by its projection. The complementary space \(\ker P_R\), of dimension \(3^{24}-3^8\), is preserved by the finite Fourier operator, Weil \(T\), and \(\tau\). Fourier transformation does not turn these neighbor probes into probes of the complementary space.

For the ordinary bilinear pairing \(\langle f,c\rangle=\sum_{a\in A}f_ac_a\), put \(f_\perp=f-P_Rf\) and \(c_\perp=c-P_Rc\). Symmetry and idempotence give the exact decomposition

\[
\boxed{
\sum_{a\in A}f_ac_a
=\frac1{3^8}\sum_{v\in V}F_vC_v
+\langle f_\perp,c_\perp\rangle.}
\tag{7}
\]

Indeed, the projected value on the fiber over \(v\) is \(F_v/3^8\), and that fiber has \(3^8\) elements. Formula (7) includes both the unobserved labels outside \(R^\perp\) and the variation within each \(R\)-fiber.

## Actual orbit congruence

Let \(F_R\) and \(C_R\) be the actual overlattices obtained by adjoining \(R\), so (1) gives their discriminant-coset theta series. Use the established input \(F_R^\nu=J\cong E_8\). A fixed vector of \(F_R^*\) lies in \(J\otimes\mathbb Q\) and pairs integrally with \(J\), so it belongs to \(J^*=J\). The residual action is the identity, and the actual action on \(F_R\) has order three. Every nonfixed vector therefore has an orbit of length three within its residual coset, while every fixed vector belongs to \(J\subset F_R\). Consequently

\[
F_v\equiv0\pmod3\quad(v\ne0),
\qquad F_0\equiv\Theta_J\pmod3.
\tag{8}
\]

On \(C_R\otimes\mathbb Q\), the original isometry has pure \(\Phi_9\) characteristic polynomial. Its cube fixes no nonzero vector, so every nonzero vector has an orbit of length nine. Each residual coset is preserved, and therefore

\[
C_v\equiv0\pmod9\quad(v\ne0),
\qquad C_0\equiv1\pmod9.
\tag{9}
\]

All these congruences are coefficientwise in the common ring of series with exponents in \(\frac13\mathbb Z\). In particular \(F_vC_w\) is divisible by 27 whenever \(v,w\ne0\). This does not replace the correlated sum \(\sum_{\pi(a)=v}f_ac_a\) in the original gluing formula: the latter is not the product \(F_vC_v\).

## Scope

Equations (3), (5), and (7) are exact. The incidence counts also satisfy \(N_0\equiv N_1\equiv N_2\equiv8\pmod9\), but this arithmetic only concerns the data retained by \(P_R\). The average and its finite Fourier transforms do not determine the complementary pairing in (7). An extra power of three for the original theta pairing therefore requires further control of that actual pairing, or another integral identity connecting it to the retained data.

This is a precise limitation of the averaging argument, not an integral impossibility theorem or an actual lattice counterexample. The projection itself uses the denominator \(3^8\), so its rational invariant-space decomposition cannot by itself establish an integral congruence obstruction.

An independent focused reviewer checked the incidence counts, both Fourier intertwining identities, the symmetric idempotent, the bilinear pairing decomposition, and the limitation of the congruence conclusion. The author checked both single-incidence consequences and the actual orbit congruences, then read back the complete saved source. No earlier file was edited.
