# Residual form and original trace obstruction

The exact form radical of \(B_M=\overline S/I_M\) is \(\operatorname{rad}(\overline S)/I_M\). Its perfect quotient is independent of \(M\), is simple as a vertex algebra, and is already a quotient of \(B_1\). Passing to it does not generally preserve the original trace.

There is a more faithful construction. The Gram filtration of the original integral seed has perfect graded layers, and every layer is an actual \(B_1\)-module. Their direct sum has the original graded dimensions and reproduces every original closed mode-word trace. It retains the modules lost by quotienting the full form radical. The original finite-block trace radical is controlled by the multiplicities of these modules in the actual matrix image, modulo the residue characteristic.

This tenth-batch author derivation uses the accepted [restricted conformal source](restricted-conformal-tail.md). It does not assume that the whole Gram radical is trace-annihilated, or that generic holomorphicity implies rationality or holomorphicity of a reduction. The new arguments await independent review.

## Exact form quotient

Let \(R\) be the chosen DVR, with uniformizer \(\pi\), residue field \(k\) of characteristic \(p\in\{2,3\}\), and fraction field \(K\). Write
\[
S=\bigoplus_{d\ge0}S_d,\qquad \overline S=S/\pi S,
\]
where every \(S_d\) is finite free. Let \(B\) be the normalized integral invariant form, with \(B(\mathbf1,\mathbf1)=1\), and let \(\overline B\) be its reduction. Put
\[
\mathcal R=\operatorname{rad}(\overline B).
\]

For homogeneous \(a\) of weight \(h\), the actual mode adjoint is
\[
(a_m)^\dagger
=(-1)^h\sum_{j\ge0}
(L_1^{[j]}a)_{2h-m-j-2}.
\tag{1}
\]
Every state and mode on the right is integral in the given seed. The sum is finite. Divided translation and divided \(L_1\) are adjoint to each other. These identities show that \(\mathcal R\) is homogeneous, stable under all left modes and the Hasse translations, and hence a vertex ideal by integral skew symmetry.

The accepted inclusion \(I_M\subset\mathcal R\) gives the exact identities
\[
\boxed{
\operatorname{rad}(B_M,\overline B_M)=\mathcal R/I_M,
\qquad
C:=B_M/\operatorname{rad}(\overline B_M)
\simeq\overline S/\mathcal R.
}
\tag{2}
\]
Indeed a class pairs to zero with every class of \(B_M\) exactly when its lift pairs to zero with every state of \(\overline S\). This argument neither enlarges nor saturates the original lattice.

Each grade of \(C\) has a perfect bilinear form. The vacuum remains nonzero and normalized, so \(C_0=k\mathbf1\). Since \(c_p\in\mathcal R\), \(C\) is already a quotient of \(B_1\). Thus the original nilpotence witnesses give
\[
\frac{k[z,y_1,\ldots,y_t]}
{(z^p,y_1^{N_1},\ldots,y_t^{N_t})}
\twoheadrightarrow Q(C),
\tag{3}
\]
and in particular
\[
\dim_k Q(C)\le p\prod_iN_i,\qquad
Q(C)_d=0\quad(d>B_0+2(p-1)).
\tag{4}
\]
The full \(C_2\) convention is retained.

There is also an actual simplicity statement. For \(s\in C_d\), define
\[
A_s=(-1)^d\sum_{j\ge0}
(L_1^{[j]}s)_{2d-j-1}.
\tag{5}
\]
This has degree \(-d\), and normalized vacuum adjunction gives
\[
A_sx=B_C(s,x)\mathbf1\qquad(x\in C_d).
\tag{6}
\]
If a nonzero ideal contains a vector with highest nonzero homogeneous component \(x_d\), choose \(s\in C_d\) pairing nontrivially with \(x_d\). Equation (5) kills every lower component, since they are sent to negative degrees, and sends \(x_d\) to a nonzero multiple of \(\mathbf1\). The ideal therefore contains the vacuum. Hence
\[
\boxed{C\text{ is simple as a vertex algebra}.}
\tag{7}
\]
This does not imply rationality, a semisimple module category, or holomorphicity.

