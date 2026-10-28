# Simple-current mirror residue

## Result

For an **actual bosonic simple-current extension** in a supplied reverse pair, the matched mirror replacement has an explicit character matrix, including fixed-point resolution:

\[
\boxed{(b^{\mathsf T}b)_{ik}
=\mathbf1_{i\in I_0}\sum_{a\in J}\delta_{k,a i}.}
\]

Here \(J\) is the current group, \(I_0\) consists of modules with trivial monodromy against every current, and \(b\) is the branching matrix of local extension modules. There is no freedom to alter this character by choosing a different resolution of the fixed points.

For a cyclic group of order \(p=2\) or \(3\), the replacement is the magnetic character of an actual order-\(p\) automorphism of the original holomorphic host. The character family constructed below has exact modular covariance, with no phase-normalization assumption left over. Consequently the inherited elliptic transfer gives

\[
p=2:\quad 2D'\equiv D\pmod3,
\qquad
p=3:\quad 3D'\equiv D\pmod4.
\]

At the prime dividing the current order, the exact residual is

\[
p=2:\quad D'-D=t-u,
\qquad
p=3:\quad D'-D=2(t-u),
\]

where \(u\) and \(t\) are explicit untwisted and twisted critical multiplicities. These formulas isolate the additional spectral congruence needed. Neither fixed-point resolution nor the inherited transfer eliminates it automatically.

The branching and trace-family derivations here are author research, awaiting independent review. The elliptic transfer itself is inherited from the linked old-unit result, not a new arithmetic theorem.

## Actual input

Use the paired setup of [reverse-host-character-control.md](reverse-host-character-control.md): strongly rational complex VOAs \(V,U\), an actual inverse-ribbon equivalence of their full module categories, and a compatible diagonal holomorphic host

\[
H\cong\bigoplus_{i\in I}V_i\otimes U_i,
\qquad c_H=24n.
\]

Let \(f_i=\operatorname{ch}_{V_i}\), \(g_i=\operatorname{ch}_{U_i}\), so \(Z_H=\sum_i f_i g_i\). Dual labels have equal ordinary characters. Let \(J\) be a finite subgroup of simple currents for which

\[
A=\bigoplus_{a\in J}V_a
\]

