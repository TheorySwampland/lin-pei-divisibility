# Exceptional-factor coset review

This bounded extension uses the frozen [higher coset cusp-parity theorem](2026-10-06-beta-higher-coset-cusp-parity.md). The Markdown style skill is applied. Its additional hypothesis is an actual orthogonal decomposition \(P=E_8^s\), with \(s\ge2\) even, whose factors are exchanged in pairs by the involution on \(P\). The factor-exchange classification is a separate input; this note audits the theta contraction and the applicability of the cusp theorem once that input holds.

## Hypothesis

Let \(J\) be positive definite even unimodular of rank \(24m\), \(m\ge1\), with an isometry \(\iota^2=-1\). Let \(\sigma\) be an involution of

\[
P=\mathop{\perp}_{i=1}^{s}P_i,\qquad P_i\cong E_8,
\]

which exchanges \(P_{2j-1}\) and \(P_{2j}\) for \(1\le j\le s/2\). The exchanges may involve isometries of the individual factors. Assume the actual equivariant quadratic coupling from the [finite-coupling identity](2026-10-06-even-fourth-finite-coupling.md):

\[
J/2J=H\perp E,\qquad
f:P/2P\xrightarrow{\sim}E,\qquad
f\bar\sigma=\bar\iota f.
\]

Write \(U_i=P_i/2P_i\) and \(E_i=f(U_i)\). Thus

\[
E=\mathop{\perp}_{i=1}^{s}E_i,
\]

each \(E_i\) is a plus eight-space, and \(\bar\iota\) exchanges \(E_{2j-1}\) and \(E_{2j}\).

The exact half-graph formula is

\[
\Theta_{Q^*}(\tau)
=\sum_{(a_1,\ldots,a_s)\in\prod_iU_i}
\left(\prod_{i=1}^{s}\theta_{P_i,a_i}(\tau/4)\right)
\vartheta_{J,f(a_1+\cdots+a_s)}(\tau/4).
\tag{1}
\]

Here \(\vartheta_{J,b}\) is the theta series of \(b+2J\), so its finite label specifies the entire class in \(J/2J\). No summation over the \(H\)-component is added to (1).

## Exhaustive label count

Put

\[
A(\tau)=\sum_{\ell>0\ {\rm odd}}\sigma_3(\ell)q^\ell.
\]

The frozen all-degree \(E_8\) identities give

\[
\theta_{P_i,a_i}(\tau/4)=
\begin{cases}
E_4(\tau),&a_i=0,\\
2A(\tau/4),&q(a_i)=1,\\
16B(\tau/4)^2,&a_i\ne0,\ q(a_i)=0.
\end{cases}
\tag{2}
\]

Any tuple containing a nonzero singular label consequently contributes a multiple of sixteen. Every remaining tuple has only zero or anisotropic labels.

For \(1\le a\le s\), let \(S_a\subset E\) consist of the vectors with exactly \(a\) nonzero \(E_i\)-components, all anisotropic. Define

\[
\Psi_a(\tau)=\sum_{b\in S_a}\vartheta_{J,b}(\tau).
\]

The direct-sum decomposition and the injectivity of \(f\) make the label tuples and the elements of \(S_a\) bijective. Thus no support multiplicity or binomial factor is suppressed. Equation (1) becomes the coefficientwise congruence

\[
\Theta_{Q^*}(\tau)
\equiv E_4(\tau)^s\Theta_J(\tau)
+\sum_{a=1}^{s}
2^aA(\tau/4)^aE_4(\tau)^{s-a}\Psi_a(\tau/4)
\pmod{16}.
\tag{3}
\]

For the zero-label term, the exact identity
\(\vartheta_{J,0}(\tau/4)=\Theta_J(\tau)\)
explains its normalization.

Each \(S_a\) is stable under \(\bar\iota\), because the action permutes the factor spaces in pairs and preserves their quadratic forms. Also \(0\notin S_a\). Its full inverse image in \(J\) is therefore an \(\iota\)-stable set of nonzero vectors. Every such vector has orbit of size four: a stabilizer under \(\iota^2=-1\) would force that vector to vanish. The orbits preserve norms, and hence

\[
\Psi_a\in4\mathbb Z[[q]]
\qquad(1\le a\le s).
\tag{4}
\]

In particular, all terms with \(a\ge2\) in (3) vanish modulo sixteen. This includes the exactly-two-label terms, whether the two labels occupy one exchanged pair or two different pairs. For exactly three labels, antipodal pairing alone would already supply the needed factor two; (4) gives the stronger factor four.

For each exchanged pair, choose its first half and put

