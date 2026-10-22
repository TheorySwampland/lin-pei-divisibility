# Net gauging and elliptic transfer

Research date: 2026-10-22. This is a new general transfer argument, using the supplied 2026-09-25 VOA–net theorem at commit `1581d4c` as an accepted input. The arithmetic step is inherited from the old unit's [finite-group elliptic congruence](../../lin-pei-divisibility/work/finite-group-elliptic-congruence.md). The new step verifies its analytic and normalization hypotheses through abelian subgroups, without assuming that the full fixed-point VOA is strongly rational. The argument is at author-research stage and has not received an independent review.

## Statement

Let \(V\) be a strongly rational holomorphic unitary VOA of central charge \(24n\), \(n\ge1\), and let \(G\le\operatorname{Aut}_u(V)\) be finite. Put \(A=A_V\), and let \([\alpha]\in H^3(G,U(1))\) be the anomaly of the net's \(G\)-twisted soliton category. Assume \([\alpha]=0\), and choose one coherent trivialization. Let \(B\) be the corresponding magnetic holomorphic local extension of \(A^G\). Define

\[
D_V=\dim V_n,\qquad
D_B=\dim\ker(L_0^B-n).
\]

Then

\[
\begin{aligned}
|G|\text{ odd}&\quad\Longrightarrow\quad
|G|D_B\equiv D_V\pmod4,\\
3\nmid|G|&\quad\Longrightarrow\quad
|G|D_B\equiv D_V\pmod3.
\end{aligned}
\tag{1}
\]

In particular, if \(\gcd(|G|,6)=1\), then

\[
\frac{24}{\gcd(24,2n)}\mid D_B
\quad\Longleftrightarrow\quad
\frac{24}{\gcd(24,2n)}\mid D_V.
\tag{2}
\]

Here \(B\) is an actual conformal net with its vacuum representation. Strong rationality of \(V^G\), existence of an algebraically holomorphic VOA reconstructing \(B\), and a character-modularity theorem for arbitrary completely rational nets are not hypotheses.

If \(W\) is an actual unitary strongly rational holomorphic VOA and its associated net is isomorphic to this \(B\) as a conformal net, then \(D_B=\dim W_n\), so (1)–(2) apply to the two VOA endpoints.

## Net datum and subgroup compatibility

The supplied [main theorem](../input/openai/unitary-voa-conformal-nets/main.tex) makes \(A\) completely rational and holomorphic. Finite-group net orbifold theory makes \(A^G\) completely rational. The twisted sectors can be represented by localized transportable endomorphisms \(\rho_g\) of the same quasi-local algebra, one simple sector in each degree \(g\), and product intertwiners

\[
u_{g,h}:\rho_g\rho_h\longrightarrow\rho_{gh}.
\]

