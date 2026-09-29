# Extended doubling and actual lattice recognition

The scope gap recorded in [the reverse-orbifold note](reverse-orbifold.md) can be resolved by reconstructing the recognition argument from accessible primary results. The reconstruction applies to the given VOA at every positive central charge divisible by eight. It does not depend on the central-charge-24 classification or on existence of another VOA having the same code.

The full entry, fixed problem, and Markdown skill were read on 2026-09-29. Only this new note is edited in this task.

## Result

Let \(V\) be a strongly rational holomorphic framed VOA of central charge \(r=8k\), \(k\ge1\), with structure codes \((C,D)\) of length \(2r\). Suppose that, after permuting the frame coordinates,

\[
D\subset\mathcal D(E)
=d(E)+\langle\ell(\mathbf1)\rangle,
\]

where \(E\subset\mathbb F_2^r\) is doubly even and

\[
d(a_1,\ldots,a_r)=(a_1,a_1,\ldots,a_r,a_r),
\qquad
\ell(\mathbf1)=(1,0,\ldots,1,0).
\]

Then there is a positive-definite even unimodular lattice \(L\) of rank \(r\) such that the actual \(V\) is isomorphic to \(V_L\) or to its standard inversion orbifold \(\widetilde V_L\). More precisely, either \(V\) is already a lattice VOA, or a single even Miyamoto-product reduction produces \(V_L\) and its reverse involution is conjugate to a lift of lattice inversion.

Consequently, when \(r=24n\), the [lattice theorem](voa-route.md) and [inversion-orbifold theorem](lattice-prime-orbifold.md) give the stronger uniform conclusion

\[
\boxed{12\mid\dim V_n.}
\tag{1}
\]

This implies the full Lin–Pei divisor \(12/\gcd(12,n)\) for every \(n\ge1\) in this family. It is a recognition criterion for the previously proved lattice and inversion-orbifold family.

## Primary input and provenance

