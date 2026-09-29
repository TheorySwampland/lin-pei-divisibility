# A single spin vector cannot change the frame

The full entry, fixed problem, [frame-rigidity note](frame-rigidity.md), and Markdown skill were read on 2026-09-29. This note concerns actual Ising vectors outside the code VOA. It proves an obstruction over the complex numbers, without imposing a real form or choosing a positive normalization.

## Result

Let \(V\) be a holomorphic framed VOA with frame \(e_1,\ldots,e_N\), structure codes \((C,D)\), and no weight-eight word in \(D\). Suppose \(x\ne0\) is a tensor-highest-weight vector of total weight two in a nonzero support sector. Then no vector

\[
f=\sum_{i=1}^N a_i e_i+b x,\qquad a_i,b\in\mathbb C,\quad b\ne0,
\tag{1}
\]

is an Ising vector.

In particular, a multiplicity-one sector on 16 spin coordinates, including the indecomposable \(d_{16}^+\) restriction, does not produce a new Ising vector by adjoining one of its weight-two highest vectors to the linear span of the old frame. The multiplicity-one hypothesis is unnecessary for the obstruction.

The statement is nonvacuous in a named actual VOA. A primary construction gives Moonshine a frame with \(D=d(G_{24})+\langle(10)^{24}\rangle\). Every doubled Golay octad has the \(d_{16}^+\) restriction, multiplicity one, and exactly 32 weight-two highest lines with distinct outside labels. Each individual highest vector is excluded from (1).

This does not exclude an Ising vector with several highest-weight components, additional non-frame components in \((V_C)_2\), or descendants of a weight-one spin vector. It does not prove global minimality of the Golay frame or settle framed parity.

## Primary input