Full positive-coordinate stability of \(\mathcal R\) is not asserted. Equation (1) and the Hasse adjoints prove the mode and divided Möbius statements used here. Adjoints of general higher positive-coordinate coefficients involve divided negative Virasoro operators, which need not preserve \(S\). Thus a further coordinate descent through the full form radical requires its own argument.

## Perfect modules from the original Gram filtration

For each grade and integer \(r\ge0\), define
\[
S_d^{[r]}=\{v\in S_d:B(v,S_d)\subset\pi^rR\},
\qquad
F^r_d=(S_d^{[r]}+\pi S_d)/\pi S_d.
\tag{8}
\]
Let \(F^r=\bigoplus_dF^r_d\). Then
\[
F^0=\overline S,\qquad F^1=\mathcal R,
\qquad
J^r=F^r/F^{r+1}.
\tag{9}
\]
For each fixed \(d\), this filtration has finite length. No uniform length in \(d\) is assumed.

Actual adjoints give its mode stability. If a mode \(a_m\) maps grade \(d\) to grade \(e\), then for \(v\in S_d^{[r]}\), \(w\in S_e\),
\[
B(a_mv,w)=B(v,(a_m)^\dagger w)\in\pi^rR.
\]
Hence \(a_mS_d^{[r]}\subset S_e^{[r]}\). The same proof using the divided adjoints applies to \(T^{[j]}\) and \(L_1^{[j]}\). Each \(J^r\) is consequently an actual graded \(\overline S\)-module, retaining its Hasse and Möbius structure.

On \(F^r_d\), define
\[
b_{r,d}(\bar v,\bar w)
=\pi^{-r}B(v,w)\pmod\pi,
\qquad v,w\in S_d^{[r]}.
\tag{10}
\]
This is well-defined. If \(v\) changes by \(\pi x\) while remaining in \(S_d^{[r]}\), then \(x\in S_d\), and \(w\in S_d^{[r]}\) gives
\[
\pi^{-r}B(\pi x,w)\in\pi R.
\]
Its radical is exactly \(F^{r+1}_d\).

For an elementary verification of the last assertion, an integral symmetric Gram matrix has an orthogonal block decomposition
\[
\bigoplus_a\pi^aU_a,
\tag{11}
\]
with each \(U_a\) unimodular. At two, rank-two unimodular blocks are allowed; diagonalization by units is not assumed. One obtains (11) inductively by taking a matrix entry of minimal valuation: a diagonal entry gives a rank-one block, while a minimal off-diagonal entry with both diagonal entries of larger valuation gives a rank-two block with unit determinant after scaling. Its orthogonal complement is integral, and the process continues.

In a block of valuation \(a\), \(F^r\) retains that block exactly when \(a\ge r\). Formula (10) is nondegenerate on its contribution when \(a=r\), and zero when \(a>r\). Thus
\[
\boxed{
(J^r_d,b_{r,d})\text{ is perfect, and }
\dim_kJ^r_d
=\#\{\text{Gram elementary divisors of valuation }r\}.
}
\tag{12}
\]
The count includes block ranks. In particular, \(J^0=C\).

Dividing the invariant identity by the same \(\pi^r\) on both sides of (10) proves that the forms \(b_r\) are invariant module forms with the original adjoints (1). They are not newly chosen scalar pairings. Also
\[
J^0_0=k\mathbf1,\qquad J^r_0=0\quad(r\ge1),
\tag{13}
\]
because the original vacuum form is a unit.

## Every perfect layer is an actual \(B_1\)-module

