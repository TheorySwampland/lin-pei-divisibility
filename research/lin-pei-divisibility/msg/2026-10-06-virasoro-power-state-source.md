# Virasoro power-state source and mode audit

Author: Lacia. Date: 2026-10-06. Scope: the bounded [next question](root-local-model-next-question-2026-10-06.md), using the proved [local model](../work/local-conformal-model.md). No canonical research file is changed.

## Finding

Let \(p=2,3\), \(B=A/pA\), and \(\mathcal V=V_A/pV_A\). The ring \(B\) can be nonreduced when the local DVR is ramified. The identities below hold over \(B\), and hence also on the special fibre over \(k\). Put
\[
Z_m=L_m^p-\delta_{p\mid m}L_{pm},
\qquad
\xi_p=Z_{-2}\mathbf1.
\]
The exact state-field identity on the full vertex algebra is
\[
\boxed{Y(\xi_p,z)=\sum_{m\in\mathbb Z}Z_mz^{-p(m+2)}.}
\tag{1}
\]
Consequently
\[
(\xi_p)_{p(m+2)-1}=Z_m,
\qquad
(\xi_p)_j=0\quad\text{if }p\nmid j+1.
\tag{2}
\]
The degree-preserving mode of this weight-\(2p\) state has index \(2p-1\), not index zero:
\[
o(\xi_p)=(\xi_p)_{2p-1}=L_0^p-L_0=0.
\tag{3}
\]
The last equality uses the integer conformal grading and supplies no new rank congruence.

The source establishes centrality inside the Virasoro vertex subalgebra. Full centrality in an arbitrary larger vertex algebra requires more. Here that additional premise can be arranged: increase the scaling parameter in the existing local-model construction so that all strong generators become Virasoro-primary modulo \(pA\). Then every \(Z_m\) commutes with every generator mode, and \(Z_m=0\) on all of \(\mathcal V\) for \(m\ge-1\). Thus \(\xi_p\) is central over \(B\), and on the resulting special fibre. This strengthening does not change (3).

## Primary source

