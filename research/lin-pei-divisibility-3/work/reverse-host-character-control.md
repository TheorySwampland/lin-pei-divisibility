# Reverse realization and host character

## Result

The closure constructions in Dong–Li–Ren–Wang, [*Reverse Module Categories of Vertex Operator Algebras*, arXiv:2610.26907v1](https://arxiv.org/html/2610.26907v1), have three different effects on a holomorphic host:

| Operation | Holomorphic host | Character effect |
| --- | --- | --- |
| Coset extraction, Proposition 3.6 and Corollary 3.7 | The same supplied host \(H\) | Exact conservation of \(Z_H\) |
| Tensor product, Lemma 3.8 | \(H_1\otimes H_2\) | \(Z_{H_1}Z_{H_2}\) |
| Mirror extension, Theorem 3.9, followed by diagonal gluing | In general a new host \(H_A\), with \(c(H_A)=c(H)\) | \(f^{\mathsf T}g\mapsto f^{\mathsf T}b^{\mathsf T}b\,g\) |
| Orbifold reverse realization, Theorem 4.3, followed by gluing | A host with additional holomorphic input \(X,Y\) | Central charge increases by \(c_X+c_Y\); full orbifold-sector characters are needed |

In particular, the assertion that all these operations merely decompose the original host is false. The extension operation supplies a genuine way of changing a holomorphic character at fixed central charge. Its exact critical-coefficient change is a finite contraction with the branching matrix, displayed below. The closure theorem does not make that contraction vanish modulo 24.

This note adopts the cited construction results in their hypotheses and tracks their objects. It does not reprove their categorical arguments. The paper's term *strongly regular* includes strict positivity of every non-vacuum irreducible module weight; that is stronger than the target's definition of strongly rational.

## Setup

Choose strongly regular VOAs \(V,U\) and a supplied holomorphic host

\[
H\cong\bigoplus_{i\in I}V_i\otimes U_i,
\qquad V_0=V,\quad U_0=U,
\]

with \(V,U\) mutual commutants. The indexing is the one in Theorem 3.9. Put

\[
f_i=\operatorname{ch}_{V_i},\qquad
g_i=\operatorname{ch}_{U_i},\qquad
Z_H=f^{\mathsf T}g.
\]

All characters use their own factor's vacuum shift, so products use the shift by \((c_V+c_U)/24\). Contragredient modules have identical ordinary characters. Therefore the harmless dual-label permutations in the mirror functors do not alter any formula below.

When \(c_H=24n\), use the established reduction

\[
Z_H=P_H(j),\qquad a_H=P_H(0),\qquad
a_H\equiv\dim H_n\pmod{24}.
\]

The target for this host is \(12\mid n a_H\).

## Coset conservation

Let \(V^{(1)}\subset V\) satisfy Proposition 3.6, and write \(C=\operatorname{Com}_V(V^{(1)})\). Its proof forms

\[
R=\operatorname{Com}_H(V^{(1)}),
\qquad V^{(1)}\otimes R\subset H.
\]

The proof establishes the double-commutant condition inside this same \(H\). It does not replace \(H\) by another VOA. Hence

\[
c_{\mathrm{new\ host}}=c_H,
\qquad Z_{\mathrm{new\ host}}=Z_H,
\qquad a_{\mathrm{new\ host}}=a_H.
\]

Different decompositions of the character are branching identities for one graded vector space. Any chain consisting only of these coset operations preserves the entire host character, not merely its residue.

## Tensor control

For hosts of charges \(24n_1,24n_2\), the tensor construction gives

\[
P_{H_1\otimes H_2}(j)=P_{H_1}(j)P_{H_2}(j),
\qquad a_{H_1\otimes H_2}=a_{H_1}a_{H_2}.
\]

Thus the Lin–Pei condition is closed under this operation. Indeed, if \(12\mid n_i a_i\), then

\[
(n_1+n_2)a_1a_2
=(n_1a_1)a_2+(n_2a_2)a_1
\equiv0\pmod{12}.
\]

The fifth-batch elliptic-point calculation gives the stronger control when intermediate holomorphic factors have central charge \(8m\) not divisible by 24. Write

\[
\gamma=E_4/\eta^8,\qquad \gamma^3=j,
\qquad Z_{H_i}=\gamma^{r_i}P_i(j),\quad
r_i\equiv c(H_i)/8\pmod3,\quad 0\le r_i<3.
\]

If the tensor product has central charge divisible by 24, \(\sum_i r_i\) is a multiple of three. If any \(r_i\ne0\), that sum is positive, and

\[
Z_{\otimes_i H_i}
=j^{(\sum_i r_i)/3}\prod_iP_i(j)
\]

has polynomial value zero at \(j=0\). Therefore tensor-only central-charge correction from a holomorphic charge \(8\) or \(16\pmod{24}\) gives \(a=0\) exactly. It cannot create a counterexample. This does not apply after a mixed-sector extension has replaced the tensor-product host.

## Mirror-extension formula

Choose a simple conformal extension

\[
A\!\downarrow_V=\bigoplus_i m_iV_i.
\]

Theorem 3.9 supplies its mirror

\[
B\!\downarrow_U=\bigoplus_i m_iU_i'.
\]

Let \(A_\alpha\) run over all irreducible local \(A\)-modules, and let

\[
A_\alpha\!\downarrow_V
=\bigoplus_i b_{\alpha i}V_i
\]

define the integral nonnegative branching matrix \(b\). The mirror equivalence carries these local modules to local \(B\)-modules with the same branching coefficients, up to dual labels. Diagonal gluing of the local categories therefore gives a holomorphic host with

\[
\boxed{Z_{H_A}=f^{\mathsf T}Z_Ag,
\qquad Z_A=b^{\mathsf T}b.}
\]

This is a direct graded-dimension calculation: expand each summand \(A_\alpha'\otimes\tau_A(A_\alpha)\), then sum over \(\alpha\). It is the chiral counterpart of the usual type-I modular-invariant matrix. The local-module/extension correspondence used here is [Huang–Kirillov–Lepowsky, Theorems 3.2–3.5](https://arxiv.org/html/1406.3420v1); diagonal gluing is [Creutzig–Kanade–McRae, Theorem 5.10](https://arxiv.org/html/1906.00119v2).

Both conformal extensions preserve their factor central charges. Consequently

\[
c(H_A)=c_A+c_B=c_V+c_U=c_H.
\]

But the original host need not contain \(A\). If \(A\ne V\) embedded in \(H\) compatibly and commuted with the original \(U\), it would lie in \(\operatorname{Com}_H(U)=V\), a contradiction. Correspondingly, \((Z_A)_{0i}=m_i\), whereas the original pairing matrix is the identity. The sector decomposition changes even when coincident ordinary characters happen to obscure some entries.

### Critical contraction

Suppose \(c_H=24n\), and write

\[
f_i=q^{h_i-c_V/24}\sum_{r\ge0}d_i(r)q^r,
\qquad
g_j=q^{k_j-c_U/24}\sum_{s\ge0}e_j(s)q^s.
\]

Define the finite critical matrix

\[
K_{ij}(n)=
\sum_{\substack{r,s\ge0\\r+s=n-h_i-k_j}}
d_i(r)e_j(s),
\]

with value zero when the constraint has no solutions. Then

\[
\boxed{
a_{H_A}-a_H\equiv
\sum_{i,j}\bigl((b^{\mathsf T}b)_{ij}-\delta_{ij}\bigr)K_{ij}(n)
\pmod{24}.}
\]

Thus the exact additional statement needed to transfer the target from \(H\) to \(H_A\) is

\[
12\ \bigm|\ n\sum_{i,j}
\bigl((b^{\mathsf T}b)_{ij}-\delta_{ij}\bigr)K_{ij}(n).
\]

It is weaker than conservation modulo 24. The reverse-category closure theorem establishes neither arithmetic assertion. The topological data give the branching matrix and conformal weights modulo one; \(K(n)\) additionally uses actual weight lifts and graded multiplicities through the critical degree. This isolates the new required spectral input.

A useful immediate conservation criterion is that every changed pair satisfies \(h_i+k_j>n\). Then the contraction vanishes exactly. Otherwise the formula is an explicit finite test, without any free choice of an endpoint residue independent of the realized extension and its spectra.

## Orbifold bookkeeping

To avoid the source's repeated letter \(W\), write the two auxiliary holomorphic VOAs in the proof of Theorem 4.3 as \(X,Y\). The constructed reverse partner is

\[
R_G=(U\otimes X\otimes Y)^G
=U\otimes(X\otimes Y)^G,
\]

where \(G\) acts trivially on \(U\). Here \(X\) supplies a faithful action and \(Y\) supplies the required anomaly class. Therefore

\[
c(R_G)=c_U+c_X+c_Y,
\qquad c(H_G)=c_H+c_X+c_Y
\]

for the holomorphic host \(H_G\) obtained by subsequently gluing \(V^G\) to \(R_G\).

The partner's vacuum character is explicitly

\[
\operatorname{ch}_{R_G}(\tau)
=\frac{\operatorname{ch}_{U}(\tau)}{|G|}
\sum_{g\in G}T_g^X(\tau)T_g^Y(\tau),
\]

where \(T_g^X=\operatorname{Tr}_X(gq^{L_0-c_X/24})\). This is only the vacuum character of the reverse partner. The new holomorphic character requires all matched simple-module characters:

\[
Z_{H_G}(\tau)
=\sum_a\operatorname{ch}_{M_a^{V^G}}(\tau)
\operatorname{ch}_{\tau_G(M_a)^{R_G}}(\tau).
\]

In particular, the theorem does not identify \(H_G\) with \(H\otimes X\otimes Y\), nor does it provide a compatible \(G\)-action on the original host \(H\). Replacing the last formula by a simple average of the original host's character would require extra data. Twisted-sector characters are the missing spectral input, not merely the anomaly label.

### Auxiliary charge control

The faithful-action auxiliary need not have unspecified charge. Choose a faithful permutation action \(G\hookrightarrow S_d\), let \(K=V_{E_8}^{\otimes3}\), and take \(X=K^{\otimes d}\). Then

\[
c_X=24d,\quad Z_X=j^d,\quad
T_g^X(\tau)=\prod_{\text{cycles }C\text{ of }g}j(|C|\tau).
\]

The anomaly auxiliary can likewise be chosen with central charge divisible by 24 in the reconstruction cited by the paper. Evans–Gannon, [arXiv:1804.11145v1, §4.9](https://arxiv.org/html/1804.11145v1), starts with a charge-24 holomorphic seed, takes a permutation orbifold by a finite extension \(\widetilde G\subset S_k\), and takes a conformal extension realizing the desired twisted double. All those steps preserve central charge \(24k\). The subsequent regular-algebra extension to the holomorphic \(Y\) also preserves that charge. Its character has the form

\[
Z_Y=\sum_{\chi\in\operatorname{Irr}(G)}
\dim(\chi)\,\operatorname{ch}_{Q_{[e,\chi]}},
\]

for the intermediate twisted-double realization \(Q\). The reconstruction specifies categorical multiplicities; computing the endpoint still requires these ordinary characters.

When the original host has charge \(24n\), these choices give

\[
c(H_G)=24(n+d+k).
\]

The raw tensor \(H\otimes X\otimes Y\) has a factor \(j^d\) in its character. That does **not** imply the separately glued host \(H_G\) has the same factor: gluing can replace its sector coupling, just as the mirror-extension formula does.

For scope, the auxiliary-existence claim is used here when the required orbifold rationality holds. The cited Gannon–Riesen [arXiv:2410.00809v1, Theorem 3.2](https://arxiv.org/html/2410.00809v1) explicitly retains the orbifold-rationality conjecture for general finite groups and states that it is unnecessary for solvable groups. These character formulas do not remove that hypothesis.

## Nonconservation is substantive

There is no universal principle that replacing a Lagrangian extension at fixed central charge preserves \(P(0)\bmod24\). The minus-one orbifold of the Niemeier lattice VOA with root system \(A_2^{12}\) replaces its weight-one Lie algebra \(A_{2,1}^{12}\) by \(A_{1,4}^{12}\). The construction and correspondence are recorded in Kawasetsu–Lam–Lin, [arXiv:1611.07655v2](https://arxiv.org/html/1611.07655v2), Introduction and Table 1, case (A), \(n=1\). Thus

\[
D_{\mathrm{lattice}}=12\cdot8=96,
\qquad D_{\mathrm{orbifold}}=12\cdot3=36,
\]

and at charge 24 the character polynomials are

\[
P_{\mathrm{lattice}}=j-648,
\qquad P_{\mathrm{orbifold}}=j-708.
\]

The endpoint changes by \(-60\equiv12\pmod{24}\). Both still satisfy Lin–Pei divisibility. This example concerns general orbifold/Lagrangian replacement; it is not claimed to realize every detail of the particular matched-mirror \(b^{\mathsf T}b\) transformation above.

## Threefold permutation obstruction

The preceding tensor observation can be strengthened to include **all** holomorphic extensions of the threefold cyclic and symmetric fixed-point algebras. This is a fifth-batch author derivation, awaiting independent review.

**Proposition.** Let \(H\) be any strongly rational holomorphic complex VOA of central charge \(8m\), with \(m\ge1\) and \(3\nmid m\), and put \(V=H^{\otimes3}\). Let \(C_3\) and \(S_3\) act by the standard permutations. Then:

* \(V^{C_3}\) has only one strongly rational holomorphic conformal extension, namely \(V\), up to isomorphism of extensions.
* \(V^{S_3}\) has exactly two such extension classes. Representatives are \(V\) and
    \[
    H\otimes B,\qquad
    B=(H\otimes H)^{\operatorname{orb}(C_2)},
    \]
    where \(C_2\) exchanges the two factors.
* Every resulting charge-\(24m\) character is divisible by \(j\). In particular, its polynomial value \(P(0)\) is zero, and its critical coefficient is divisible by 24.

**Proof.** For an \(\ell\)-cycle acting on \(H^{\otimes\ell}\), the permutation-twisted vacuum module has lowest weight

\[
\rho_\ell=\frac{c_H}{24}\left(\ell-\ell^{-1}\right).
\]

This follows from the explicit permutation-module construction of Barron–Dong–Mason, [arXiv:math/9803118](https://arxiv.org/abs/math/9803118). Hence the three-cycle and transposition have

\[
\rho_3=\frac{8m}{9},\qquad
\rho_2=\frac m2.
\]

Their cyclic types are consequently

\[
t_3=9\rho_3\pmod3=8m\pmod3\ne0,
\qquad
t_2=4\rho_2\pmod2=0.
\]

The cyclic type and extension criteria are those of van Ekeren–Möller–Scheithauer, [arXiv:1507.08142](https://arxiv.org/abs/1507.08142), §5, especially Theorem 5.16. In the \(C_3\) case the quadratic form is

\[
q(i,j)=\frac{3ij+i^2t_3}{9}\pmod1.
\]

For \(i\ne0\pmod3\), its numerator is nonzero modulo three, so such a sector cannot have integral weight. The unique maximal isotropic subgroup is the untwisted one \(i=0\), which reconstructs \(V\).

For \(S_3\), the fixed-point VOA is strongly rational because \(S_3\) is solvable. Its non-vacuum module weights are positive: a nontrivial permutation-twisted module has positive minimum by the displayed formula, while a nontrivial constituent of the untwisted vacuum module cannot contain the vacuum vector. The orbifold category is therefore \(\mathcal Z(\operatorname{Vec}_{S_3}^{\omega})\); see Gannon–Riesen, Theorem 3.1, cited above. The restrictions of \([\omega]\) to \(C_3\) and \(C_2\) are respectively nontrivial and trivial by the computed types.

Evans–Gannon, Corollary 2 and §3.2, classifies all holomorphic extensions of a holomorphic orbifold using subgroups \(K\) on which the anomaly restricts trivially, together with a class in \(H^2(K,\mathbb C^\times)\). Up to conjugacy, the subgroups of \(S_3\) are \(1,C_2,C_3,S_3\). The anomaly excludes the last two. Both remaining subgroups have trivial \(H^2(K,\mathbb C^\times)\), so there are exactly two extension classes.

They can be identified without an explicit group-double branching calculation. One is \(V\). Since a transposition has type zero and positive twisted minimum, the cyclic orbifold theorem gives a second holomorphic extension \(V^{\operatorname{orb}(C_2)}\) of \(V^{C_2}\), hence of \(V^{S_3}\). It contains transposition-twisted sectors, whereas \(V\) has only untwisted support, so these are distinct extension classes. As the third tensor factor is untouched, the cyclic construction factors as

\[
V^{\operatorname{orb}(C_2)}
\cong H\otimes(H^{\otimes2})^{\operatorname{orb}(C_2)}
=H\otimes B.
\]

Finally, \(c_B=16m\). Both \(8m\) and \(16m\) are nonzero modulo 24. The tensor-control calculation gives a \(j\)-factor for \(H\otimes B\), as it does for \(H^{\otimes3}\). This proves the proposition. No unitarity assumption enters. The groups used here are solvable, so the auxiliary all-finite-group rationality qualification above is not needed.

The same conclusion covers the remaining permutation subgroups \(1\) and \(C_2\) of \(S_3\). Thus no single threefold permutation fixed-point construction, followed by an arbitrary holomorphic extension of that fixed-point algebra, can repair the tensor endpoint obstruction for a seed with \(c_H\not\equiv0\pmod{24}\).

## Arithmetic boundary

Coset and tensor closure have complete host-level character control and cannot generate a violation from eligible hosts already satisfying the target. Mirror extension is the first operation in this list that can replace the coupling matrix at fixed central charge. Orbifold reverse realization additionally supplies holomorphic anomaly data and twisted sectors. Neither operation supplies an independently adjustable residue: it supplies a concrete finite spectral contraction whose divisibility remains to be established or violated by an actual construction.

The sharp next datum for the mirror route is therefore a realizable \(b\) together with the critical matrix \(K(n)\), for which the boxed contraction fails the target modulus. No such instance is produced here, and no host-character conservation claim is made for that step. The threefold proposition closes one specific attempt to evade the tensor obstruction by permutation gauging, uniformly for every eligible seed.
