# Extraspecial eight actual extension

**Verdict: PASS.** For every positive even \(n\), the canonical Pauli quotient action \(A=C_2^6\) on \(V=V_{D_{24n}^{+}}\) admits an actual strongly rational holomorphic conformal extension of \(U=V^A\) for every coherent trivialization of its vanishing anomaly. For any one such trivialization \(\mu\), the extension has underlying \(U\)-module

\[
W_\mu\big|_U=\bigoplus_{g\in A}M^\mu_{(g,1)}.
\tag{1}
\]

There are \(64\) summands in (1). Coherent trivializations modulo gauge form a torsor for \(H^2(A,U(1))\cong(C_2)^{15}\). Existence holds for every element of that torsor. No assertion is made that these choices give mutually nonisomorphic VOAs, or that they give isomorphic VOAs.

The actual action, full anomaly vanishing, and twisted minima are the frozen first-gate inputs committed in 2d677e0; see [the checked anomaly constituent](fusion-review-extraspecial-eight-bosonic-anomaly-2026-10-06.md) and [its independent complete review](walsh-review-extraspecial-eight-anomaly-detector-2026-10-06.md#whole-file-constituent-review). This proof adapts the primary-source route in [the frozen quaternion extension gate](modular-quaternion-actual-extension-source-gate-2026-10-06.md). The canonical Spin lift is fixed throughout; changing the coherent anomaly trivialization does not change that underlying \(A\)-action.

## Fixed point and all simple modules

The seed is the VOA of a positive-definite even unimodular lattice of rank \(24n\). It is simple, regular, holomorphic, of CFT type, and has a nondegenerate invariant bilinear form. Since \(A\) is finite solvable, [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) makes \(U\) simple, regular, nonnegatively graded, and self-contragredient. Its degree-zero subspace is the seed's vacuum line. Regularity supplies rationality and \(C_2\)-cofiniteness, so \(U\) is strongly rational.

The fixed-point hypothesis of [Gannon–Riesen, Theorem 3.1](https://arxiv.org/html/2410.00809v1#S3.SS1) is therefore satisfied. The actual twisted-module category is \(\operatorname{Vec}_A^\omega\), and

\[
\operatorname{Mod}(U)\simeq_{\mathrm{br}}
\mathcal Z(\operatorname{Vec}_A^\omega).
\]

The frozen anomaly result gives \([\omega]=0\). A chosen coherent trivialization \(\mu\) identifies the right side with \(\mathcal Z(\operatorname{Vec}_A)\). Thus every simple \(U\)-module is invertible, with labels

\[
(g,\chi)\in A\oplus\widehat A.
\]

There are \(|A|^2=64^2=4096\) such modules. The restriction formula following the cited theorem gives

\[
V(g)\big|_U=\bigoplus_{\chi\in\widehat A}M^\mu_{(g,\chi)},
\tag{2}
\]

where \(V(g)\) is the unique irreducible \(g\)-twisted seed module. Each summand occurs once because all centralizer characters in the trivialized abelian double are one-dimensional. In particular, no simple \(U\)-module is omitted from this argument.

## Positivity

Let \(q\) be the frozen plus-type quadratic form on \(A\). The exact lowest conformal weights of the nonidentity twisted seed modules are

\[
\rho(V(g))=
\begin{cases}
3n/4,&q(g)=1,\\
3n/2,&q(g)=0,\ g\neq0.
\end{cases}
\]

These are properties of the actual seed modules and are independent of their decomposition labels after choosing \(\mu\). Every summand in (2) inherits the corresponding lower bound. The untwisted modules with nontrivial character exclude the seed's unique vacuum, so their weights are at least one.

| Simple-module sector | Number of simple modules | Lower bound for lowest conformal weight |
| --- | ---: | ---: |
| Vacuum \(M^\mu_{(0,1)}=U\) | \(1\) | \(0\) |
| Untwisted, \(\chi\neq1\) | \(63\) | \(1\) |
| \(q(g)=1\) | \(28\cdot64=1792\) | \(3n/4\) |
| \(q(g)=0,\ g\neq0\) | \(35\cdot64=2240\) | \(3n/2\) |

The counts total \(4096\). Since positive even \(n\) means \(n\geq2\), every nonvacuum simple \(U\)-module has strictly positive conformal weight. This verifies the positivity hypothesis for the full fixed-point category before constructing any new VOA.

## Conformal grading and magnetic subgroup

The proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) identifies self-braiding with the VOA conformal twist for simple currents under the positivity hypotheses just checked. In the untwisted double, the self-braiding scalar of \((g,\chi)\) is \(\chi(g)\). Therefore

\[
e^{2\pi i\rho(M^\mu_{(g,\chi)})}=\chi(g).
\tag{3}
\]

This uses the scalar preserved by a braided equivalence, rather than assuming an unverified preservation of ribbon structures.

In the labels determined by \(\mu\), set

\[
H_\mu=\{(g,1):g\in A\}.
\]

It is a subgroup of order \(64\), and (3) makes it isotropic for the actual conformal-weight quadratic form. Its pairing with \((h,\chi)\) is \(\chi(g)\). Thus an object is orthogonal to every element of \(H_\mu\) exactly when \(\chi=1\), giving

\[
H_\mu^\perp=H_\mu.
\tag{4}
\]

In particular, integral conformal grading of the selected summands is proved before using the extension theorem.

## Every coherent trivialization

Fix one coherent trivialization \(\mu_0\). Modulo gauge, every other is obtained by multiplying it by a normalized \(U(1)\)-valued two-cocycle \(\eta\); changing \(\eta\) by a coboundary is gauge equivalence. For a finite group, \(H^2(A,\mathbb C^\times)\cong H^2(A,U(1))\), since the positive-real factor becomes an additive real coefficient module under logarithm and has vanishing positive-degree cohomology by averaging. Thus this also covers complex-valued associator trivializations. Since \(U(1)\) is divisible, universal coefficients identify

\[
H^2(A,U(1))
\cong\operatorname{Hom}(H_2(BA,\mathbb Z),U(1))
\cong\operatorname{Hom}(\Lambda^2 A,U(1))
\cong(C_2)^{15}.
\]

Explicit representatives, in any six coordinate functions \(g_i\), are

\[
\eta_C(g,h)=(-1)^{\sum_{i<j}c_{ij}g_i h_j},
\qquad c_{ij}\in\mathbb F_2.
\tag{5}
\]

They are two-cocycles by bilinearity. Their commutator pairings

\[
B_C(g,h)=\eta_C(g,h)\eta_C(h,g)^{-1}
=(-1)^{\sum_{i<j}c_{ij}(g_i h_j+g_jh_i)}
\tag{6}
\]

are all alternating bicharacters, and their \(15\) independent coefficients distinguish all cohomology classes. In particular \(B_C(g,g)=1\).

Relative to the \(\mu_0\) labels, the magnetic subgroup associated with \(\mu_0\eta_C\) is the graph

\[
H_C=\{(g,B_C(g,-)):g\in A\}.
\tag{7}
\]

An inverse convention gives the same graph here because the bicharacters are sign-valued. Formula (7) is a subgroup of order \(64\). Its self-braiding is \(B_C(g,g)=1\), and its mutual pairing on \(g,h\) is \(B_C(g,h)B_C(h,g)=1\). If \((k,\chi)\) is orthogonal to this graph, then

\[
\chi(g)B_C(g,k)=1\quad\text{for every }g,
\]

forcing \(\chi=B_C(k,-)\). Hence \(H_C^\perp=H_C\) as well. This supplies an explicit uniform check of isotropy and maximality for every one of the coherent trivialization classes, not merely for one selected choice. Positivity is unchanged because these are the same \(4096\) underlying simple \(U\)-modules.

## Actual extension

All hypotheses of [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142#S4) are now established: \(U\) is simple, rational, \(C_2\)-cofinite, self-contragredient, and of CFT type, with group-like fusion and positive nonvacuum module weights. For every coherent \(\mu\), the subgroup \(H_\mu\) is conformal-weight-isotropic and satisfies (4). The theorem gives a genuine vertex operation on (1), extending that of \(U\).

The resulting \(W_\mu\) is simple, rational, \(C_2\)-cofinite, self-contragredient, of CFT type, and holomorphic. Its conformal vector is that of \(U\) and its central charge is \(24n\). This proves existence for every coherent trivialization class. It is not a uniqueness statement for the extension algebra and does not classify or count isomorphism classes of resulting VOAs.

The argument uses the checked actual action and anomaly from the frozen first gate, the established fixed-point and twisted-category results, and the positive simple-current extension theorem. It contains no trace, current, sigma, String, or commuting-pair comparison calculation. No descendant was used. The extension constituent is complete and ready for independent whole-file review.

## Whole-file physical constituent review

Independently read the entire [extension and anticommuting-trace constituent](fusion-extraspecial-eight-extension-and-anticommuting-trace-2026-10-06.md). **Verdict: PASS; no mathematical correction required.** This read includes the actual pair chart, retained lattice-cocycle phases, the scalar square, quantum modifications, and the trace statement, as separately authorized after the extension proof above.

The extension sections agree with the complete \(4096\)-module argument above. Every coherent trivialization class gives an isotropic graph of order \(64\), equal to its orthogonal complement, so the positive extension theorem applies for every class. The \(U(1)\) description is a statement about classes modulo gauge; the preceding complex-coefficient clarification covers a \(\mathbb C^\times\)-valued associator presentation. Neither the constituent nor this review infers a count of nonisomorphic VOAs or equality of all their characters.

For an actual anticommuting pair \(P,Q\), the choice \(f'_j=Qf_j\) gives an orthonormal basis of the opposite \(P\)-eigenspace, and \(Qf'_j=(-1)^{q(w)}f_j\). Thus the displayed \(P/Q\) matrices are exact for all four quadratic-type combinations. Multiplying the change-of-basis matrix by a scalar makes it special unitary while preserving both matrices. The source parameters are consequently the actual canonical quarter or reflection shifts. The insertion's off-diagonal sign is retained in the actual coefficient function \(\eta_H\), while its Cartan action is the same pair swap \(\sigma\).

With \(d=\sigma u-u\), the values \(-2a\) and \(2a\) lie in the spinor coset of \(L\), and \(\sigma d=-d\). The proposed map \(T_d\) preserves physical charge:

\[
\mu+\sigma u=(\mu+d)+u.
\]

Its field covariance follows exactly from bimultiplicativity:

\[
\epsilon_L(\nu,\mu)\epsilon_L(\mu+\nu,d)
=\epsilon_L(\mu,d)\epsilon_L(\nu,\mu+d).
\]

Combined with naturality of Li twisting, this proves that \(T_dH\) is an actual intertwiner for the stated insertion, rather than only a permutation of formal momentum labels.

The scalar-square formula also passes. On the old label \(\mu=0\), the first application of \(T_dH\) gives \(e^d\); the second gives \(\eta_H(d)\epsilon_L(-d,d)e^0\). Irreducibility and covariance force the square to be scalar. Directly, the general-label calculation uses \(H^2=1\), \(\sigma d=-d\), and the actual cocycle-compatibility identity printed in the constituent to cancel all \(\mu\)-dependent factors. Hence

\[
\mathcal H^2=\eta_H(d)\epsilon_L(-d,d)\,I
\]

with exactly the stated sign and argument order.

For either source type, the two coordinates of every physical pair differ by an integer plus \(1/2\). There is therefore no \(\sigma\)-fixed charge in either old-label lattice coset. The grade-preserving intertwiner exchanges distinct charge blocks, giving zero trace on every finite conformal-weight space, and hence on each residue-class projection. Its oscillator action and the retained coefficient function cannot supply a diagonal block. Any other intertwiner for the same actual insertion differs by a scalar, so the vanishing holds for every coherent scalar normalization.

The quantum-modification paragraph is also correct. A source factor changes \(d\) by \(e_2-e_1\), retaining its spinor coset and the half-integral pair-difference obstruction. An insertion factor changes the actual charged-state character in \(\eta_H\); it is not silently replaced by one overall scalar. The canonical existence claim remains restricted to the canonical lift.

Finally, nondegeneracy of \(B\) gives \(32\) insertion labels for each of the \(63\) nonzero source labels, so the proof covers exactly \(2016\) ordered anticommuting pairs. It leaves commuting-lift pairs undetermined, as stated. No current, String, sigma, or commuting mixed-subgroup comparison was added, and no descendant was used.