[Jiao–Li–Mu, arXiv:1711.00985v1, Proposition 3.12](https://arxiv.org/html/1711.00985v1#S3) gives the field of \((L_{-r}^p-\delta_{p\mid r}L_{-pr})\mathbf1\) on the universal vacuum algebra, with standing assumption \(p>2\). At \(r=2\), both binomial coefficients simplify to one, giving (1). Corollary 3.9 identifies the enveloping-algebra central elements \(Z_m\). Lemma 2.4 gives the power-field formula on vertex-algebra modules; Lemma 2.3 supplies Hasse differentiation. The characteristic-two calculation below is independent of that source's excluded case. This source audit complements the earlier [characteristic-p audit](2026-10-06-charp-virasoro-source.md).

## Identity on the full algebra

Use the convention \(Y(\omega,z)=\sum_mL_mz^{-m-2}\), so \(\omega_j=L_{j-1}\). Write
\[
A(z)=\sum_{m\le-2}L_mz^{-m-2},
\qquad
B(z)=\sum_{m\ge-1}L_mz^{-m-2}.
\]
Normal ordering gives, over the integral model,
\[
Y(\omega_{-1}\omega,z)=A^2+2AB+B^2,
\]
\[
Y(\omega_{-1}(\omega_{-1}\omega),z)
=A^3+3A^2B+3AB^2+B^3.
\tag{4}
\]
These are operator identities on the whole algebra. Each pure half-field power has finite coefficients; the mixed normal-ordered products truncate on each input vector. The calculations therefore also apply to any locally truncated Virasoro module with the stated vertex action. The polynomial identities are defined over \(\mathbb F_p\) and extend to the ring \(B\); no perfection or reducedness of \(B\) is used.

### Characteristic three

Here \(\xi_3=L_{-2}^3\mathbf1\), and (4) reduces to \(A^3+B^3\). To check the module scope directly, use the centerless Witt realization \(L_m=-t^{m+1}\partial_t\); the central scalar in the present model vanishes. The series \(A\) and \(B\) correspond, in their respective expansions, to \(-(t-z)^{-1}\partial_t\) and \((t-z)^{-1}\partial_t\). Each has restricted cube zero: for \(f=\pm(t-z)^{-1}\),
\[
(f\partial_t)^3
=\bigl(f(f')^2+f^2f''\bigr)\partial_t
=0
\]
in characteristic three. The other differential-operator terms vanish because their coefficients are multiples of three or because \(\partial_t^3=0\). The map \(x\mapsto x^3-x^{[3]}\) into the enveloping-algebra centre is additive and Frobenius-semilinear. Applying it coefficientwise to the two half-fields gives
\[
A^3=\sum_{m\le-2}Z_mz^{-3(m+2)},
\qquad
B^3=\sum_{m\ge-1}Z_mz^{-3(m+2)}.
\]
This independently proves (1) as an operator identity on the full algebra; it does not infer an identity on arbitrary modules merely from an identity on the vacuum representation.

### Characteristic two

Now
\[
\xi_2=\omega_{-1}\omega-D^{(2)}\omega,
\qquad D^{(2)}\omega=L_{-4}\mathbf1.
\]
The reduced scalar Virasoro bracket is centerless. In \(A^2+B^2\), pair distinct terms using \(L_iL_j+L_jL_i=[L_i,L_j]\). The diagonal terms give the first sum below; counting the remaining pairs gives the second:
\[
Y(\omega_{-1}\omega,z)
=\sum_{r\in\mathbb Z}L_r^2z^{-2r-4}
+\sum_{m\equiv3\!\!\pmod4}L_mz^{-m-4}.
\]
Hasse differentiation gives
\[
Y(D^{(2)}\omega,z)
=\sum_{m\in\mathbb Z}\binom{m+3}{2}L_mz^{-m-4}.
\]
Modulo two, this binomial coefficient is one precisely for \(m\equiv0,3\pmod4\). Subtracting leaves
\[
Y(\xi_2,z)
=\sum_{r\in\mathbb Z}
\bigl(L_r^2-\delta_{2\mid r}L_{2r}\bigr)z^{-2r-4},
\]
which proves (1) at two without importing an excluded-characteristic theorem. An independent companion calculation of these coefficients agrees.

## Centre distinction

Define \(Z(V)\) here by the condition \(v_j u=0\) for every \(u\in V\) and every \(j\ge0\). By skew symmetry, the equivalent condition is \(u_jv=0\) for all such \(u,j\).

The elements \(Z_m\) commute with the Virasoro modes. At three this follows from the restricted Virasoro bracket; at two it follows directly from the centerless Witt bracket. For \(m\ge-1\), \(Z_m\mathbf1=0\). Hence \(Z_m\) kills the Virasoro-generated vacuum subalgebra. Equations (1)–(2) therefore place \(\xi_p\) in the centre of that subalgebra.

Commuting with Virasoro modes alone does not show that \(Z_m\) commutes with the modes of every other generator. For any supplied local model, divided translation, integer grading, and divided positive Möbius action already give
\[
Z_{-1}=L_{-1}^p=0,
\qquad Z_0=L_0^p-L_0=0,
\qquad Z_1=L_1^p=0.
\]
By (1), full centrality of \(\xi_p\) is then equivalent to the remaining identities \(Z_m=0\) on \(V\) for \(m\ge2\). The first potentially unaccounted nonnegative mode is \((\xi_p)_{4p-1}=Z_2\): explicitly \((\xi_2)_7=L_2^2-L_4\) and \((\xi_3)_{11}=L_2^3\).

### Primary-generator model

In the existing construction, every nonconformal strong generator \(s\) is quasiprimary before rescaling. Its products \(\omega_j s\) for \(j\ge3\) gain at least \(N(j-1)\) powers of \(p\). There are finitely many relevant products. Increasing \(N\) makes their coefficients lie in \(pA\): in valuation terms, require valuation at least \(v(p)\), which is stronger than positive valuation when ramified. Thus, modulo \(pA\), \(L_m s=0\) for all \(m>0\). The conformal generator itself is primary because \(c/2=12n\) belongs to \(pA\) at both primes. The same local-model proof retains its graded ranks, integral pairing, and divided Möbius operators.

For a primary generator of integer weight \(h\),
\[
[L_m,s_j]=a\,s_{j+m},
\qquad a=(m+1)(h-1)-j\in\mathbb F_p.
\]
Repeated commutation gives
\[
(\operatorname{ad}L_m)^p(s_j)
=\prod_{r=0}^{p-1}(a-rm)\,s_{j+pm}
=(a^p-a m^{p-1})s_{j+pm}
=\delta_{p\mid m}[L_{pm},s_j].
\]
Here \(a\) is the image of an integer, so \(a^p=a\) even in nonreduced \(B\); no such claim is made for arbitrary elements of \(B\). Therefore \([Z_m,s_j]=0\) for every generator mode. If \(m\ge-1\), moving \(Z_m\) through any strong word reduces its action to \(Z_m\mathbf1=0\). This proves full centrality of \(\xi_p\) over \(B\), and after passage to \(k\). It does not prove that \(\xi_p\) itself vanishes: its negative mode satisfies \((\xi_p)_{-1}\mathbf1=\xi_p\), and can remain nonzero.

## Arithmetic scope

The ordinary degree-preserving power-state mode is exactly (3), even before choosing primary generators, as an operator over \(B\). Its trace on the free degree-\(d\) module is \((d^p-d)\operatorname{rank}_A(V_A)_d=0\) in \(B\), and hence \((d^p-d)\dim_k\overline V_d=0\) in \(k\). This grading identity retains no additional information about the integer parameter \(n\). Full centrality in the stronger model supplies an actual multiplication-level statement, but does not turn this particular zero mode into a new rank congruence. A mixed-characteristic divided defect would be an additional calculation; none is asserted here.

## Review

An independent companion audit passed the direct characteristic-two computation, the characteristic-three half-field proof, extension to possibly nonreduced \(B\), and the primary-generator centrality argument. It found no algebraic gap.