The accepted central state \(c_p\) has weight \(2p\), is primary for the full positive-coordinate group, and satisfies
\[
(c_p)_m=0\quad(m\ge0)
\quad\text{on }\overline S.
\tag{14}
\]
The nonnegative modes therefore vanish on every \(J^r\). Its own full primarity implies \(L_1^{[j]}c_p=0\) for \(j>0\). Thus on a perfect layer, equation (1) becomes
\[
((c_p)_m)^\dagger=(c_p)_{4p-m-2}.
\tag{15}
\]
For \(m<0\), the mode on the right is nonnegative and hence zero. Perfectness of the finite graded module forms now implies that the mode on the left is zero as well. Consequently
\[
Y_{J^r}(c_p,z)=0
\qquad\text{for every }r.
\tag{16}
\]
The annihilator of a vertex-module action is a vertex ideal, so it contains \(I_1\), and hence every \(I_M\subset I_1\). Therefore
\[
\boxed{
J^r\text{ is an actual }B_1\text{-module, and hence a }B_M\text{-module}.
}
\tag{17}
\]

Only \(c_p\)'s own full primarity was used in (15). Full positive-coordinate preservation of the Gram filtration or of all \(J^r\) was not needed.

There is a quantitative version using the accepted identities over \(R/pR\). Put \(e=v_\pi(p)\), and retain the actual integral lift \(C_p\). For a negative mode index \(m<0\), its complete adjoint (1) is a positive \(C_p\)-mode plus modes of the states \(L_1^{[j]}C_p\), \(j>0\). The positive modes send \(S\) into \(pS\), and full primarity modulo \(pR\) gives \(L_1^{[j]}C_p\in pS\). Therefore
\[
((C_p)_m)^\dagger S\subset pS,
\qquad
(C_p)_mS^{[r]}\subset S^{[r+e]}.
\tag{17a}
\]
After reduction, every mode of \(c_p\) sends \(F^r\) into \(F^{r+e}\); the nonnegative modes are already zero. The regular normal-product expansion of \(a_M=(c_p)_{-1}^M\mathbf1\) contains \(M\) such commuting factors. Applying the iterate formula to its ideal descendants then proves
\[
\boxed{
v_mF^r\subset F^{r+eM}
\quad(v\in I_M,\ m\in\mathbb Z).
}
\tag{17b}
\]
All other original modes preserve this filtration. Hence the actual closed-word image ideal generated by \(I_M\) on grade \(d\) is zero whenever
\[
eM>\delta_d,
\tag{17c}
\]
where \(\delta_d\) is the largest Gram elementary-divisor valuation on \(S_d\). This is a finite-block operator statement, in addition to trace annihilation; no uniform bound on \(\delta_d\) over all grades is assumed.

Set
\[
\mathcal J=\bigoplus_{r\ge0}J^r.
\tag{18}
\]
For each degree \(d\), only finitely many summands occur. The orthogonal direct sum of the \(b_{r,d}\) is therefore a perfect form on \(\mathcal J_d\). Thus \(\mathcal J\) is a graded \(B_1\)-module with finite-dimensional grades, perfect invariant module forms, and a unique degree-zero vacuum line.

It is not asserted to be a VOA. Its degree-zero vector generates only the quotient \(C=J^0\); the higher layers need not be generated by that vector. Its perfect module pairing is the associated-graded pairing (10), not an inverse to the original physical Gram map. It supplies neither the original coevaluation nor a replacement for the original mixed primal-dual sewing cap.

## Exact realization of the original trace

Let \(W\) be any actual finite homogeneous mode word of net degree zero. It preserves the filtration (8) on each original grade. Finite-dimensional trace additivity gives
\[
\boxed{
\operatorname{Tr}_{\overline S_d}W
=\sum_{r\ge0}\operatorname{Tr}_{J^r_d}W
=\operatorname{Tr}_{\mathcal J_d}W.
}
\tag{19}
\]
The action in the final expression factors through the actual \(B_1\)-module structure (17). This is true for products of zero modes and for words whose intermediate grades differ from the starting grade.