The original Lam article, [*On the Constructions of Holomorphic Vertex Operator Algebras of Central Charge 24*, DOI 10.1007/s00220-011-1212-2](https://doi.org/10.1007/s00220-011-1212-2), was not accessible in full. Its Theorem 3.9 is restated without a length restriction in [Lam–Shimakura, arXiv:1010.5303v2, Theorem 2.19](https://arxiv.org/abs/1010.5303v2). The proof below does not rely on inferring the original theorem's ambient scope from that restatement.

The directly inspected primary inputs are:

* [Lam–Yamauchi, arXiv:math/0605176v3](https://arxiv.org/abs/math/0605176v3): Theorem 5.6 gives the actual code-VOA simple-current sectors; Lemma 4.12 gives fusion with a code-coset module and its conformal-weight change; Corollary 5.8 gives the induced twisted module; Theorem 5.12 gives the code enlargement; Proposition 2.3 and Corollary 5.10 supply the extension properties and holomorphicity. The actual reduction and its reverse were source-audited in [framed-orbifold.md](framed-orbifold.md).
* [Dong–Griess–Höhn, arXiv:q-alg/9707008, Lemma 3.1](https://arxiv.org/abs/q-alg/9707008): the code VOA for \(\{00,11\}\) is the rank-one norm-four lattice VOA \(V_{2\mathbb Z}\). Its weight-one generator lies in the \((1/2,1/2)\) Ising constituent. Appendix D, “Lifting minus the identity,” proves that all lifts of lattice inversion form one conjugacy orbit under the lattice torus.
* [Dong–Mason, arXiv:math/0201318, Theorems 1–3](https://arxiv.org/abs/math/0201318): the weight-one Lie algebra of a strongly rational VOA is reductive, its rank is at most the effective central charge, and equality of rank, effective central charge, and central charge characterizes positive-definite even lattice VOAs. For a holomorphic VOA the effective central charge equals the central charge. The proof in Section 6 constructs the lattice from the momenta for the chosen Cartan subalgebra, which permits the Heisenberg space below to be retained in the lattice identification.

These results have no central-charge-24 hypothesis. Their hypotheses match the problem's strongly rational class; in particular self-contragredience and CFT type imply the strong-CFT condition used by Dong–Mason.

## Pair code and its Heisenberg space

For each coordinate pair let \(u_i\) be its weight-two word \((11)\), supported on that pair and zero elsewhere. Define

\[
H=\langle u_1,\ldots,u_r\rangle=d(\mathbb F_2^r),
\qquad
H_0=d(\operatorname{Even}_r).
\]

For every \(\alpha\in\mathcal D(E)\), the pair parity

\[
\langle u_i,\alpha\rangle
\]

is independent of \(i\): it is zero on \(d(E)\) and one on \(\ell(\mathbf1)+d(E)\). Thus

\[
H_0\subset D^\perp=C,
\tag{2}
\]

and all the words \(u_i\) lie in the same coset of \(C\).

The code VOA \(V_H\), when contained in a VOA under consideration, is

\[
V_H\cong\bigotimes_{i=1}^r V_{2\mathbb Z}
\cong V_{(2\mathbb Z)^r}.
\tag{3}
\]

This is an actual subalgebra with the same conformal vector. Its weight-one space \(\mathfrak h\) has dimension \(r\), is abelian, and is spanned by the highest-weight vectors of the code constituents indexed by the \(u_i\). These are the rank-one Heisenberg currents in Lemma 3.1.

The operators of \(\mathfrak h\) act semisimply: restrict the ambient VOA to the rational lattice subalgebra (3), whose irreducible modules have simultaneous diagonalizable Heisenberg zero modes. In particular \(\mathfrak h\) is a toral subalgebra of the ambient weight-one Lie algebra. Dong–Mason gives

\[
r\le\operatorname{rank}V_1\le\widetilde c=c=r
\]

whenever (3) is present in a holomorphic ambient VOA. Hence \(\mathfrak h\) is a Cartan subalgebra, and the ambient VOA is a lattice VOA. Its lattice is unimodular by holomorphicity.

## Recognition of the given VOA

If \(D\subset d(E)\), every pair word \(u_i\) is orthogonal to \(D\). Therefore \(H\subset C\), and \(V_H\subset V_C\subset V\). The preceding argument identifies the given \(V\) as \(V_L\).

Otherwise set \(\delta=u_1\). Then \(\delta\notin C\), \(\delta\) is even, and

\[
D_0=D\cap\delta^\perp=D\cap d(E)
\]

has codimension one in \(D\). Let \(g=\tau_\delta\), and use the actual fixed algebra

\[
A=V^g=\bigoplus_{\alpha\in D_0}V^\alpha.
\]

The code enlargement theorem applied to this particular \(A\) gives

\[
C'=C+\langle\delta\rangle=D_0^\perp,
\qquad
W=A\oplus B_0,
\qquad
B_0=\bigoplus_{\alpha\in D_0}J_\delta\boxtimes_{V_C}V^\alpha.
\tag{4}
\]

All original modules and the original multiplication of \(A\) are retained. The extension is holomorphic because \(C'=D_0^\perp\); it is strongly rational and has the same central charge. No part of this step requires \(r\) to be divisible by 24. The relevant conformal-weight change is \(\langle\delta,\alpha\rangle/2\pmod\mathbb Z\), since \(\delta\) is even, so (4) is the integral part of the type-zero twisted extension. The remaining twisted summands have half-integral weights. Positivity follows from the nonnegative Ising highest weights and the fact that \(\delta+C\) does not contain zero, exactly as in the audited reduction proof.

Equation (2) gives \(u_i+u_1\in C\), so every \(u_i\) lies in \(C'\). Thus \(H\subset C'\), and \(W\) contains the subalgebra (3). The full-rank argument identifies this actual \(W\) as \(V_L\), for a positive-definite even unimodular lattice of rank \(r\).

## Identification of the reverse involution

The dual involution \(h\) of \(W=A\oplus B_0\) acts positively on \(A\) and negatively on \(B_0\). The code subalgebra of \(W\) is

\[
V_{C'}=V_C\oplus J_\delta.
\]

Every pair word \(u_i\) belongs to \(\delta+C\), not \(C\). Hence \(h\) negates each of the \(r\) weight-one generators in (3):

\[
h|_{\mathfrak h}=-1.
\tag{5}
\]

Use the lattice identification with \(\mathfrak h=L\otimes\mathbb C\). Equation (5) maps the simultaneous Heisenberg momentum space of \(\lambda\) to that of \(-\lambda\). It also preserves the subspace annihilated by every positive Heisenberg mode. In \(V_L\), the latter subspace at momentum \(\lambda\) is the one-dimensional line \(\mathbb C e^\lambda\). Consequently

\[
h(e^\lambda)=c_\lambda e^{-\lambda},\qquad c_\lambda\ne0.
\]

This is precisely a lift of \(-1\) in the definition in Dong–Griess–Höhn Appendix D. Their conjugacy theorem makes \(h\) conjugate to the standard lift \(\theta\).

The reversible actual-extension construction recovers the original \(V\) as the orbifold of \(W\) by \(h\). Its twisted module is \(V^-\oplus B_1\), with \(V^-\) integral and \(B_1\) half-integral, so it is the ordinary integral twisted-sector extension. Transporting this structure through the lattice isomorphism and the conjugacy \(h\sim\theta\) identifies the given \(V\) with \(\widetilde V_L\). Uniqueness for the fixed simple-current extension modules, rather than equality of their characters, is used here. This completes the recognition proof at every \(r=8k\).

## A checkable pair criterion

The code condition can be tested without first guessing \(E\). For a triply even \(D\) of length \(2r\), the following are equivalent up to coordinate permutation:

* \(D\) embeds into some extended doubling.
* Its coordinates can be partitioned into pairs so that every codeword has the same parity in every pair.
* For a generator matrix of \(D\), its columns can be partitioned into pairs having one common vector sum \(w\).

The forward implications follow from the definition. For the converse, if every pair parity is zero, write \(D=d(E)\); triply evenness implies that \(E\) is doubly even. Otherwise the zero-pair-parity kernel is \(d(E)\), and choose a word \(\alpha\) outside it. Swap the two coordinates independently in each pair so that \(\alpha\) becomes \((10)^r\). These swaps fix \(d(E)\) pointwise. Hence the whole code becomes \(d(E)+\langle(10)^r\rangle\), an extended doubling itself. The zero-pair-parity case is contained in such a doubling.

For a proposed nonzero \(w\), the column criterion is equivalent to equality of the multiplicities of \(v\) and \(v+w\) for every column vector \(v\). For \(w=0\), every column multiplicity must be even. This provides a finite test on an actual frame. It supplies no claim that an arbitrary code or arbitrary frame has the required pairing.

## Limit of changing the frame

A universal change-of-frame argument into this family is false already at central charge 24. The primary [Lam–Shimakura classification, arXiv:1209.4677, Theorem 1.1](https://arxiv.org/abs/1209.4677), gives 56 isomorphism classes of holomorphic framed VOAs. Its Proposition 1.4 counts exactly 39 isomorphism classes admitting a frame whose support code is contained in an extended doubling; the preceding text identifies these with the lattice and inversion-orbifold cases. Therefore the remaining 17 classes cannot acquire such a frame by changing the frame of the same VOA.

This does not obstruct a larger family criterion, a frame change improving the independent arithmetic bounds, or a sequence of genuine orbifolds. It does show that recognition by one extended doubling cannot cover every framed VOA, even though it applies at arbitrary central charge. The general framed 2-primary question remains open after this recognition theorem.

## Independent review

The `framed_chain_review` agent independently inspected the primary inputs and approved the reconstruction on 2026-09-29. It checked the actual extensions at every \(c=8k\), the full-rank toral subalgebra, preservation of the chosen Cartan in Dong–Mason's lattice construction, the precise inversion-lift condition, recovery of the original VOA, the arithmetic consequence, the pair-column criterion, and the 56-versus-39 obstruction to a universal frame change. It found no substantive gap.

The original La11 article remains unread; the result here is an independently reviewed reconstruction, not an assertion that its exact printed proof has been inspected.
