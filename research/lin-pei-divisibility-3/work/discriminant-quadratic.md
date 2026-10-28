# A quadratic discriminant carrier for the complete trace defect

Research date: 2026-10-28. The complete critical trace state gives a bounded, distinguished discriminant class even when the critical Gram conductor is arbitrarily large. After a source-preserving change of seed, its quadratic value detects the full Lin–Pei condition. On the branch where the genus-two trace is integral, that quadratic value has exactly the fractional part of the complete three-coevaluation cubic. No vanishing theorem for this distinguished value is proved. These are author derivations awaiting independent review.

The required even grade-two lattice can be obtained by shrinking a conformal seed while retaining its Virasoro subalgebra. The [arithmetic specialization](arithmetic-finite-presentation.md#statement) and [global integral-seed theorem](conformal-dvr-seed.md#global-model-over-a-number-field) now supply such a seed for an eligible arithmetic representative of every original character. A perfect pairing or a new characteristic-vector theorem is not needed. There is also an actual obstruction to eliminating the trace class by a mode-closed overlattice: the central-charge-72 example already used in this unit has a nonintegral trace state in every mode-closed seed, although its selected cubic is integral.

## Source and model

Start with an original strongly rational holomorphic complex VOA \(V^{\mathrm{orig}}\) of central charge \(c=24n\). The [arithmetic specialization theorem](arithmetic-finite-presentation.md#statement) supplies a number-field VOA \(W_K\) whose complexification \(W\) satisfies the same target hypotheses and has the same entire character as \(V^{\mathrm{orig}}\). It does not assert that \(W\) is isomorphic to \(V^{\mathrm{orig}}\). For the state formulas below, write \(V=W\), \(V_K=W_K\), and \(D=\dim V_n=\dim V^{\mathrm{orig}}_n\). Thus the states and OPE contractions below belong to this arithmetic representative.

Normalize its invariant form by \(B(\mathbf1,\mathbf1)=1\), and retain the entire trace state from the [complete trace-Casimir construction](../../lin-pei-divisibility/work/full-grade-trace-casimir.md):

\[
\tau=(-1)^n\sum_{i,j,k\geq0}(-1)^j
\bigl(L_1^{[k]}u_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i,
\qquad
B(\tau,a)=\operatorname{Tr}_{V_n}o(a),
\qquad
\tau=\frac D{12}\omega.
\tag{1}
\]

Here \(u_i,u^i\) are the original grade-\(n\) dual bases, and every divided positive Möbius correction is retained. The [critical-order note](critical-order.md) gives

\[
\mathcal T_2=B(\tau,\tau)=\frac{nD^2}{12},
\qquad
\mathcal T_3=\operatorname{Tr}_{V_n}o(\tau)^2
=\frac n2 B(\tau,\tau_1\tau)
=\frac{n^2D^3}{144}.
\tag{2}
\]

The [global model theorem, equation (27)](conformal-dvr-seed.md#global-model-over-a-number-field), supplies a graded \(\mathcal O_K\)-seed \(\mathcal S\subset V_K\) with finite projective full grades, vacuum and the unscaled conformal vector, all actual modes, the divided operators \(L_{-1}^{[a]},L_1^{[a]}\), and integral normalized \(B\). It requires no field extension or inversion of a prime. At a selected prime \(\mathfrak p\) over \(p\in\{2,3\}\), set \(R=(\mathcal O_K)_{\mathfrak p}\) and \(S=\mathcal S\otimes_{\mathcal O_K}R\). Then \(R\) is a characteristic-zero DVR with fraction field \(K\), and every grade of \(S\) is finite free. This gives the conformal seed used below for every original character. No perfect pairing, simple reduction, or \(C_2\)-finite special fiber is asserted.

Since (2) depends only on \(n\) and \(D\), both selected trace scalars of \(W\) equal those of \(V^{\mathrm{orig}}\). The target \(12\mid nD\), and the quadratic scalar \(n^2D^2/24\) below, transfer for the same reason. The [application of the seed theorem](conformal-dvr-seed.md#application-to-the-exact-target) also records the transfer of the corrected moment \(\mathcal I_n\) through its character formula. These scalar equalities do not identify the OPE tensors or full genus-three sections of the two VOAs.

The dual \(S^\#\) is an \(S\)-module by invariant adjointness. It need not be a vertex algebra: [McRae, arXiv:1401.2505v2, Proposition 6.1 and the discussion before Proposition 6.4](https://arxiv.org/html/1401.2505v2#S6) distinguishes these assertions. Thus products of two dual elements are not silently treated as integral source operations.

## The conformal line is saturated

Every mode-closed seed as above obeys

\[
\boxed{S_2\cap K\omega=R\omega.}
\tag{3}
\]

Indeed, suppose \(a\omega\in S_2\), with \(a\in K\). Its zero mode acts as \(2aI\) on \(S_2\) and \(3aI\) on \(S_3\). Both lattices have positive rank: \(\omega\ne0\), and \(L_{-1}\omega\ne0\), because

\[
L_1L_{-1}\omega=4\omega.
\]

These scalar matrices preserve free \(R\)-lattices, so \(2a,3a\in R\). Subtracting gives \(a\in R\). The reverse containment follows from \(\omega\in S\). This proof uses actual conformal zero modes, not an arbitrary choice of matrix normalization.

## An even grade-two seed can be arranged

Let \(\operatorname{Vir}(\omega)\subset V_K\) denote the Virasoro vertex subalgebra generated by \(\omega\), and put

\[
U=S\cap\operatorname{Vir}(\omega),
\qquad
S^{\mathrm e}=U+2S.
\tag{4}
\]

Then \(S^{\mathrm e}\) is again a graded seed with the same stated closure properties. The intersection \(U\) is closed under modes and the divided Möbius operators, because both \(S\) and the Virasoro subalgebra are preserved. For \(u,v\in U\), \(s,t\in S\), and every mode index \(m\), the expansion \((u+2s)_m(v+2t)=u_mv+2u_mt+2s_mv+4s_mt\) lies in \(U+2S\). Thus \(S^{\mathrm e}\) is mode closed, contains \(U\), hence the vacuum and \(\omega\), and contains the full lattice \(2S\) in each grade.

The grade-two part of the Virasoro subalgebra is \(K\omega\). By (3),

\[
S^{\mathrm e}_2=R\omega+2S_2.
\tag{5}
\]

For \(x=r\omega+2s\), with \(r\in R\) and \(s\in S_2\),

\[
B(x,x)=12nr^2+4rB(\omega,s)+4B(s,s)\in2R.
\tag{6}
\]

Thus the grade-two lattice can be made even without making any grade perfect. This works over ramified DVRs and residue extensions as well as over \(\mathbb Z_2\). At residue three, multiplication by two is a unit and the evenness condition is automatic.

Evenness is not a property of every original seed. For example, the standard integral form of the actual holomorphic lattice VOA \(V_{E_8^{\oplus3}}\) contains, for a norm-two root \(\alpha\),

\[
h_2(\alpha)=\frac{\alpha(-1)^2+\alpha(-2)}2\mathbf1.
\]

Its membership follows from the coefficient construction in [McRae, Theorem 4.3 and equations (4.33), (4.39)](https://arxiv.org/html/1401.2505v2#S4). In the normalized invariant form,

\[
B\bigl(\alpha(-1)^2\mathbf1,\alpha(-1)^2\mathbf1\bigr)=8,
\qquad
B\bigl(\alpha(-2)\mathbf1,\alpha(-2)\mathbf1\bigr)=-4,
\]

and the cross term is zero, so \(B(h_2(\alpha),h_2(\alpha))=1\). Equation (4) supplies the required even replacement rather than assuming this odd norm away.

## The distinguished finite class and its exact annihilator

Use the replacement \(S^{\mathrm e}\), and set

\[
M=S^{\mathrm e}_2,
\qquad
A=M^\#/M,
\qquad
t=\tau+M.
\tag{7}
\]

The class \(t\) is defined because, for every \(a\in M\), the zero mode \(o(a)\) preserves the original critical lattice \(S^{\mathrm e}_n\); hence

\[
B(\tau,a)=\operatorname{Tr}_{S^{\mathrm e}_n}o(a)\in R.
\tag{8}
\]

This uses the actual trace source in (1). It is not an arbitrarily marked element in a finite quadratic module. The finite module \(A\) has its nonsingular linking form and homogeneous quadratic refinement

\[
b(\bar x,\bar y)=B(x,y)\bmod R,
\qquad
q(\bar x)=\frac{B(x,x)}2\bmod R.
\tag{9}
\]

Evenness (6) makes \(q\) independent of the lift: replacing \(x\) by \(x+m\) changes its value by \(B(x,m)+B(m,m)/2\in R\). This is the usual discriminant construction; compare [Deloup–Massuyeau, arXiv:math/0301040v3, §2.2](https://arxiv.org/abs/math/0301040v3).

The annihilator of the marked trace class is exact:

\[
\boxed{
\operatorname{Ann}_R(t)
=\left\{a\in R:\frac{aD}{12}\in R\right\}.
}
\tag{10}
\]

Indeed \(a\tau\in M\) is equivalent, by (1) and (3), to \(aD/12\in R\). If \(D=0\), the displayed ideal is \(R\), as required. In particular \(12t=0\), independently of the grade-\(n\) Gram conductor. With \(v_\pi(p)=e\), its exponent at \(p\in\{2,3\}\) is

\[
\max\bigl(0,v_\pi(12)-v_\pi(D)\bigr).
\tag{11}
\]

The even replacement retains the same exact trace-class annihilator, because it also contains \(\omega\) and obeys (3).

## The quadratic value has the exact target strength

The actual identities \(B(\omega,\omega)=12n\) and (1) give

\[
b(t,t)=\frac{nD^2}{12}\bmod R,
\qquad
q(t)=\frac{nD^2}{24}\bmod R.
\tag{12}
\]

Consequently the distinguished value

\[
\boxed{nq(t)=\frac{n^2D^2}{24}\bmod R}
\tag{13}
\]

vanishes in \(K/R\), at the selected residue prime \(p\in\{2,3\}\), exactly when \(nD/12\in R\). Vanishing at both primes is therefore equivalent to the global condition \(12\mid nD\). For \(D\ne0\), put \(a=v_p(n)\), \(b=v_p(D)\). At two, integrality of \(n^2D^2/24\) says \(2a+2b\ge3\), equivalently \(a+b\ge2\); at three it says \(2a+2b\ge1\), equivalently \(a+b\ge1\). Ramification multiplies these valuations by \(e\) and changes neither equivalence.

This is a finite quadratic carrier for the target with no large conductor in the marked class itself. Its vanishing is still the unproved assertion. Equations (9)–(13) do not prove vanishing from nonsingularity, finiteness, or evenness of \(M\).

There is an exact comparison with the complete cubic on the weaker integral branch:

\[
\boxed{
\mathcal T_2\in\mathbb Z
\quad\Longrightarrow\quad
\mathcal T_3-\frac{n^2D^2}{24}\in\mathbb Z.
}
\tag{14}
\]

To prove it, write \(E=\mathcal T_2=nD^2/12\in\mathbb Z\). The hypothesis implies \(6\mid nD\), so \(m=nD/6\in\mathbb Z\), and

\[
\mathcal T_3-\frac{n^2D^2}{24}
=\frac{E(m-n)}2.
\tag{15}
\]

If \(E\) is even this is integral. If \(E\) is odd, \(v_2(n)+2v_2(D)=2\), giving either \((v_2(n),v_2(D))=(2,0)\) or \((0,1)\). In the first case \(m,n\) are both even, and in the second both odd. Thus (15) is integral. The same calculation is local over \(\mathbb Z_2\) if only the two-primary part of the premise is available.

At the selected prime, the local premise \(\mathcal T_2\in R\) gives the comparison in \(K/R\)

\[
[\mathcal T_3]=nq(t).
\tag{16}
\]

At residue two, the same parity proof gives (16); the class is nonzero precisely when \(n\) is odd and \(v_2(D)=1\). At residue three, \(\mathcal T_2\in R\) already implies both \(\mathcal T_3\in R\) and \(n^2D^2/24\in R\), so both sides of (16) vanish. Under the global premise of (14), the only possible defect is therefore a two-torsion class. This comparison concerns the entire scalar in (2). It does not replace any of the three original grade-\(n\) coevaluations by a perfect coevaluation. Nor does it identify the three-leg conditional linking tensor of the [earlier marked-defect construction](../../lin-pei-divisibility-2/work/marked-defect-characteristic.md) with the complete three-coevaluation cubic.

The factor in (13) is \(nq(t)\), whereas homogeneity gives \(q(nt)=n^2q(t)\). These must not be identified before the genus-two premise. Under that premise, \(q(t)\) has order at most two at the dyadic prime, so their difference \(n(n-1)q(t)\) vanishes; at residue three both values vanish.

## Isotropic gluing preserves the selected value

Let \(H\subset A\) be isotropic for \(q\), and let \(M_H\subset M^\#\) be its inverse image. Then \(M_H\) is an even integral overlattice, with discriminant form \(H^\perp/H\). If its added weight-two states still act integrally on the retained critical lattice, (8) gives

\[
B(\tau,M_H)\subseteq R,
\qquad t\in H^\perp.
\tag{17}
\]

The trace class descends to \(t_H\in H^\perp/H\), and

\[
q_H(t_H)=q(t),\qquad nq_H(t_H)=nq(t).
\tag{18}
\]

Thus removing an isotropic part of the ambient discriminant form preserves the selected obstruction whenever the actual critical trace remains defined. If the marked class itself is killed, then it was already quadratic-isotropic in the required sense. An unmarked metabolic presentation supplies no proof of the vanishing in (13). This is consistent with the earlier [discriminant-sewing construction](../../lin-pei-divisibility-2/work/discriminant-sewing-invariant.md), whose unmarked Witt class vanishes while its actual marked OPE defect survives.

The extra source requirement is essential. An isotropic subgroup specifies an overlattice of a bilinear space; it does not establish closure of the added states under all modes. Dual lattices are only modules in general, as noted after (2).

## Killing the trace state by a vertex overlattice is too strong

There is a sharp source obstruction that does not depend on any chosen seed. If a mode-closed graded lattice contains \(\tau\), then its zero mode on the nonzero grades two and three has the scalar eigenvalues

\[
\frac D6,\qquad \frac D4.
\tag{19}
\]

Both must belong to \(R\), so \(D/12\in R\). Conversely, when a seed contains \(\omega\) and \(D/12\in R\), it contains \(\tau\). Thus eliminating the trace class by a mode-closed overlattice requires \(D/12\in R\), while the local target requires only \(nD/12\in R\).

This stronger condition fails on an actual eligible VOA. [Gemünden–Keller, arXiv:1909.09626v1, Theorem 1.1](https://arxiv.org/pdf/1909.09626v1) supplies the central-charge-72 example used in the [genus-three note](genus-three-arithmetic.md):

\[
n=3,\qquad D=200,\qquad
\tau=\frac{50}{3}\omega.
\tag{20}
\]

At three its action on \(V_2\) is \(100/3\), so \(\tau\) cannot belong to any mode-closed integral seed. If a seed containing \(\omega\) is supplied, (10) says that the trace class has exact order three. Nevertheless,

\[
\mathcal T_2=10000,\qquad
\mathcal T_3=500000,\qquad
q(t)=5000\bmod R=0.
\tag{21}
\]

The scalar cancellation therefore can hold while a nonzero source torsion class is impossible to remove by vertex gluing. This is an obstruction to the proposed intermediate mechanism, not a counterexample to Lin–Pei.

## Characteristic refinement in an unchanged odd seed

If one keeps an odd grade-two seed over \(R=\mathbb Z_2\), the omitted contact can be stated exactly. Choose a Wu vector \(w\in M\), meaning \(B(w,a)\equiv B(a,a)\pmod{2R}\) for every \(a\in M\). Such a vector exists over \(\mathbb Z_2\): for the Gram matrix \(G\) modulo two, its diagonal vector is orthogonal to \(\ker G\), hence lies in \(\operatorname{im}G\). The quadratic refinement is

\[
q_w(\bar x)=\frac{B(x,x)-B(x,w)}2\bmod R.
\tag{22}
\]

Using the actual trace identity rather than an arbitrary characteristic number gives

\[
q_w(t)+\frac12\operatorname{Tr}_{V_n}o(w)
=\frac{B(\tau,\tau)}2\bmod R.
\tag{23}
\]

The two terms change oppositely when \(w\) is changed. Under \(\mathcal T_2\in\mathbb Z_2\),

\[
[\mathcal T_3]
=nq_w(t)+\frac n2\operatorname{Tr}_{V_n}o(w).
\tag{24}
\]

There is no theorem here identifying \(\omega\) with a Wu vector of an arbitrary seed. That identity would itself require proof, and the existence argument just given is not automatically \(R\)-linear for a general dyadic residue extension. The even replacement (4) avoids both issues and gives the uniform formulation (13).

## Remaining arithmetic relation

The unresolved source statement has a concrete finite form: prove \(nq(t)=0\) for the actual trace class (7) in the even grade-two discriminant module of the arithmetic representative. Such a carrier now exists for every original character by the specialization and seed theorems. Under the weaker genus-two premise, its value is exactly the parity of the complete cubic by (16). Its class has uniformly bounded annihilator by (10), while the unused parts of the critical discriminant may have arbitrarily deep conductor. Proving its vanishing for these representatives would prove the target for the original complex VOAs by the scalar transfer above.

An eventual cancellation theorem must explain the distinguished quadratic value through additional actual VOA relations. Ordinary isotropic reduction preserves it, and placing \(\tau\) in a mode-closed self-dual enlargement is contradicted by (20). The present construction supplies the carrier and the source comparison, not the missing holomorphic vanishing.
