# Self-dual module interpolation

Research date: 2026-10-22. Status: a uniform quadratic ramified extension produces a canonical self-dual module lattice between the coordinate hull and its contragredient dual. The construction is stable under every actual state mode and the supplied coordinate distributions. It does not establish closure under products of two interpolated states. That remaining condition is measured by an explicit family of finite linking forms.

The [entry](../ENTRY.md) was reread in full. The specified strongly rational holomorphic complex VOA class remains unchanged; no unitarity is assumed. The coordinate hull from [the preceding unit](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md) and the actual OPE state from [the critical transition construction](critical-transition-state.md) are accepted inputs, not re-audited here.

## The lattice pair

Let \(R\) be a characteristic-zero DVR with uniformizer \(\pi\), fraction field \(F\), and residue characteristic two or three. Let \(M\) be a supplied coordinate hull of the target VOA. Its grades \(M_h\) are finite free, \(M_0=R\mathbf1\), and its normalized invariant symmetric form \(B\) is integral and generically nondegenerate. Write

\[
M_h^\#=\{x\in M_h\otimes_R F:B(x,M_h)\subseteq R\}.
\tag{1}
\]

The graded dual lattice \(M^\#=\bigoplus_h M_h^\#\) is an \(M\)-module. Indeed, for a homogeneous state \(a\in M_r\), invariance gives the integral adjoint formula

\[
(a_m)^\dagger
=(-1)^r\sum_{k\geq0}
\left(\frac{L_1^k a}{k!}\right)_{2r-m-k-2}.
\tag{2}
\]

The sum is finite, and every state on the right belongs to \(M\). If \(x\in M^\#\), then pairing \(a_mx\) with a vector of \(M\) is therefore integral. The supplied coordinate distributions preserve \(M^\#\) as well: their adjoints are again supplied coordinate distributions and preserve \(M\). This uses the adjoint coordinate action of the accepted hull, not perfectness of its pairing.

Make the single extension

\[
S=R[t]/(t^2-\pi),\qquad F'=\operatorname{Frac}(S).
\tag{3}
\]

The Eisenstein polynomial makes \(S\) a DVR with uniformizer \(t\), residue field equal to that of \(R\), and ramification index two. Put

\[
M'=M\otimes_R S,\qquad
\mathcal N=(M')^\#=M^\#\otimes_R S.
\tag{4}
\]

The dual base-change equality follows grade by grade from finite freeness and the Gram matrix. In particular, \(M'\subseteq\mathcal N\), and both are preserved by every \(M'\)-mode and every supplied coordinate distribution. The extension in (3) is the same in every conformal grade, regardless of the growth of the discriminant exponents.

## Canonical midpoint

Define the graded lattice

\[
\boxed{\quad
L_h=\sum_{j\geq0}
t^{-j}\bigl(M'_h\cap t^{2j}\mathcal N_h\bigr),
\qquad L=\bigoplus_{h\geq0}L_h.
\quad}
\tag{5}
\]

**Theorem.** The lattice (5) satisfies

\[
\boxed{M'\subseteq L=L^\#\subseteq\mathcal N.}
\tag{6}
\]

Every \(L_h\) is finite free of the original rank, \(L_0=S\mathbf1\), and \(L\) is an \(M'\)-module stable under all the supplied coordinate distributions. Its invariant pairing is perfect in every grade. The construction is independent of bases and is functorial for linear maps preserving both members of the lattice pair \((M',\mathcal N)\).

**Proof.** Fix a grade. If the original Gram matrix over \(R\) has Smith exponents \(a_1,\ldots,a_d\), then its exponents over \(S\) are \(2a_1,\ldots,2a_d\). A basis of \(\mathcal N_h\) can be chosen in which

\[
\mathcal N_h=\bigoplus_i S e_i,
\qquad
M'_h=\bigoplus_i t^{2a_i}S e_i.
\tag{7}
\]

This is a Smith description of the lattice inclusion, not a diagonalization of the symmetric form by congruence. It is valid in residue characteristic two, including for dyadic blocks that cannot be diagonalized in that stronger sense.

The exponent of the \(i\)-th component in the \(j\)-th summand of (5) is

\[
\max(2a_i,2j)-j=\max(2a_i-j,j).
\]

Its minimum for integral \(j\geq0\) is \(a_i\). Therefore

\[
L_h=\bigoplus_i t^{a_i}S e_i,
\qquad
\operatorname{length}_S(L_h/M'_h)=\sum_i a_i
=\frac12\operatorname{length}_S(\mathcal N_h/M'_h).
\tag{8}
\]

Only finitely many summands in (5) are needed in this grade. There is no claim that their required number is bounded independently of the grade.

To prove integrality of the pairing without a choice of basis, take

\[
x\in M'_h\cap t^{2i}\mathcal N_h,
\qquad y\in M'_h\cap t^{2j}\mathcal N_h.
\]

The two inclusions give

\[
B(x,y)\in t^{2i}S\cap t^{2j}S
=t^{\max(2i,2j)}S.
\]

It follows that

\[
B(t^{-i}x,t^{-j}y)\in t^{|i-j|}S\subseteq S.
\tag{9}
\]

Thus \(L_h\subseteq L_h^\#\). The original discriminant length is \(2\sum_i a_i\), while passage from \(M'_h\) to \(L_h\) subtracts twice its index length \(\sum_i a_i\) from the valuation of the Gram determinant. The Gram determinant on \(L_h\) is consequently a unit. Hence \(L_h=L_h^\#\).

Let \(f\) be an \(F'\)-linear map between two graded ambient spaces such that

\[
f(M'_h)\subseteq M'_k,
\qquad f(\mathcal N_h)\subseteq\mathcal N_k.
\]

Then

\[
f\bigl(t^{-j}(M'_h\cap t^{2j}\mathcal N_h)\bigr)
\subseteq t^{-j}(M'_k\cap t^{2j}\mathcal N_k).
\tag{10}
\]

Every actual \(M'\)-mode and every homogeneous coordinate distribution has these properties, so it preserves \(L\) in its corresponding degree. Linear combinations handle distributions with several homogeneous components. All module identities are inherited from the generic VOA. The grade-zero assertion follows from the normalized vacuum pairing, which has Smith exponent zero. This proves the theorem. \(\square\)

Formula (5) uses only lattice sums, intersections, and powers of the maximal ideal of \(S\); replacing \(t\) by another uniformizer does not change it. The construction is canonical after the extension (3) has been chosen. No canonical choice of quadratic extension for all DVRs at once is asserted.

## Integral intertwiner and closure defect

The theorem concerns an \(M'\)-module, not a new vertex algebra. Two useful integral product statements nevertheless follow from actual VOA identities:

\[
\boxed{
Y(M',z)L\subseteq L((z)),\qquad
Y(L,z)M'\subseteq L((z)),\qquad
Y(L,z)L\subseteq\mathcal N((z)).
}
\tag{11}
\]

Here the Laurent series are interpreted vector by vector, with the usual lower truncation.

The first inclusion is the module theorem. For the second, skew symmetry gives

\[
Y(u,z)a=e^{zT}Y(a,-z)u
\qquad(u\in L,\ a\in M').
\tag{12}
\]

The divided translations preserve \(L\), so coefficient extraction in (12) is integral. For the third, take homogeneous \(u,v\in L\) and test \(u_mv\) against any \(a\in M'\) in the matching grade. Invariance expresses this pairing through the adjoint formula (2), now applied to \(u\). Its divided positive descendants lie in \(L\), and their modes applied to \(a\) lie in \(L\) by (12). The pairing with \(v\) is integral because \(L=L^\#\). Thus \(u_mv\in\mathcal N\), proving (11).

In particular, the generic state-field map restricts to an integral intertwining operator of type

\[
\boxed{\displaystyle
\mathcal Y:\binom{\mathcal N}{L\quad L}.
}
\tag{13}
\]

This means its coefficients lie in \(\mathcal N\) and it satisfies the \(M'\)-module Jacobi and translation identities by restriction. It does not require a constructed integral fusion category. Its output is the contragredient module \(\mathcal N\); no descent of (13) to output \(M'\) or \(L\) has been proved.

There is an exact finite obstruction to closure. Put

\[
D_h^-=L_h/M'_h,
\qquad D_h^+=\mathcal N_h/L_h.
\tag{14}
\]

For integers \(a,b\geq0\) and a mode index \(m\), set \(k=a+b-m-1\). When \(k\geq0\), (11) defines an \(S\)-bilinear map

\[
\boxed{\quad
c_{a,b,m}:D_a^-\otimes_S D_b^-
\longrightarrow D_k^+,
\qquad \bar u\otimes\bar v\longmapsto u_mv+L_k.
\quad}
\tag{15}
\]

For negative output grade the map is zero. The map is independent of lifts: changing the first input by a vector of \(M'\) gives a product in \(L\) by the module action, while changing the second does so by skew symmetry.

There is a perfect linking pairing

\[
\boxed{\quad
D_h^+\times D_h^-\longrightarrow F'/S,
\qquad(\bar x,\bar y)\longmapsto B(x,y)\pmod S.
\quad}
\tag{16}
\]

It is well-defined because \(B(L_h,L_h)\subseteq S\) and \(B(\mathcal N_h,M'_h)\subseteq S\). Its left annihilator is \(L_h^\#=L_h\), and its right annihilator is \(\mathcal N_h^\#=M'_h\). Equivalently, Smith coordinates give dual finite torsion modules of the same length; thus (16) identifies either module with the \(F'/S\)-valued dual of the other.

Combining (15) and (16), the closure obstruction is the trilinear form

\[
\beta_{a,b,m}:D_a^-\otimes_S D_b^-\otimes_S D_k^-
\longrightarrow F'/S,
\qquad
\beta_{a,b,m}(\bar u,\bar v,\bar w)
=B(u_mv,w)\pmod S.
\tag{17}
\]

Perfectness of (16) gives the exact criterion

\[
\boxed{
L\text{ is a vertex subalgebra of }V_{F'}
\quad\Longleftrightarrow\quad
c_{a,b,m}=0\text{ for all }a,b,m
\quad\Longleftrightarrow\quad
\beta_{a,b,m}=0\text{ for all }a,b,m.
}
\tag{18}
\]

Indeed, vanishing is precisely closure under every state mode. The vacuum, original conformal vector, grading, and divided translation action are already present, so the remaining vertex algebra identities would then be inherited from the generic fiber. No vanishing in (18) follows from the interpolation theorem. In particular, the integral bilinear estimate (9) is not a trilinear estimate for (17).

## Coevaluation and the actual state order

The perfect grade pairing supplies a canonical integral tensor

\[
\operatorname{coev}_{L,h}
=\sum_i\ell_i\otimes\ell^i\in L_h\otimes_S L_h,
\tag{19}
\]

where \(\ell_i\) and \(\ell^i\) are dual bases. These tensors yield a coefficientwise integral formal propagator

\[
\Gamma_L(q)=\sum_{h\geq0}q^h\operatorname{coev}_{L,h}.
\tag{20}
\]

This is a statement about the completed product of the finite grade tensor modules; it is not a theorem of geometric sewing or fusion descent.

After passage to \(F'\), (19) is the same basis-independent tensor as the coevaluation formed using a basis of \(M'_h\) and its dual in \(\mathcal N_h\). The midpoint changes its integral interpretation, not the generic tensor or its trace.

For example, apply the actual critical-state formula to the tensor in grade \(N\):

\[
\widetilde c_N
=\sum_i S_N(\ell_i,\ell^i),
\qquad
S_N(u,v)=\operatorname{Res}_z
\frac{(1+z)^{2N}}{z^{2N+1}}
Y(u,z)(-1)^N e^{L_1}v.
\tag{21}
\]

Equation (11) proves \(\widetilde c_N\in\mathcal N\), with a finite sum of homogeneous components. Its generic zero mode is the raw critical projector from [the transition-state theorem](critical-transition-state.md#coevaluation-and-discriminant-bound). By basis independence, it is exactly the same generic state as the earlier \(c_N\). The class \(\widetilde c_N+L\in\mathcal N/L\) is a sum of the closure defects (15). Nothing above makes this class zero, makes the state belong to \(M'\), or produces a different \(M'\)-state with the same critical action.

Even a proof that \(\widetilde c_N\in L\) would not by itself place it in the actual state order defined from \(M'\). Membership of this particular state in \(M'\) is sufficient for that purpose, but is stronger than existence of another integral state with the same action on the finitely many relevant grades.

Finally, the \(M'\)-submodule of \(L\) generated by its vacuum is exactly \(M'\): mode closure gives one inclusion, and \(a_{-1}\mathbf1=a\) for every \(a\in M'\) gives the other. Thus \(L\) is not the integral vacuum object unless \(L=M'\). Its self-contragredience as an \(M'\)-module does not identify it with the unit of an integral fusion theory.

The positive result repairs the absence of a perfect module pairing after one uniform extension. The remaining actual-field problem is the descent of the intertwiner (13), or the vanishing and subsequent descent of the specific classes (15)–(21). The ordinary critical trace remains \(d_N\), and multiplication by energy gives \(Nd_N\); no division by twelve is supplied by the midpoint construction.