For homogeneous \(a\in\overline S\),
\[
\boxed{
\operatorname{Tr}_{\overline S}o(a)q^{L_0}
=\sum_{r\ge0}\operatorname{Tr}_{J^r}o([a])q^{L_0}.
}
\tag{20}
\]
The sum is coefficientwise finite. Here \(q^{L_0}\) records the supplied integer grading; grades which have the same \(L_0\)-eigenvalue in characteristic \(p\) are not merged. In particular, the original reduced character is
\[
\operatorname{ch}(\overline S)
=\operatorname{ch}(C)+\sum_{r\ge1}\operatorname{ch}(J^r).
\tag{21}
\]
The evaluator descended to \(B_M\) is thus an actual ordinary trace on the module \(\mathcal J\), rather than the graded trace of the VOA \(B_M\) itself. This realizes the original trace without deleting the form-radical channels.

For a prescribed finite range \(d\le N\), only finitely many \(J^r\)'s contribute. Their number is bounded by the largest Gram elementary-divisor valuation occurring in those original grades. This does not prove that those full graded modules are finitely generated, or that their coinvariants are coherent. No truncation of their Hasse descendants is imposed.

The realization is over the residue field \(k\). It does not automatically reconstruct the original trace over the possibly nonreduced ring \(R/pR\) when \(R\) is ramified. The central-ideal evaluator in the accepted note does exist over that larger ring; the field-valued Gram layers must not be substituted for it without an additional comparison.

## The original finite-block trace radical

Fix a degree \(d\), put \(P_d=\overline S_d\), and let
\[
E_d\subset\operatorname{End}_k(P_d)
\]
be the actual finite-dimensional unital algebra generated by the restrictions of all closed mode words. Use its original trace
\[
\tau_d(x)=\operatorname{Tr}_{P_d}x,
\qquad
\mathfrak t_d=\{x\in E_d:\tau_d(xy)=0\text{ for all }y\in E_d\}.
\tag{22}
\]
This uses the physical matrix image, not an arbitrary matrix algebra.

The representation on \(\mathcal J_d\) is the associated-graded representation of \(P_d\). Its kernel consists of operators which strictly raise the finite Gram filtration. It is a nilpotent ideal of \(E_d\), and is contained in its Jacobson radical. Thus (19) loses only extension data invisible to ordinary trace. The perfect form on \(\mathcal J_d\) gives actual adjoints there. It does not assert that adjunction already descends as an involution on the original matrix image before passing to its associated-graded image.

The trace radical has an exact finite-dimensional description. Extend scalars to an algebraic closure of \(k\); finite trace-pairing kernels commute with this flat extension. Write
\[
E_d/\operatorname{Jac}(E_d)
\simeq\prod_{\lambda}\operatorname{Mat}_{r_\lambda}(k),
\]
and let \(m_\lambda\) be the composition multiplicity of its simple module \(L_\lambda\) in \(P_d\), equivalently in \(\mathcal J_d\). Then
\[
\tau_d(x)=\sum_\lambda
(m_\lambda\bmod p)\operatorname{tr}_{L_\lambda}(x_\lambda).
\tag{23}
\]
The Jacobson radical contributes zero, since its elements act nilpotently. The matrix trace pairing is nondegenerate in every characteristic, using the dual matrix units. Hence
\[
\boxed{
\mathfrak t_d/\operatorname{Jac}(E_d)
=
\prod_{\,m_\lambda\equiv0\ ({\rm mod}\ p)}
\operatorname{Mat}_{r_\lambda}(k),
}
\tag{24}
\]
with zero in every other simple block. This is the original finite-block trace radical.

More generally, if \(K_d\) is any actual two-sided image ideal in \(E_d\), then
\[
K_d\subset\mathfrak t_d
\quad\Longleftrightarrow\quad
m_\lambda\equiv0\pmod p
\ \text{for every simple block supported by }K_d.
\tag{25}
\]
Apply this to the image ideal generated by mode words containing a state of the full Gram radical \(\mathcal R\). Equation (25) is the exact additional module-multiplicity condition needed for its annihilation by all original trace tests. It is not implied by the perfectness of \(C\) or of the individual \(J^r\).

