# Genus-two Fourier nonintegrality at charge 72

Status: an actual strongly rational holomorphic VOA of central charge 72 has normalized genus-two Fourier coefficient \(27615/2\). Thus Fourier integrality fails already at the charge addressed by the weight-36 genus-three certificate. The VOA nevertheless has critical dimension divisible by 24. Independent source and whole-note review passed.

## Lattice seed

There is a positive-definite even unimodular lattice \(L\) of rank 32 whose root system is exactly \(A_2\). Indeed, [King, Theorem 3 and Table 1](https://arxiv.org/html/math/0012231#S3), gives
\[
m_{32}^{\mathrm{II}}(A_2)\,|W(A_2)|
=\frac{1327104974887}{2939328}>0.
\tag{1}
\]
The mass is the sum of \(1/|\operatorname{Aut}(L)|\) over precisely those lattices. Since \(|W(A_2)|=6\), the actual mass is \(1327104974887/17635968\). Positivity proves existence, without requiring an explicit Gram matrix.

Let \(\theta\) be the standard lift of lattice inversion to \(V_L\). It has order two. There is no fixed momentum space, and the [lattice twisted-weight formula, van Ekeren–Möller–Scheithauer, Theorem 7.6](https://arxiv.org/html/1507.08142#S7), gives
\[
\rho(V_L(\theta))=\frac{32}{16}=2.
\tag{2}
\]
Thus \(\theta\) has type zero, since \(2^2\rho=8\equiv0\pmod2\). The twisted module has positive weight; the nontrivial untwisted eigenspace also has positive weight because the vacuum is fixed. The [cyclic extension theorem, Theorem 5.16](https://arxiv.org/html/1507.08142#S5), supplies the actual strongly rational holomorphic VOA
\[
B=V_L^{\operatorname{orb}(\langle\theta\rangle)},
\qquad c(B)=32.
\tag{3}
\]

No twisted state has weight one. Inversion kills the fixed part of the full Heisenberg space, while its fixed algebra on \(A_{2,1}\) is the principal \(A_1\). This embedding has index four: the coroot of this \(A_1\), acting in the three-dimensional defining representation of \(A_2\), has eigenvalues \(2,0,-2\), hence squared norm eight under the normalized \(A_2\) form, compared with norm two for the normalized \(A_1\) form. Consequently
\[
B_1=A_{1,4},\qquad \dim B_1=3.
\tag{4}
\]
The same local fixed-algebra normalization appears in [Kawasetsu–Lam–Lin, Table 1(A)](https://arxiv.org/html/1611.07655#S3.SS3), with \(B_{1,2}=A_{1,4}\). Here the argument only uses that local embedding, independently of their charge-24 classification.

## Swap extension

Let \(s\) swap the factors of \(B\otimes B\). The [permutation-twisted formula, Barron–Dong–Mason, Theorem 3.9](https://arxiv.org/html/math/9803118#S3), gives
\[
\rho((B\otimes B)(s))
=\frac{c(B)}{24}\left(2-\frac12\right)=2.
\tag{5}
\]
Again the involution has type zero, its twisted module has positive weight, and nontrivial untwisted eigenspaces have positive weight. The same cyclic extension theorem gives
\[
Q=(B\otimes B)^{\operatorname{orb}(\langle s\rangle)},
\qquad c(Q)=64.
\tag{6}
\]
The twisted part contributes no weight-one states. The fixed weight-one algebra is the diagonal copy of \(B_1\), whose current form is doubled. Therefore
\[
Q_1=A_{1,8}.
\tag{7}
\]

Finally set
\[
V=Q\otimes V_{E_8}.
\tag{8}
\]
This is an actual strongly rational holomorphic VOA with
\[
c(V)=72,\qquad V_1=A_{1,8}\oplus E_{8,1},
\qquad N=\dim V_1=3+248=251.
\tag{9}
\]

## Fourier coefficient

Use the Heisenberg-normalized genus-two form \(F_V\) of the [universal current-mode calculation](genus-two-nonintegrality.md). That calculation proves
\[
a(F_V;T_{A_2})=C-6N+6c,
\qquad
C=\sum_i\frac{2h_i^\vee\dim\mathfrak g_i}{k_i},
\qquad
T_{A_2}=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
\tag{10}
\]
For (9), the two factors give
\[
C=\frac{2\cdot2\cdot3}{8}
+2\cdot30\cdot248
=\frac32+14880.
\]
Hence
\[
\boxed{
a(F_V;T_{A_2})
=\frac32+14880-6\cdot251+6\cdot72
=\frac{27615}{2}\notin\mathbb Z_{(2)}.
}
\tag{11}
\]
Any genus-three Siegel lift with Siegel boundary \(F_V\) has the same coefficient at \(T_{A_2}\oplus0\), so it also fails two-adic Fourier integrality. In particular, full Fourier integrality cannot be imposed universally even at charge 72 as an input to the [weight-36 genus-three arithmetic theorem](genus-three-weight36.md).

Up to integral equivalence, this index occurs among the 93 selected rows of the [saved certificate](genus_three_box_three_result.json), as \([0,1,1,0,0,-1]\) in its convention \([T_{11},T_{22},T_{33},2T_{12},2T_{13},2T_{23}]\). Thus even universal two-integrality of every selected coefficient is false. Arithmetic of the weighted sum itself remains a separate question.

This example satisfies Lin–Pei. Its level-one \(E_8\) factor invokes the established [affine-level criterion](voa-route.md), giving \(24\mid\dim V_3\), stronger than the required divisor four. Equation (11) refutes the proposed universal Fourier-integrality premise at this fixed charge; it does not refute the conditional Siegel arithmetic theorem or the original conjecture. Together with the [unbounded-denominator family](genus-two-nonintegrality.md), it distinguishes a failure at the first unresolved odd parameter from the separate failure of uniform denominator control across all charges.

## Review

The author and integrating reviewer independently checked King's exact positive mass, the two twisted ground weights and type-zero conditions, absence of twisted weight-one states, principal and diagonal affine levels, and the value in (11). The coefficient normalization is the independently audited universal current-mode formula in the linked note. A fresh reviewer and separate primary-source reviewers passed the complete construction and saved note. The author independently verified the selected certificate row directly from its JSON artifact.