\[
F_j(\tau)=
\sum_{\substack{b\in E_{2j-1}\\q(b)=1}}
\vartheta_{J,b}(\tau),
\qquad 1\le j\le s/2.
\tag{5}
\]

The action of \(\iota\) identifies this theta sum with the corresponding one on \(E_{2j}\). Therefore

\[
\Psi_1=2\sum_{j=1}^{s/2}F_j.
\tag{6}
\]

Since \(E_4\equiv1\pmod{16}\), equations (3)–(6) prove the complete contraction

\[
\boxed{
\Theta_{Q^*}(\tau)-\Theta_J(\tau)
\equiv4A(\tau/4)
\sum_{j=1}^{s/2}F_j(\tau/4)\pmod{16}.
}
\tag{7}
\]

All these congruences hold in the common ring of integral series in \(q^{1/4}\).

## Cusp theorem for each pair

For a fixed \(j\), define

\[
H_j=H\perp
\mathop{\perp}_{i\notin\{2j-1,2j\}}E_i.
\]

Then the actual decomposition is

\[
J/2J=E_{2j-1}\perp E_{2j}\perp H_j.
\tag{8}
\]

The complement \(H_j\) is nondegenerate and \(\bar\iota\)-stable. The two displayed eight-spaces have plus type and are exchanged by the same isometry \(\iota\) of \(J\). These are exactly the hypotheses of the frozen cusp theorem, with the same \(m\). That theorem imposes no restriction on the action inside \(H_j\).

More explicitly, the signed theta series at its opposite cusp uses only

\[
\chi_j(y)=(-1)^{q_{E_{2j-1}}(\operatorname{pr}_{E_{2j-1}}\bar y)}.
\]

On every nonzero \(\iota\)-orbit, the two projection signs occur twice each. The signed orbit sum is consequently divisible by four regardless of the projections onto \(H_j\). This is the precise reason the other exceptional factors do not change the parity proof.

Set \(\beta_j=F_j/2\), which is integral by antipodal pairing. In the frozen weight-two forms \(C,B\), write

\[
\beta_j=
\sum_{\substack{1\le\ell\le6m-1\\\ell\ {\rm odd}}}
b_{j,\ell}C^{6m-\ell}B^\ell,
\qquad b_{j,\ell}\in\mathbb Z.
\tag{9}
\]

The cusp theorem applies separately to every \(j\) and gives

\[
\boxed{2\mid b_{j,4m-1}\quad(1\le j\le s/2).}
\tag{10}
\]

There is no required compatibility among the different coefficients beyond their separate actual decompositions (8).

## Dual residue

For the exact unweighted dual residue

\[
\mathcal D=
\operatorname{CT}\!\left[
\eta(\tau)^{-24m}
\bigl(\Theta_{Q^*}(\tau)-\Theta_J(\tau)\bigr)
\right],
\]

equation (7), followed by \(\tau\mapsto4\tau\), gives

\[
\mathcal D\equiv
8\sum_{j=1}^{s/2}
\operatorname{CT}\!\left[
\Delta(4\tau)^{-m}A(\tau)\beta_j(\tau)
\right]\pmod{16}.
\tag{11}
\]

The frozen critical-coefficient extraction identifies each constant on the right modulo two with \(b_{j,4m-1}\). Equation (10) therefore proves

\[
\boxed{16\mid\mathcal D.}
\tag{12}
\]

For the actual even-fixed-form, zero second-glue, fourth-defect-one branch, the notation is \(s=r/4\), \(n=m+s\), with \(s\) even and \(m,n\) odd. If its actual \(P_F\) decomposes as \(E_8^s\) with the stated paired action, the [dual-theta gate](2026-10-06-arithmetic-even-dual-theta-gate.md), established companion transfer, and [ordinary-lattice residue equivalence](../work/order-eight-even-fourth-residue.md) turn (12) into

\[
\boxed{12\mid\dim W_n.}
\]

This conclusion retains the actual quadratic coupling. The paired exceptional-factor hypothesis is the boundary of this review.

## Review

The author independently checked the exact half-graph normalization, exhaustive support count, norm-preserving four-element orbits, and every per-pair hypothesis of the frozen cusp theorem. The focused coefficient reviewer and a separate algebra reviewer independently passed the extension; the focused reviewer and parent then read and passed this complete saved source. The author also read and passed the parent's [complete extension audit](2026-10-06-exchanged-e8-factor-extension-review.md), which proves that the paired action follows from the actual branch hypotheses when \(P_F\cong E_8^{r/4}\). Final saved-source review: **PASS**. This note is frozen.
