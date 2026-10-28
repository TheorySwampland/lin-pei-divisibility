# Supersymmetric index and the critical coefficient

Research date: 2026-10-28. The entry was read in full. The supplied VOA–net theorem at commit 1581d4c is used only for unitary VOAs and is not re-audited. The universal Lin–Pei statement remains unresolved.

There is an explicit supersymmetric Fredholm complex whose index is exactly \(D=\dim V_n\). Its index contains no factor \(1/12\). A separate spectral argument rules out the simplest universal repair by permutation fermionization: for a seed of central charge \(24n\), \(n\ge2\), every nontrivial permutation-twisted sector starts strictly above the supercurrent weight \(3/2\). These are author derivations, not independently reviewed results.

## An actual Fredholm carrier

Let \(\mathcal H=\widehat{\bigoplus}_{m\ge0}V_m\) be the vacuum Hilbert space of a unitary target, with self-adjoint conformal Hamiltonian \(L_0\). Let \(P_n\) be its spectral projection onto \(V_n\). The construction below only needs a graded Hilbert space with finite energy multiplicities and \(\operatorname{Tr}(e^{-sL_0})<\infty\) for \(s>0\). Thus it can also be formed after choosing an orthogonal Hilbert completion of a nonunitary VOA; that choice supplies no local unitary field theory.

Define

\[
\mathcal E^+=\mathcal H,\qquad
\mathcal E^-=(1-P_n)\mathcal H,\qquad
A=(L_0-n):\operatorname{Dom}(L_0)\subset\mathcal E^+
\longrightarrow\mathcal E^-.
\tag{1}
\]

The range lies in \(\mathcal E^-\) because the critical grade is annihilated. Moreover,

\[
\ker A=V_n,\qquad
\ker A^*=0,\qquad
\operatorname{ran}A=\mathcal E^-.
\tag{2}
\]

For surjectivity, the inverse on a grade \(m\ne n\) is multiplication by \((m-n)^{-1}\). Since \(m,n\) are integers, this inverse is bounded into the graph domain: \(m^2/(m-n)^2\) is bounded on \(m\ge0,m\ne n\). The operator \(A\) is closed, densely defined, and Fredholm. Its bounded transform

\[
F=A(1+A^*A)^{-1/2}:\mathcal E^+\longrightarrow\mathcal E^-
\tag{3}
\]

has the same kernel and cokernel.

Now put

\[
Q=
\begin{pmatrix}
0&A^*\\
A&0
\end{pmatrix}
\quad\text{on }\mathcal E^+\oplus\mathcal E^-.
\tag{4}
\]

This is an odd self-adjoint supercharge, and \(Q^2\) is \((L_0-n)^2\) on each present grade. Every grade \(m\ne n\) occurs once with each parity; grade \(n\) occurs only with even parity. Therefore

\[
\boxed{
\operatorname{ind}A
=\operatorname{Str}(e^{-tQ^2})
=D
\qquad(t>0).
}
\tag{5}
\]

The heat operator is trace class. For fixed \(t>0\), there is a constant \(C_t\) such that \(e^{-t(m-n)^2}\le C_t e^{-m}\) for all \(m\ge0\), and the original conformal heat trace is finite. All cancellations in (5) are therefore legitimate trace-class cancellations, not a regularization of divergent terms.

The rotation action commutes with \(Q\). For real \(\theta\), the equivariant version is

\[
\operatorname{Str}\!\left(
e^{i\theta(L_0-n)}e^{-tQ^2}\right)=D.
\tag{6}
\]

This carrier retains the critical coefficient exactly. Its definition does not involve the OPE, holomorphicity, or an integral VOA order. That generality is also its limit: index integrality in (5) says only that \(D\) is an integer.

## The local supersymmetry boundary

The operator (4) is a supersymmetric quantum-mechanical construction, not a new superconformal VOA or a graded-local conformal net. It changes the odd Hilbert space by deleting a finite energy grade, and its squared Hamiltonian is \((L_0-n)^2\), rather than \(L_0-n\).

The alternative equation

\[
Q_{\mathrm{R}}^2=L_0-\frac c{24}=L_0-n
\tag{7}
\]

cannot hold for a self-adjoint supercharge on the full original vacuum Hilbert space when \(n>0\): the right side has eigenvalue \(-n\) on the vacuum. Equation (7) belongs to a suitable Ramond representation of an already superconformal theory, not to the bosonic vacuum representation. Restricting the Hilbert space to energy at least \(n\) avoids this sign contradiction but removes a nonzero part of the vacuum representation. Such a spectral tail is not a vacuum sector or a submodule of the simple VOA.