is an actual simple, associative, commutative bosonic conformal extension. Its multiplication is part of the input. In particular, every current has integral conformal weight and the current subcategory is isotropic. Mirror transport supplies the corresponding actual extension of \(U\), and diagonal gluing of the local categories supplies the matched holomorphic endpoint \(H'\). The accepted completion results are used for eligibility of these endpoints; they are not re-audited here.

No existence claim is inferred from a formally modular-invariant matrix. Arbitrary pairings of resolved local modules, different discrete torsion, and independent extra autoequivalences are outside this *matched* construction.

## Fixed-point resolution

For a simple \(V\)-module \(V_i\), write

\[
J_i=\{a\in J:a i=i\},\qquad
I_0=\{i:Q_a(i)=0\text{ for every }a\in J\},
\]

where

\[
Q_a(i)=h_a+h_i-h_{a i}\pmod1.
\]

Only \(i\in I_0\) induce to local \(A\)-modules. The endomorphism algebra of the induced module is the twisted group algebra \(\mathbb C^{\alpha_i}[J_i]\). For each irreducible projective representation \(\pi\) of this algebra, with \(d_\pi=\dim\pi\), the corresponding resolved simple module restricts as

\[
X_{i,\pi}\!\downarrow_V
\cong d_\pi\bigoplus_{a\in J/J_i}V_{a i}.
\]

This is the stabilizer-module description in Yamauchi, [*Module categories of simple current extensions of vertex operator algebras*, arXiv:math/0211255v3](https://arxiv.org/html/math/0211255v3), §§2.1–2.2 and Theorem 2.14. Its multiplicities give

\[
\sum_\pi d_\pi^2=|J_i|,
\]

so the contribution to \(b^{\mathsf T}b\) is \(|J_i|\) on every pair of labels in the same local orbit, and zero otherwise. This proves the boxed matrix formula.

For cyclic prime order \(p\), the only stabilizers are \(1\) and \(C_p\), and \(H^2(C_p,\mathbb C^\times)=0\). Thus:

* A free local orbit gives one simple extension module restricting to the sum of the \(p\) orbit modules, and an all-ones \(p\times p\) block in \(b^{\mathsf T}b\).
* A fixed local module splits into \(p\) simple extension modules, each restricting to that same module. Its diagonal entry in \(b^{\mathsf T}b\) is \(p\).
* A nonlocal orbit contributes no local extension module. A fixed module is necessarily local because \(Q_J(i)=h_J\in\mathbb Z\).

For general \(J\), the individual projective dimensions can change the resolution labels, but their square sum is fixed. The matched host character therefore does not depend on those labels. The categorical simple-current invariant formula is also given by Fuchs–Runkel–Schweigert, [*TFT construction of RCFT correlators III: Simple currents*, arXiv:hep-th/0403158](https://arxiv.org/html/hep-th/0403158), Theorem 3.27, with the commutative specialization in Proposition 3.29. Here it is applied to a supplied extension algebra, rather than used as a realizability ansatz.

## Cyclic automorphism and trace family

Now take \(J=\langle J\rangle\cong C_p\), put \(\zeta=e^{2\pi i/p}\), and write \(q_i=pQ_J(i)\in\mathbb F_p\). Monodromy charge is additive in every nonzero fusion channel. Therefore

\[
\sigma\big|_{V_i\otimes U_i}=\zeta^{q_i}\operatorname{id}
\]

is an actual automorphism of \(H\). It fixes the vacuum and conformal vector and respects every vertex-product channel. Its order is exactly \(p\), since a nontrivial current cannot have trivial monodromy against all simple modules in a nondegenerate category. Its fixed subalgebra has the actual decomposition

\[
H^{\langle\sigma\rangle}
\cong\bigoplus_{q_i=0}V_i\otimes U_i.
\]

Define, for \(a,b\in\mathbb F_p\),

\[
F_{a,b}(\tau)=\sum_i\zeta^{bq_i}f_i(\tau)g_{J^a i}(\tau).
\]

In particular, \(F_{0,b}\) is the genuine \(\sigma^b\)-twining character of \(H\), and \(F_{0,0}=Z_H\).

The other rows have the expected twisted-module construction. Induce the simple current \(\mathbf1\boxtimes U_{J^a}\) through the diagonal extension algebra of \(H\). Its restriction to \(V\otimes U\) is

\[
T_a\!\downarrow_{V\otimes U}
=\bigoplus_iV_i\otimes U_{J^a i}.
\]

Monodromy with the \(i\)-th diagonal summand is the scalar required for a \(\sigma^a\)-twisted module, with a simultaneous inverse convention allowed for \(\sigma\). Its induced endomorphism algebra is one-dimensional by Frobenius reciprocity, so it is the unique simple \(\sigma^a\)-twisted \(H\)-module. The twisted extension/module correspondence is the one developed in McRae, [*Twisted modules and \(G\)-equivariantization in logarithmic conformal field theory*, arXiv:1910.13226](https://arxiv.org/abs/1910.13226). On the displayed summands, the operators \(\zeta^{bq_i}\) give genuine order-\(p\) centralizer actions and the traces \(F_{a,b}\).

The actual simple-current multiplication trivializes the associator on \(J\). Thus this cyclic gauging is anomaly-free, with the compatible normalization just specified. Equivalently, every conformal weight in \(T_a\) lies in \(p^{-1}\mathbb Z\), so its cyclic type is zero. The magnetic sum has character

\[
\frac1p\sum_{a,b}F_{a,b}
=\sum_{q_i=0}\sum_a f_i g_{J^a i}
=f^{\mathsf T}b^{\mathsf T}b\,g
=Z_{H'}.
\]

This is the precise orbifold interpretation needed for the arithmetic. It identifies the character of the actual matched endpoint with the magnetic character for the actual automorphism. An isomorphism of arbitrary VOAs is not inferred merely from equality of their characters. The canonical transported algebra gives the usual compatible gauging construction; the coefficient results below need only the displayed actual decomposition.

## Exact modular covariance

The inverse pairing normalizes \(S_U=\overline{S_V}\), while the matched \(T\)-phases cancel because \(c_H=24n\). The simple-current identities give

\[
S^V_{J^a i,k}=\zeta^{a q_k}S^V_{i,k},
\qquad
S^U_{J^a i,k}=\zeta^{-a q_k}S^U_{i,k}.
\]

Also \(q_{J^a i}=q_i\), since all currents are mutually local. Substitution yields the phase-free formulas

\[
\boxed{
F_{a,b}(-1/\tau)=F_{b,-a}(\tau),
\qquad
F_{a,b}(\tau+1)=F_{a,b+a}(\tau).}
\]

For the second identity, the product \(f_i g_{J^a i}\) has fractional exponent \(a q_i/p\), by inverse monodromy. This also proves that the Fourier transforms

\[
z_{a,s}=\frac1p\sum_b\zeta^{-bs}F_{a,b}
=\sum_{q_i=s} f_i g_{J^a i}
\]

have nonnegative integral coefficients. They are the resolved \(H^\sigma\)-sector characters in the corresponding electric/magnetic normalization. Thus the trace data are supplied by the actual construction, including the coherent phases.

## Inherited arithmetic transfer

The old [finite-group elliptic congruence](../../lin-pei-divisibility/work/finite-group-elliptic-congruence.md), accessed through the previous unit's result, already proves the arithmetic implication without unitarity. The new point here is the explicit verification of its trace data from the current-extension branching.

The finite family \(F_{a,b}\) has cyclotomic integral Laurent coefficients and is permuted by the modular group. Its monic orbit polynomial therefore has coefficients in \(\mathbb Z[\zeta][j]\), so values at \(i\) and \(\rho\) are algebraic integers. The order-four action at \(i\) has no nonzero short orbit when \(p\) is odd; the order-three action at \(\rho\) has no nonzero fixed pair when \(p\ne3\). Hence

\[
pD'\equiv D\pmod4\quad(p\text{ odd}),
\qquad
pD'\equiv D\pmod3\quad(p\ne3),
\]

where \(D=\dim H_n\), \(D'=\dim H'_n\). Equivalently,

\[
p=2:\quad D'-D\equiv D\pmod3,
\qquad
p=3:\quad D'-D\equiv2D\pmod4.
\]

No invariant positive Hermitian form, integral model of the VOA, or unknown fixed-point resolution matrix is a premise of this application.

## Critical multiplicity at the current prime

Use the finite matrix \(K_{ij}(n)=[q^0]f_i g_j\) from [reverse-host-character-control.md](reverse-host-character-control.md). Define

\[
u_s=\sum_{q_i=s}K_{ii}(n),
\qquad
t_a=\sum_{q_i=0}K_{i,J^a i}(n).
\]

These are genuine dimensions. At weight \(n\), a twisted sector \(T_a\) with \(a\ne0\) has charge zero because its fractional conformal weight is \(a q_i/p\). Therefore

\[
D=\sum_su_s,
\qquad
D'=u_0+\sum_{a=1}^{p-1}t_a.
\]

For order two, set \(u=u_1\), \(t=t_1\). Then

\[
\boxed{D'-D=t-u.}
\]

To preserve the relevant two-primary target, one must control \(t-u\) modulo \(4/\gcd(4,n)\). In particular, for odd \(n\), the unresolved condition is \(t\equiv u\pmod4\).

For order three, contragredience identifies opposite charges and opposite twisted modules. Thus \(u_1=u_2=u\) and \(t_1=t_2=t\), and

\[
\boxed{D'-D=2(t-u).}
\]

For \(3\nmid n\), preservation of the three-primary target is exactly \(t\equiv u\pmod3\). The factor two is a unit modulo three and does not remove this condition.

The stabilizer contributions are already included in \(t\). A fixed label contributes \(pK_{ii}(n)\) to the new character, rather than one copy. Resolving the fixed point differently cannot change \(t-u\) in the matched construction.

## Limit of modular trace control

There is a precise formal test of what the phase-free modular data alone can prove. For prime \(p\), the nonzero pairs \((a,b)\in\mathbb F_p^2\) form one \(SL_2(\mathbb F_p)\)-orbit. The constant modification

\[
F_{a,b}\longmapsto F_{a,b}+pk\quad((a,b)\ne(0,0)),
\qquad F_{0,0}\longmapsto F_{0,0}
\]

preserves exact covariance and integrality of the Fourier-transformed sector coefficients. It changes the new endpoint by \((p^2-1)k\), while leaving the old endpoint fixed. At the critical coefficient it amounts to

\[
u_0\mapsto u_0+(p-1)k,
\quad u_{s\ne0}\mapsto u_s-k,
\quad t_{a\ne0}\mapsto t_a+pk.
\]

Whenever the original multiplicities permit these subtractions, coefficient positivity also persists. For \(p=2\), the change \(3k\) can alter every residue modulo four while preserving the modulo-three transfer. For \(p=3\), \(8k\) can alter every residue modulo three while preserving the modulo-four transfer.

This is **not** a VOA construction, nor a deformation of the fixed factor characters \(f_i,g_i\). It identifies the exact limitation of the modular-trace argument. Any further theorem must use additional information about the realized bilinear factorization or state products. The parent branch's conformal-energy trace denominator is such additional information and can be applied directly to these two actual endpoints.

## Conclusion

The simple-current specialization removes the unknown branching matrix and all fixed-point-resolution ambiguity. It also makes the prime-to-index transfer applicable with an explicit phase-free family. The remaining same-prime quantity is the difference between one actual twisted critical multiplicity and one actual charged untwisted multiplicity. No universal congruence for that difference, and no counterexample violating the complete Lin–Pei target, is obtained here.
