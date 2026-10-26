# Frobenius oscillator coordinate obstruction

Research date: 2026-10-27, continuing from clean commit `58fa43f`. This note tests one concrete possible failure of oscillator rigidity over \(R=\mathbb Z_{(2)}\). Its residue is killed by every ordinary positive current mode and has zero top action on every exponential ground state. Nevertheless one actual divided positive-coordinate operation makes its proposed half-integral enlargement impossible. This calculation does not establish a general oscillator-rigidity theorem.

## The concrete candidate

Work in the standard rational lattice VOA of a positive-definite even unimodular lattice \(\Lambda\). Choose a primitive vector \(\rho\in\Lambda\), and write

\[
a_j=\rho(-j)\mathbf1,
\qquad
S_\rho(t)=\sum_{m\ge0}h_m(\rho)t^m.
\tag{1}
\]

All products in the following definition are ordinary products in the neutral Fock symmetric-function algebra:

\[
z=h_1(\rho)h_2(\rho)-h_3(\rho)
=\frac{a_1^3-a_3}{3},
\qquad
y=z^2,
\qquad
x=\frac y2.
\tag{2}
\]

The respective conformal weights are \(3,6,6\). The state \(z\) is primitive: for a basis of \(\Lambda\) beginning with \(\rho\), the complete symmetric functions are polynomial generators, and \(h_1h_2-h_3\) is nonzero modulo two. Thus \(y\) is primitive as well, and \(x\) is outside the standard integral Fock lattice.

The candidate passes two elementary residue tests. On a charge ground \(e^\gamma\), put \(t=(\rho,\gamma)\). The top action of \(z\) is

\[
\binom t1\binom t2-\binom t3
=\frac{t^3-t}{3},
\tag{3}
\]

which is even for every integer \(t\). Normal ordering shows that the top action of \(y\) is the square of (3), hence zero modulo two. Moreover every ordinary positive current mode acts as a derivation on the neutral Fock algebra; its action on \(z^2\) is twice \(z\) times its action on \(z\), so it vanishes modulo two. When \(2\Lambda\subseteq K\), the residue of \(y\) also lies in the image of the symmetric-function algebra on \(K\), since \(S_{2\rho}(t)=S_\rho(t)^2\).

These tests do not include all supplied coordinate distributions.

## A divided coordinate exposes the denominator

On the neutral Fock algebra, \(L_1\) is a derivation. The Heisenberg commutator gives

\[
L_1a_j=j a_{j-1}\quad(j\ge2),
\qquad L_1a_1=0.
\tag{4}
\]

Consequently the actual formal positive-coordinate action satisfies

\[
e^{sL_1}a_1=a_1,
\qquad
e^{sL_1}a_3=a_3+3s a_2+3s^2a_1,
\qquad
e^{sL_1}z=z-s a_2-s^2a_1.
\tag{5}
\]

The coefficient of \(s^j\) is the supplied integral distribution \(L_1^{[j]}\); notation by the rational exponential does not replace that integral action. Since the action is multiplicative on the neutral Fock algebra, (5) gives

\[
e^{sL_1}x
=\frac12(z-s a_2-s^2a_1)^2,
\qquad
\boxed{L_1^{[4]}x=\frac{a_1^2}{2}.}
\tag{6}
\]

Put \(w=a_1^2/2\), a weight-two state. Its field is \(Y(w,u)=\tfrac12:\!\rho(u)^2\!:\), so its grade-preserving mode acts on every charge ground by

\[
\boxed{w_1e^\gamma=\frac{(\rho,\gamma)^2}{2}e^\gamma.}
\tag{7}
\]

Primitivity of \(\rho\) and unimodularity supply \(\gamma\in\Lambda\) with \((\rho,\gamma)=1\). If a full graded \(R\)-lattice \(B\) were stable under all modes of its states and under the supplied coordinate distributions, inclusion of \(x\) would force inclusion of \(w\). The intersection \(B\cap\mathbb Qe^\gamma\) is a nonzero rank-one \(R\)-lattice. Formula (7) would make multiplication by \(1/2\) preserve that lattice, which is impossible.

Thus

\[
\boxed{x=\tfrac12(h_1(\rho)h_2(\rho)-h_3(\rho))^2
\text{ belongs to no full graded fully coordinate-stable vertex order.}}
\tag{8}
\]

This exclusion does not require full neutral containment, charge splitting of the competitor, or an assumption on its invariant pairing.

## An actual finite failed return

Let \(H\) be any normalized graded full-generic-fiber mode hull in this VOA, and suppose it is stable under the supplied coordinate distributions. In the finite grades of \(e^\gamma\) and \(e^{-\gamma}\), fullness supplies integers \(d_+,d_-\) with actual old states

\[
u_+=2^{d_+}e^\gamma\in H,
\qquad
u_-=2^{d_-}e^{-\gamma}\in H.
\tag{9}
\]

Normalization and the unit leading exponential product imply \(d_++d_-\ge0\). Set \(n=d_++d_-+1\). The mode hull after adjoining \(x\) contains \(w=L_1^{[4]}x\), and (7) gives

\[
w_1^n u_+=2^{d_+-n}e^\gamma.
\tag{10}
\]

Pairing this with \(u_-\) by the actual leading mode yields

\[
(w_1^n u_+)_{(\gamma,\gamma)-1}u_-
=\varepsilon\,2^{d_++d_--n}\mathbf1
=\varepsilon\,2^{-1}\mathbf1.
\tag{11}
\]

This is a finite negative-valuation vacuum-return tree using exactly \(n\) occurrences of the proposed seed \(x\), an actual divided coordinate distribution at each occurrence, and two fixed old states. Its mechanism is the coordinate image (6), not a failure of the two preliminary residue tests. The general positive-oscillator containment left open by the [finite paired-seed charge projection](finite-paired-seed-charge-projection.md#consequence-for-every-competitor) remains unresolved.