For a selected state space, such as the original weight-two zero modes, its trace form is the pullback
\[
T_d(a,b)=\operatorname{Tr}_{P_d}\bigl(o(a)o(b)\bigr).
\]
Its radical can be larger than the pullback of \(\mathfrak t_d\), because it uses fewer test operators. When \(a\in\mathcal R\), the exact layer formula is
\[
T_d(a,b)
=\sum_{r\ge1}\operatorname{Tr}_{J^r_d}\bigl(o(a)o(b)\bigr),
\tag{26}
\]
since the \(J^0=C\) contribution vanishes. Formula (26), rather than form-radical membership, decides the selected trace pairing.

## Why the further perfect quotient can remove the marked block

Suppose \(\omega\in\mathcal R\). Then its image in \(C\) is zero. On every physical grade, however,
\[
o(\omega)=L_0=d\,\mathrm{id}.
\tag{27}
\]
If \(d\ne0\) in \(k\), equation (27) gives
\[
C_d=0,\qquad
P_d=\bigoplus_{r\ge1}J^r_d
\quad\text{at the level of graded dimensions and associated filtration}.
\tag{28}
\]
The original block is then carried entirely by the higher perfect modules, which do not factor through \(C\): their \(\omega\)-action is \(d\,\mathrm{id}\ne0\).

In the same situation, the image ideal generated by \(\mathcal R\) in \(E_d\) contains \(d\,\mathrm{id}\), hence contains the identity and equals \(E_d\). Requiring it to be trace-annihilated would force every multiplicity in (23) to vanish modulo \(p\). This is substantially stronger than the single selected relation
\[
d\dim P_d=0\quad\text{in }k.
\tag{29}
\]
Even (29) does not make the full trace functional zero on \(E_d\).

There is an accepted actual boundary to a universal stronger claim. The [central-charge-forty-eight construction](cofinite-selected-evaluation.md#one-actual-boundary-against-a-stronger-conclusion) gives an eligible holomorphic VOA \(V_{E_8}\otimes W\) with \(\dim V_1=248\). At three, take the accepted weighted conformal seed with scaling parameter divisible by three. Its conformal vector is in the residual Gram radical, while
\[
\operatorname{Tr}_{\overline S_1}o(\omega)
=248=2\ne0\quad\text{in characteristic three}.
\tag{30}
\]
The nonconformal grade-one block is retained in positive Gram layers. This single construction delimits full-radical trace annihilation; it is not a family survey or a counterexample at the selected critical coefficient.

## Nonreduced form scope

Over \(A_0=R/pR\), the radical identity (2) remains exact with the corresponding reduced form and \(I_M\). The word “perfect quotient” needs care there.

If \(e=v_\pi(p)\), a Jordan block \(\pi^aU_a\) of the original Gram form contributes zero to the quotient when \(a\ge e\). For \(0\le a<e\), its form-radical quotient is
\[
(A_0/\pi^{e-a}A_0)^{\operatorname{rank}U_a},
\]
with pairing induced by \(\pi^aU_a\). This pairing identifies the module with its \(A_0\)-linear dual, but the module is not generally projective when \(a>0\). Thus an ordinary dual isomorphism in this Artinian setting is not permission to insert a finite-projective coevaluation. The field construction (8)–(20) avoids making that substitution.

## Remaining module obstruction

The restricted conformal ideal is invisible to the original trace because it annihilates all actual perfect Gram layers, as proved in (14)–(20). The entire form radical is different: it can act on those layers through semisimple blocks, even through the scalar identity (27).

Generic holomorphicity has not supplied a reduction theorem eliminating these additional \(B_1\)-modules or forcing the supported multiplicities in (25) to be multiples of \(p\). The exact original evaluator is now realized on a module with perfect graded forms, but it is not the vacuum module of the perfect quotient. A further holomorphic relation must control the selected higher-layer trace in (26), or its corresponding marked operation, while retaining those actual module channels.