The established same-chiral tensor-product obstruction is recorded separately in the old [net bridge](../../lin-pei-divisibility-2/work/net-bridge.md#supersymmetry-boundary): adding free fermions with the original tensor conformal vector does not automatically create a supercurrent involving the whole seed conformal vector. The argument here uses a different issue, namely the precise index domain and Hamiltonian.

## Right supersymmetry and ordinary real index

The bosonic left-moving theory may be regarded as a \((0,1)\) theory with a trivial right-moving sector and right supercharge zero. Its gravitational degree in the Lin–Pei convention is

\[
\nu=2(c_R-c_L)=-48n\equiv0\pmod8,
\tag{8}
\]

as in [Lin–Pei, arXiv:2112.10724v2, §2.1](https://arxiv.org/html/2112.10724v2#S2.SS1). The right supercharge sees no right excited state to cancel. The left graded index remains \(Z_V(q)\), and its critical coefficient remains \(D\).

At this degree, the ordinary real index has no additional numerical image restriction:

\[
KO_{-48n}(\mathrm{pt})\cong\mathbb Z,\qquad
KO_{-48n}(\mathrm{pt})\longrightarrow KU_{-48n}(\mathrm{pt})
\text{ has image }\mathbb Z.
\tag{9}
\]

The real Clifford-index normalization is the one in [Atiyah–Bott–Shapiro, *Clifford modules*, §§5 and 11](https://www.math.ens.psl.eu/~benoist/refs/ABS.pdf). In degrees \(r\equiv4\pmod8\), complexification has image \(2\mathbb Z\), while in degrees \(r\equiv0\pmod8\) it has image \(\mathbb Z\). This is the familiar quaternionic doubling of the complex index in degree four; it does not occur in (9).

**Proposition.** A decoupled right-moving supersymmetric auxiliary cannot produce Lin–Pei divisibility from the ordinary \(KO\)-index image alone.

**Proof.** Suppose the auxiliary has index class \(x\in KO_r(\mathrm{pt})\). At the critical left grade, the tensor product has index \(D x\). This belongs to \(KO_r(\mathrm{pt})\) for every integer \(D\). If its complex numerical index is nonzero, write the auxiliary complex index as \(I\). In degrees zero modulo eight, the image condition is unrestricted integrality. In degrees four modulo eight, \(I\) is already even, so the condition \(2\mid DI\) holds for every \(D\). In the remaining degrees there is no nonzero free complex numerical index. Thus no restriction on \(D\) follows from this image condition. ∎

The statement concerns ordinary real index and a decoupled tensor product. It does not exclude additional modular, equivariant, or interacting information in a two-dimensional theory. In particular, the refined TMF obstruction is additional to (9), rather than a consequence of right supersymmetry alone.

## A universal gap for permutation fermionization

Let \(W=V^{\otimes N}\) with its standard conformal vector, and let \(g\in S_N\) have nontrivial cycle lengths \(\ell_1,\ldots,\ell_s\). Because the seed is holomorphic, the permutation-twisted module is built from the vacuum seed module on each cycle. The [Barron–Dong–Mason construction, arXiv:math/9803118v2, §§3 and 6](https://arxiv.org/pdf/math/9803118v2), gives

\[
L_0^{(\ell)}
=\frac1\ell L_0+\frac{c}{24}\left(\ell-\frac1\ell\right).
\tag{10}
\]

Consequently the lowest conformal weight of the \(g\)-twisted sector is

\[
\rho_g=n\sum_{i=1}^s\left(\ell_i-\frac1{\ell_i}\right).
\tag{11}
\]

Every nontrivial cycle has \(\ell_i\ge2\), and the function \(\ell-\ell^{-1}\) is increasing for positive \(\ell\). Hence

\[
\boxed{\rho_g\ge\frac{3n}{2}\qquad(g\ne1).}
\tag{12}
\]

**Proposition.** Suppose \(n\ge2\). Let \(\mathcal S\) be any conformal vertex superalgebra extension of a permutation fixed-point algebra \(W^G\), with the same conformal vector, whose underlying \(W^G\)-module is assembled from submodules of the untwisted and permutation-twisted sectors of \(W\). Then \(\mathcal S_{3/2}=0\), so \(\mathcal S\) has no \(N=1\) supercurrent.

**Proof.** The untwisted sector \(W\) has integral conformal weights and contributes no weight \(3/2\). Every nontrivial twisted sector has lowest weight at least \(3n/2\ge3\), by (12), and restriction to a submodule cannot lower its spectrum. Thus no summand can contribute a state of weight \(3/2\). An \(N=1\) supercurrent is necessarily such a state. ∎

This spectral argument does not assume positivity of the VOA form, integral orders, or a theorem on regularity of every finite-group fixed point. The sector decomposition of the proposed extension is an explicit hypothesis. It covers the usual permutation-sector fermionization mechanism whenever that extension is constructed. It does not cover a change of conformal vector, additional non-permutation sectors, or a separate auxiliary theory.

For \(n=1\), equality in (12) is possible only for a single transposition and otherwise fixed tensor factors. The weight argument then leaves a candidate twisted ground state; it does not prove the supercurrent OPE or the existence of supersymmetry. No low-central-charge family verification is pursued here.

## The remaining equivariant index input

Taking \(n\) copies of the Fredholm complex (1)–(4) produces index \(nD\). A concrete sufficient refinement would be an action of \(C_{12}\) commuting with its supercharge whose equivariant index character vanishes on every nonidentity element. Such a virtual character is an integer multiple of the regular character, and its trivial-isotypic index would be

\[
\frac{nD}{12}\in\mathbb Z.
\tag{13}
\]

The existing circle rotations do not provide this action. On the critical kernel \(V_n\), every rotation acts by a scalar. If an auxiliary multiplicity space \(M\) supplies all remaining group action, then the kernel character is \(D\) times a one-dimensional character times \(\chi_M\). For \(D>0\), vanishing on all nonidentity elements forces \(M\) itself to have regular character up to a one-dimensional twist, so \(12\mid\dim M\). With \(\dim M=n\), this gives only the already tautological range \(12\mid n\).

Thus the ordinary Fredholm carrier and right supersymmetry are available, but the divisor requires new symmetry or sewing data acting on the actual critical states. Pure permutation fermionization cannot universally supply a local \(N=1\) field at \(n\ge2\). No construction yielding the missing equivariant index (13), or an integer index equal to the selected cubic contraction, is proved here.