Their associativity defect is \(\alpha\). These are the concrete data behind [Müger, arXiv:math/0403322, Theorem 3.12, Corollary 4.7 and Remark 4.8](https://arxiv.org/abs/math/0403322). Equivariantization identifies the orbifold sectors with the corresponding twisted group double.

Use the chosen trivialization to make the product intertwiners coherent. The induced conjugation intertwiners then give genuine unitary \(C_G(g)\)-actions \(U_g\) on the twisted Hilbert spaces \(\mathcal H_g\), commuting with their conformal-energy operators. In the untwisted-double labeling, restriction to \(A^G\) has the form

\[
\mathcal H_g
\cong
\bigoplus_{\chi\in\operatorname{Irr}C_G(g)}
E_\chi\otimes\mathcal H_{[g,\chi]},
\qquad
U_g(h)=\bigoplus_\chi\chi_{\mathrm{op}}(h)\otimes1.
\tag{3}
\]

The normalization of \(U_g\) is part of this same coherent choice; the actions are not independently rephased for different pairs.

For every subgroup \(H\le G\), retain the very same \(\rho_h\), product intertwiners \(u_{h,k}\), and conjugation intertwiners, with indices in \(H\). This is the \(H\)-twisted soliton system of \(A\): the definition of a \(g\)-twisted localized endomorphism depends on \(g\) and its action on \(A\), not on the ambient finite group. Its associator and trivialization are the restrictions of the global ones. Likewise, restriction of the actual centralizer operators gives \(U_g|_{C_H(g)}\).

Consequently, for \(g,h\in H\) commuting, the Hilbert space, conformal-energy operator and insertion operator used in

\[
F_{g,h}(\tau)
=\operatorname{Tr}_{\mathcal H_g}
\left(U_g(h)q^{L_0-n}\right)
\tag{4}
\]

are the same whether the pair is viewed in \(G\) or in \(H\). This is the needed subgroup compatibility. It is restriction of concrete soliton data, not an identification of unrelated projective trace normalizations.

The magnetic extension exists as a local Q-system extension. In the chosen gauge its underlying \(A^G\)-sector is \(\bigoplus_{[g]}[g,1]\), and its vacuum Hilbert space is

\[
\mathcal H_B
\cong\bigoplus_{[g]}\mathcal H_g^{C_G(g)}.
\tag{5}
\]

This is the \(K=G\), trivial-cocycle case of [Evans–Gannon, arXiv:1804.11145, Corollary 2, equation (3.5), and §3.2](https://arxiv.org/abs/1804.11145). A different coherent trivialization incorporates its discrete-torsion choice in the same data and changes the corresponding magnetic extension consistently.

## Cyclic analytic control

Fix \(g\in G\), and set \(C=\langle g\rangle\). The finite-solvable orbifold theorem gives strong rationality of \(V^C\). Its unitary structure is inherited from \(V\), and the strongly local fixed-point identification is

\[
A_{V^C}=A^C.
\]

The former input is [Carnahan–Miyamoto, arXiv:1603.05645, main theorem and solvable-group consequence](https://arxiv.org/abs/1603.05645); the latter is [CKLW, arXiv:1503.01260, Proposition 7.6](https://arxiv.org/abs/1503.01260).

The restriction of \(\mathcal H_g\) to \(A^C\) is a finite sum of finite-index sectors, as in (3) for the cyclic group. Apply the supplied module equivalence to the strongly rational base \(V^C\). This identifies those sectors with Hilbert completions of grading-restricted ordinary \(V^C\)-modules, with their actual conformal Hamiltonians. Hence every energy eigenspace in \(\mathcal H_g\) is finite dimensional, the spectrum is bounded below, and

\[
\operatorname{Tr}_{\mathcal H_g}|q|^{L_0}<\infty
\qquad(0<|q|<1).
\tag{6}
\]

Since \(U_g(h)\) is unitary and commutes with \(L_0\), every trace (4) converges absolutely and locally uniformly on the upper half-plane. This establishes holomorphicity without applying any arbitrary-net character theorem.

## Abelian modular normalization

Fix a commuting pair \((g,h)\), and put \(H=\langle g,h\rangle\). This finite subgroup is abelian. The same fixed-point theorem makes \(U=V^H\) strongly rational and unitary, and the supplied equivalence identifies its modules with all finite-index sectors of \(A^H\).

The global trivialization restricts to \(H\), so its sector category is identified with \(\mathcal Z(\mathrm{Vec}_H)\). In this identification the original extension \(A^H\subset A\) is the electric extension. The local magnetic Q-system \(\bigoplus_{a\in H}[a,1]\), constructed from the restricted data, gives a holomorphic net extension \(B_H\supset A^H\).

Apply the supplied [finite-index extension correspondence](../input/openai/unitary-voa-conformal-nets/08-exhaustion.tex) to this actual Q-system over the already strongly rational VOA \(U\). It produces a CFT-type VOA extension \(W_H\supset U\) with

\[
A_{W_H}=B_H
\]

over the embedded base and with the same Q-system. In particular, both the electric summands occurring in \(V\) and the magnetic summands occurring in \(W_H\) have integer conformal weights. Only this integral grading of the local extension is needed below. No assertion about \(V^G\) is used.

The ribbon-normalization argument in the inherited [finite-group elliptic note](../../lin-pei-divisibility/work/finite-group-elliptic-congruence.md#ribbon-normalization) now applies to this abelian \(H\). Briefly, the ratio of the actual and standard ribbon twists is a tensor automorphism of the identity. It is one on the electric and magnetic summands, which tensor-generate all \([a,\chi]\), so the actual twist is the standard one. The character \(S\)-matrix then agrees with the normalized double matrix: its possible common sign is fixed by the modular relation and \(c=24n\).

Write \(z^H_{a,\chi}\) for the actual \(U\)-module character associated with \([a,\chi]\). The character matrices are therefore

\[
S^H_{(a,\chi),(b,\psi)}
=\frac1{|H|}\overline{\chi(b)}\,\overline{\psi(a)},
\qquad
T^H_{(a,\chi)}=\chi(a).
\tag{7}
\]

By subgroup compatibility and (3),

\[
F_{a,b}=\sum_{\chi\in\widehat H}\chi(b)z^H_{a,\chi}
\qquad(a,b\in H).
\tag{8}
\]

Character orthogonality applied to (7)–(8) gives

\[
F_{g,h}(-1/\tau)=F_{h,g^{-1}}(\tau),
\qquad
F_{g,h}(\tau+1)=F_{g,gh}(\tau).
\tag{9}
\]

Both transformations remain within the same \(H=\langle g,h\rangle\). Thus the local calculation proves (9) for every raw commuting pair in \(G\), in the one global normalization. No full-group VOA orbifold category or character theorem has been substituted for this calculation.

Taking \(H=\langle g\rangle\) in the same argument shows that every energy in \(\mathcal H_g\) lies in \(\frac1{\operatorname{ord}(g)}\mathbb Z\): the \(T\)-eigenvalues in (7) are roots of unity of that order. If \(E\) is the exponent of \(G\), then

\[
F_{g,h}\in\mathbb Z[\zeta_E]((q^{1/E})).
\tag{10}
\]

Indeed \(U_g(h)\) is a genuine finite-order operator on each finite-dimensional energy eigenspace, so its trace is a cyclotomic integer. Coherent conjugation intertwiners also make the functions invariant under simultaneous conjugation of \((g,h)\).

## Actual endpoint trace

Taking invariant subspaces in (5) and using finite-group averaging gives

\[
\begin{aligned}
Z_B(\tau)
&=\sum_{[g]}\frac1{|C_G(g)|}
  \sum_{h\in C_G(g)}F_{g,h}(\tau)\\
&=\frac1{|G|}
  \sum_{\substack{g,h\in G\\gh=hg}}F_{g,h}(\tau).
\end{aligned}
\tag{11}
\]

This is the trace of the actual vacuum Hilbert space of \(B\); it is not a formal orbifold ansatz. Equation (6) proves convergence and finite-dimensional energy spaces for this finite sum. Since \(B\) is a local bosonic conformal-net extension, its vacuum rotation representation has nonnegative integer energy spectrum; the central charge remains \(24n\). Thus

\[
Z_B=q^{-n}\sum_{m\ge0}\dim\ker(L_0^B-m)q^m
\in\mathbb Z((q)).
\tag{12}
\]

Equation (9) permutes the raw commuting pairs, so (11) is modular invariant. It is holomorphic on the upper half-plane and has a finite cusp pole. Consequently

\[
Z_B=P_B(j),\qquad P_B\in\mathbb Z[j].
\tag{13}
\]

The integrality of the polynomial coefficients follows by successively subtracting the leading Laurent coefficient times a power of the monic series \(j=q^{-1}+744+\cdots\). The same holds for \(Z_V=P_V(j)\).

## Arithmetic transfer

The hypotheses used by the arithmetic part of the inherited note have now all been supplied: a finite raw-pair family, exact phase-free covariance, cyclotomic integral Laurent coefficients, and the actual integral endpoint identity (11).

For completeness, its mechanism is short. The monic product

\[
\prod_{\substack{g,h\in G\\gh=hg}}(X-F_{g,h}(\tau))
\]

has coefficients in \(\mathbb Z[\zeta_E][j]\). Therefore every \(F_{g,h}(i)\) and \(F_{g,h}(\rho)\), with \(\rho=(-1+\sqrt{-3})/2\), is an algebraic integer. At \(i\), the operation \((g,h)\mapsto(h,g^{-1})\) has four-element orbits away from \((1,1)\) when \(|G|\) is odd. At \(\rho\), the order-three operation \((g,h)\mapsto(h^{-1},gh^{-1})\) has only the trivial fixed pair when \(3\nmid|G|\).

Using (11), these give

\[
\begin{aligned}
|G|P_B(1728)-P_V(1728)&\in4\mathbb Z
&&(|G|\text{ odd}),\\
|G|P_B(0)-P_V(0)&\in3\mathbb Z
&&(3\nmid|G|).
\end{aligned}
\]

Finally, the inherited constant-coefficient identity

\[
[q^0]P(j)\equiv P(0)\pmod{24}
\qquad(P\in\mathbb Z[j])
\]

proves (1). Since the target is equivalently \(12\mid nD\), invertibility of \(|G|\) modulo 12 proves (2).

## Arbitrary holomorphic extension over a finite fixed net

The full-group anomaly-zero premise can be replaced by the existence of an actual irreducible finite-index holomorphic local extension.

Let \(G\le\operatorname{Aut}_u(V)\) be any finite group, with possibly nonzero anomaly, and let \(B\supset A^G\) be an irreducible finite-index holomorphic local extension. The Q-system classification in Evans–Gannon Corollary 2 supplies a subgroup \(K\le G\), a trivialization of \(\alpha|_K\), and its cocycle choice. The electric subalgebra of this Q-system corresponds to the actual intermediate net \(A^K\). The remaining extension over \(A^K\) is exactly the magnetic \(K\)-extension for that choice.

This factorization uses the original electric extension \(A^G\subset A\): it is the subgroup–intermediate-extension correspondence, followed by the magnetic Q-system. It does not replace \(B\) by an unrelated net with the same abstract modular category. The classification identifies the composite Q-system over \(A^G\) with that of \(B\), so their local extensions are isomorphic over that base.

Apply (1) to \(K\). The multiplier is \(|K|\), not \(|G|\):

\[
\begin{aligned}
|K|\text{ odd}&\Longrightarrow |K|D_B\equiv D_V\pmod4,\\
3\nmid|K|&\Longrightarrow |K|D_B\equiv D_V\pmod3.
\end{aligned}
\tag{14}
\]

In particular, \(\gcd(|G|,6)=1\) guarantees \(\gcd(|K|,6)=1\), and hence full Lin–Pei equivalence between \(D_V\) and \(D_B\) for every such irreducible finite-index holomorphic local extension. If the endpoint is the associated net of an actual target VOA \(W\), the same assertion holds for \(\dim W_n\).

## Scope

This removes the full fixed-point-VOA strong-rationality premise from a general arithmetic transfer mechanism in the unitary setting. It also constructs and controls actual magnetic net endpoints for all finite anomaly-zero unitary actions.

It does not show that an arbitrary reconstructed net endpoint is strongly rational as a VOA; it does not supply a universal chain from an arbitrary \(V\) to a seed with known divisibility; and it does not establish either prime component when the relevant subgroup order is divisible by that prime. The original nonunitary target remains separate. No family-by-family verification or full VOA–TMF correspondence is asserted.