* [Lam–Yamauchi, arXiv:math/0605176v3, Section 3.1](https://arxiv.org/abs/math/0605176v3) gives the decomposition of an ambient VOA into the three irreducible Ising modules. Thus the operator associated to an actual Ising vector has spectrum in \(\{0,1/2,1/16\}+\mathbb Z_{\ge0}\). The same paper's framed structure theorem supplies the \(D\)-grading and the actual code-module decomposition used below.
* [Lam–Shimakura, *Frame Stabilizers for Framed Vertex Operator Algebras Associated to Lattices Having 4-Frames*, Proposition 4.9 and Section 6.2](https://www.ncts.ncku.edu.tw/math/files/paper/2009-01-05.pdf), DOI 10.1093/imrn/rnp091, constructs Moonshine frames from extremal Type II \(\mathbb Z_4\)-codes reducing to the binary Golay code. Its displayed structure codes are exactly the pair used below, up to swapping coordinates within every pair.

The local product obstruction and the count of 32 are derived here. They are not quoted classification results.

## Necessary equation

Normalize the invariant bilinear form by \((\mathbf1,\mathbf1)=1\), and write

\[
e_{i(1)}x=h_i x,\qquad h_i\in\{0,1/2,1/16\},\qquad
\sum_i h_i=2,\qquad \kappa=(x,x),\qquad t=\kappa b^2.
\]

Being tensor-highest implies \(e_{i(m)}x=0\) for \(m\ge2\). Skew symmetry consequently gives \(x_{(1)}e_i=h_i x\), even if \(V_1\ne0\). Also

\[
(e_i,e_j)=\frac{\delta_{ij}}4,\qquad (x,e_i)=0.
\]

The support of \(x\) is nonzero, so \(x_{(1)}x\in V^0=V_C\). Invariance gives the projection of this product onto the old frame span:

\[
\operatorname{proj}_{\langle e_i\rangle}(x_{(1)}x)
=4\kappa\sum_i h_i e_i.
\tag{2}
\]

Other code-sector components may be present in \(x_{(1)}x\); no assertion that they vanish is needed. If (1) were Ising, frame projection and nonzero-sector projection of \(f_{(1)}f=2f\) would give

\[
a_i^2+2t h_i=a_i,
\qquad
\sum_i a_i h_i=1.
\tag{3}
\]

The vector \(f\) is quasi-primary for the original conformal vector. Its Ising central charge gives \((f,f)=1/4\), so \(\sum_i a_i^2+4t=1\). Summing the first equation in (3), using \(\sum_i h_i=2\), therefore gives

\[
\boxed{\sum_i a_i=1.}
\tag{4}
\]

These equations remain valid when \(\kappa=0\). No rescaling of \(x\) to positive or unit norm was made.

Write \(r\) for the number of spin labels and \(p\) for the number of half labels. Triply evenness and the absence of octads, together with \(r/16+p/2=2\), leave precisely

\[
(r,p)=(16,2),\ (24,1),\ (32,0).
\tag{5}
\]

On a vacuum coordinate, (3) says \(a_i\in\{0,1\}\). Let \(k\ge0\) count the coordinates where it is one.

## Support of weight 16

Let \(S_\sigma,S_\psi\) be the sums of the spin and half-coordinate coefficients. Equations (3)–(4) give

\[
S_\psi=\frac{15+k}{7},\qquad
S_\sigma=-\frac{8(1+k)}7.
\]

Choose square roots \(R^2=1-t/2\) and \(S^2=1-4t\). Each spin coefficient is \((1\pm R)/2\), and each half coefficient is \((1\pm S)/2\). Consequently, for integers \(-8\le j\le8\) and \(\ell\in\{-1,0,1\}\),

\[
jR=-\frac{8(8+k)}7,\qquad
\ell S=\frac{8+k}7.
\]

Both \(j\) and \(\ell\) are nonzero. Since \(S^2=8R^2-7\), eliminating the square roots yields

\[
(8+k)^2(512-j^2)=343j^2.
\tag{6}
\]

But \(j^2\le64\) makes the right-hand ratio \(343j^2/(512-j^2)\le49\), whereas \((8+k)^2\ge64\). This is impossible over \(\mathbb C\) as well as over \(\mathbb R\).

## Support of weight 24

The unique half-coordinate coefficient and the spin sum are

\[
a_\psi=\frac{15+k}7,\qquad
S_\sigma=-\frac{8(1+k)}7,
\qquad
t=-\frac{(15+k)(8+k)}{49}.
\]

Writing \(S_\sigma=12+jR\), where \(-12\le j\le12\) and \(R^2=1-t/2\), gives

\[
(128-j^2)(k^2+23k)=218j^2-16928.
\tag{7}
\]

For \(|j|\le8\) the right side is negative and the left side nonnegative; \(|j|=12\) reverses these signs. The three remaining cases give:

| \(\lvert j\rvert\) | Required \(k^2+23k\) | Nonnegative integral \(k\) |
| --- | --- | --- |
| 9 | \(730/47\) | None |
| 10 | 174 | 6 |
| 11 | 1350 | 27 |

When \(k=6\), the spin coefficients consist of 22 copies of \(-1/2\) and two copies of \(3/2\). When \(k=27\), they consist of 23 copies of \(-3/2\) and one copy of \(5/2\).

In either case choose two spin coordinates with the same negative coefficient \(a\). Their difference satisfies

\[
f_{(1)}(e_i-e_j)=2a(e_i-e_j).
\tag{8}
\]

The \(x\)-terms cancel because their old Ising weights agree. Equation (8) would give an eigenvalue \(-1\) or \(-3\) for the conformal operator of an actual Ising subVOA. This contradicts the nonnegative spectra of its three irreducible modules. This last step uses the actual simple Ising VOA, rather than just the quadratic equation for a central-charge-\(1/2\) idempotent. Global unitarity is unnecessary.

## Support of weight 32

Equation (3) gives \(S_\sigma=16\), while (4) gives \(S_\sigma+k=1\). The resulting \(k=-15\) is impossible. This completes the proof of the result.

## Actual Moonshine sector

Let \(G=G_{24}\), and use paired coordinates. The Moonshine frame from the primary construction has

\[
D=d(G)+\langle(10)^{24}\rangle,
\qquad
C=D^\perp
=\{(x,x+z):x\in\operatorname{Even}_{24},\ z\in G\},
\tag{9}
\]

where \((x,x+z)\) denotes interleaved pairs. This is the code pair studied in [frame-rigidity.md](frame-rigidity.md): \(D\) has minimum weight 16, and for every Golay octad \(O\), \(I=d(O)\) has \(D|_I=d_{16}^+\) and exact Ising multiplicity one.

Put \(R=\operatorname{proj}_{O^c}G\), a code of length 16. The Golay code shortened to \(O\) consists of \(0,O\); hence \(\dim R=11\). Orthogonality to \(O\) shows \(R\) is even. It has no word of weight two: a lift to \(G\) would have weight eight and meet \(O\) in six places, so adding \(O\) would produce a forbidden Golay word of weight four.

The dual of \(R\) has dimension five and contains the all-one word. Choose a parity-check matrix whose first row is all ones. The absence of weight-two words in \(R\) says its 16 columns are distinct. They are therefore precisely \((1,v)\), for \(v\in\mathbb F_2^4\). Each nonzero even syndrome \((0,w)\) is realized by exactly eight unordered pairs of columns. Thus every nonzero even coset of \(R\) has exactly eight words of weight two.

The outside projection of the actual code is

\[
E=\operatorname{proj}_{I^c}C
=\{(x,x+z):x\in\mathbb F_2^{16},\ z\in R\}.
\tag{10}
\]

The parity condition on \(x\in\mathbb F_2^{24}\) can always be adjusted inside \(O\), which justifies the unrestricted outside \(x\) in (10). The outside Ising labels in \(V^I\) form one coset \(\gamma+E\). Integrality makes it even; Moonshine's \(V_1=0\) excludes the zero coset, since an all-vacuum outside label would give a weight-one constituent.

Under pair parity, this is therefore a nonzero even coset of \(R\). Each of its eight weight-two words gives four outside Ising words of weight two, by choosing which coordinate is occupied in each of the two nonzero pairs. No weight-two word supported in one pair occurs, because its pair parity would be zero. It follows that

\[
\boxed{\dim(V^I)_2=8\cdot4=32.}
\tag{11}
\]

The space is a direct sum of 32 one-dimensional simultaneous tensor-highest-weight spaces, all with profile \(\sigma^{16}\psi^2\). Arbitrary sums across different outside labels need not have a single joint weight profile. There are no descendants from weight one. Equation (11) concerns the actual Moonshine VOA and does not replace it by a formal code character.

## Scope of the obstruction

The theorem blocks the most direct attempt to normalize one external spin primary into a new Ising vector. It identifies why the presence of a multiplicity-one highest line is insufficient. A successful external frame move must use more structure: several highest components, code-sector weight-two vectors outside the old frame span, or applicable weight-one descendants. Computing the full products among those additional components remains necessary; the module labels alone do not provide them.

The named Moonshine example does not show that all frame changes are obstructed. It shows that the individual actual vectors in (11), despite their multiplicity-one local restriction, cannot implement (1).

## Independent review

The `framed_chain_review` agent independently approved the product equations and all three cases on 2026-09-29. It specifically checked skew symmetry when \(V_1\ne0\), the norm argument, possible isotropy of \(x\), and the use of the actual Ising module spectrum in the two remaining algebraic cases. It separately approved the primary-source identification of the actual Moonshine frame, the outside-coset argument, the count of 32 highest lines, and the exclusion of weight-one descendants.

The exact check [spin_vector_check.py](spin_vector_check.py), executed through uv, passed. It verifies the finite arithmetic alternatives and the 15 nonzero even punctured-Golay cosets, each containing eight pairs and hence 32 outside labels. The all-octad conclusion follows from the preceding uniform proof, rather than from extrapolating this one-octad check.
