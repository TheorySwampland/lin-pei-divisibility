# Charged Heisenberg Koszul map and its ground mark

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the twelfth batch. This is a concrete chain calculation for the [dressed nonlocal operation](nonlocal-graded-intertwiner.md), with \(\kappa(h,h)=12\), charge \(1\to-7\), physical grade shift \(+2\), and the original caps retained. The calculations are author derivations awaiting independent review. No factor-compatible integral Fock lattice is assumed.

There is a strict map between source-shifted and ordinary target creation-Koszul complexes before the elliptic evaluator is applied. Returning its source to the original marked complex requires an explicit coherent translation. That translation fixes every Heisenberg-ground vector over the fraction field but is not integral before evaluation in general. After the elliptic evaluator, every paired contact on a Hasse-translation string is integral. This gives an actual integral chain map on an explicit full-rank submodule. Extending it to the whole original creation closure retains a torsion comparison, beginning with the independent \(L_{-2}\) contact displayed below.

## Original integral carrier

Let \(S_R\) denote the accepted graded conformal seed. To avoid assuming that \(h\) itself belongs to a globally Heisenberg-stable order, use the literal creation closure

\[
M_{\lambda,R}
=R[h_{-1},h_{-2},\ldots]\,(S_R\cap V_\lambda).
\tag{0}
\]

Each fixed grade is a finitely generated torsion-free \(R\)-module: the seed is lower bounded, creators raise grade, and only finitely many words and input grades occur. The closure is stable under negative Virasoro operators. It is also stable under the accepted Hasse translation \(L_{-1}^{[k]}=L_{-1}^k/k!\), since

\[
(\operatorname{ad}L_{-1})^{[j]}h_{-m}
=\binom{m+j-1}{j}h_{-m-j}.
\]

No stability under all positive \(h_m\) is assumed. The charged commutator below extends the integral ordinary field product from seed inputs to these actual creation closures. In charge zero, the vacuum remains the original vacuum.

Put \(M_R=M_{1,R}\), \(N_R=M_{-7,R}\), and

\[
\Omega_{M,R}=M_R\cap\bigcap_{m>0}\ker(h_m:M_K\to M_K).
\]

This is a saturated intersection, not a chosen integral Fock factor. The original ground lattice \(S_R\cap\Omega_M\) and its original cap remain marked inside it. The finite-grade conductor of this inclusion is retained; enlarging the ambient carrier does not replace the original cap by a unimodular one.

## Actual commutator and shifted complex

Let \(R\) be the three-adic DVR of the accepted conformal seed, \(K\) its fraction field, and

\[
\mathcal A=R[t,t^{-1},(1-t)^{-1}],\qquad
\mathcal B=\mathcal A[s,s^{-1}].
\]

Write \(x_m=h_{-m}\), \(m>0\). All statements on infinitely many oscillators are interpreted grade by grade, where the relevant source and Koszul sums are finite. Let

\[
O(s,t)=Y(U,st)Y(V_-,s),\qquad
p_m^\pm=s^{\pm m}(t^{\pm m}+1),\qquad a_m=4p_m^-.
\tag{1}
\]

Arrows involving \(O\) before taking the scale coefficient use the usual lower-truncated field completion \(\widehat N_{\mathcal B}\). Every fixed source and target grade gives an ordinary rational coefficient in \(\mathcal A\). The evaluated map (21) is an ordinary map of finite-grade modules; an infinite field series is not asserted to lie in the uncompleted Laurent-polynomial module.

The actual charge-\(-4\) Ward relation gives

\[
\boxed{
h_j^N O-O h_j^M=-4s^j(t^j+1)O
}\qquad(j\in\mathbb Z).
\tag{2}
\]

In particular,

\[
\boxed{x_m^N O=O(x_m^M-a_m).}
\tag{3}
\]

For a commuting sequence \(b_m\), use the homological creation-Koszul complex

\[
K_q(b;M)=M\otimes\Lambda^q\langle e_m:m>0\rangle,
\qquad d_b=\sum_{m>0}b_m\,\iota_m,
\qquad \deg e_m=m.
\tag{4}
\]

The grade assigned to \(e_m\) makes \(d_x\) grade preserving. The contractions anticommute and all \(b_m\) commute, so \(d_b^2=0\) integrally. Equation (3) gives the strict chain map

\[
\boxed{
O\otimes1:
K(x-a;M_{\mathcal B})\longrightarrow K(x;\widehat N_{\mathcal B}).
}
\tag{5}
\]

Equivalently, it is a map \(K(x;M_{\mathcal B})\to K(x+a;N_{\mathcal B})\). On the two unshifted complexes, its exact defect is

\[
\boxed{
d_x^N(O\otimes1)-(O\otimes1)d_x^M
=-4\sum_{m>0}p_m^-O\otimes\iota_m.
}
\tag{6}
\]

Thus the unmodified field product is not a creation-Koszul chain map unless the displayed actual coefficients vanish. A scalar denominator cancellation under the evaluator is weaker than the vanishing of this defect.

The functional \(I\) is not multiplicative. Applying it to (5) does not turn the shifted source into the original complex: \(I((x_m-a_m)f)=x_mI(f)-I(a_mf)\), and the last term cannot be replaced by \(I(a_m)I(f)\). The coherent source comparison is therefore required before claiming a map from the original creation complex.

## Coherent source translation

Over \(K\), the comparison from the original source complex to the shifted source complex is

\[
\boxed{
T_M(s,t)=
\exp\!\left(-\sum_{m>0}\frac{p_m^-}{3m}h_m^M\right),
\qquad
(x_m-a_m)T_M=T_Mx_m.
}
\tag{7}
\]

Positive modes commute, and \([h_m,h_{-m}]=12m\); these two facts prove (7). On each input grade the exponential is a finite sum. Its coefficients for a multiplicity vector \(\boldsymbol k\) are

\[
\prod_m\frac{(-p_m^-)^{k_m}}{(3m)^{k_m}k_m!}
\prod_m h_m^{k_m}.
\tag{8}
\]

The product law \(T(a)T(b)=T(a+b)\) is exact over \(K\). No Baker–Campbell–Hausdorff scalar appears for two source translations, since they use only positive modes. It follows that

\[
\boxed{
OT_M\otimes1:K(x;M_{K,\mathcal B})\longrightarrow K(x;\widehat N_{K,\mathcal B})
}
\tag{9}
\]

is a genuine chain map. If \(\Omega_M=\bigcap_{m>0}\ker h_m^M\), then \(T_M|_{\Omega_M}=1\). Therefore (9) agrees with the original field product on every original source-ground vector. This is the source choice that preserves the ground input without an endpoint scalar correction.

The existence of (7) over \(K\) does not prove it preserves \(M_R\). In a chosen polynomial Fock lattice, (7) is the integral binomial translation \(x_m\mapsto x_m-a_m\). Such a lattice is an additional hypothesis and is not substituted for the original conformal seed here.

## A forced first denominator in the original seed

Let \(b\in\Omega_{M,R}\) be a primitive ground vector of charge \(1\), and put \(w=L_{-1}b\). The integral vector

\[
g=12L_{-1}b-h_{-1}b
\tag{10}
\]

is also Heisenberg ground: \(h_1L_{-1}b=b\), \(h_1h_{-1}b=12b\), and all higher positive modes kill both terms. Any creator-equivariant comparison \(J\) satisfying \((x_1-a_1)J=Jx_1\) and fixing the original ground vectors \(b,g\) must obey

\[
\boxed{
J(L_{-1}b)=L_{-1}b-\frac{p_1^-}{3}b.
}
\tag{11}
\]

Indeed, apply \(J\) to (10) and use \(Jx_1b=(x_1-a_1)b\). The coefficient \(p_1^-/3\) is not in \(\mathcal B\). Since a primitive vector in the saturated kernel \(\Omega_{M,R}\subset M_R\) is primitive in the ambient carrier, (11) is a genuine obstruction to an integral creator-equivariant ground-fixing comparison over \(\mathcal B\), whenever the relevant descendant grade is included. This proof only uses the positive modes over \(K\), so it does not require them to preserve \(M_R\).

Splitting the shift between source and target does not give two integral ground-fixing comparisons before evaluation. If the source and target shifts are \(\sigma_m,\tau_m\), their compatibility requires \(\sigma_m-\tau_m=a_m\). For a charge-\(q\) ground vector, the first analogue of (11) has coefficient \(q\sigma_1/12\). The actual charges \(1,-7\) are both three-units, so integrality on both sides would require \(\sigma_1,\tau_1\in3\mathcal B\), contrary to \(a_1=4p_1^-\notin3\mathcal B\).

These statements concern the unevaluated comparison. They do not obstruct the evaluated map: the elliptic functional has \(I((t^{-1}+1)\mathcal A)\subset3R\), and its complete paired translation cancellation is stronger.

## Evaluator, grade, and full translation contact

Put \(D=d+2/3\in\mathbb Z\), so the dressed fields have ordinary weight \(D\), and set

\[
G(t)=\varepsilon^{-1}t(t-1)^{2D-4},\qquad
\mathcal E(F)=I_t\operatorname{CT}_s\bigl(s^{2D-2}G(t)F(s,t)\bigr).
\tag{12}
\]

The original lattice cocycle unit \(\varepsilon\) is retained. Matrix coefficients of \(O\) on the stated integral closures lie in \(\mathcal A\) after the scale coefficient is selected. The map

\[
\Phi=\mathcal E(O):M_R\longrightarrow N_R
\]

has physical grade shift \(+2\). The same scale convention applied to \(OT_M\) also has shift \(+2\): every positive-mode grade loss in (8) is offset by its power of \(s^{-1}\). The charge remains \(1\to-7\).

Let \(b\) be a Heisenberg-ground vector of charge \(q\). The exact current identity

\[
h_m e^{wL_{-1}}b=q w^m e^{wL_{-1}}b\qquad(m>0)
\]

gives the complete paired contact

\[
\boxed{
T_M e^{wL_{-1}}b
=\left[(1-w/(st))(1-w/s)\right]^{q/3}
e^{wL_{-1}}b.
}
\tag{13}
\]

Define

\[
C_r^{(q)}(t)=[u^r](1-u/t)^{q/3}(1-u)^{q/3}.
\]

In Hasse notation, (13) says

\[
\boxed{
T_M L_{-1}^{[k]}b
=\sum_{r=0}^k s^{-r}C_r^{(q)}(t)
L_{-1}^{[k-r]}b.
}
\tag{14}
\]

No factorial has been silently discarded. The entire contact sequence is determined by

\[
\boxed{
3t(r+1)C_{r+1}^{(q)}
=(3r-q)(t+1)C_r^{(q)}
 +(2q-3r+3)C_{r-1}^{(q)},
}
\tag{15}
\]

where \(C_0^{(q)}=1\) and \(C_{-1}^{(q)}=0\). To derive it, differentiate the generating function and use

\[
3\bigl(t-(t+1)u+u^2\bigr)\partial_u C
=q\bigl(2u-(t+1)\bigr)C.
\]

For the actual forward charge \(q=1\),

\[
C_1=-\frac{t+1}{3t},\qquad
C_2=-\frac{t^2-t+1}{9t^2}.
\tag{16}
\]

Consequently the complete physical level-two identity is

\[
\boxed{
T_M L_{-1}^2b
=L_{-1}^2b-\frac23p_1^-L_{-1}b
-\frac{2s^{-2}}{9t^2}(t^2-t+1)b.
}
\tag{17}
\]

It must be used as a paired identity. The separate \(h_2\) and \(h_1^2\) denominators do not give its valuation.

The [exact evaluator calculation](derived-heisenberg-projection.md#exact-elliptic-moment-ideal) proves

\[
I((t+1)\mathcal A)=3R,\qquad
I((t^2-t+1)\mathcal A)=9R,
\tag{18}
\]

and the [complete contact theorem](derived-heisenberg-projection.md#complete-translation-contacts-are-integral) proves, more strongly,

\[
\boxed{I(C_r^{(1)}\mathcal A)\subset R\quad\text{for every }r\ge0.}
\tag{19}
\]

Thus every contact in (14) is integral after evaluation against every integral rational source coefficient. This also applies to the actual opposite cap direction: its fields have charge \(+4\) and its source has charge \(-7\), giving exponent \(7/3=1/3+2\) in place of \(1/3\). Multiplication by the two integer-power factors preserves (19). Neither direction changes the original cap normalization.

## An actual integral partial chain map

Inside the original creation closure define the explicit submodule

\[
\mathcal T(M_R)
=R[x_1,x_2,\ldots]\,
\operatorname{span}_R\{L_{-1}^{[k]}b:
k\ge0,\ b\in\Omega_{M,R}\}.
\tag{20}
\]

Hasse stability ensures \(\mathcal T(M_R)\subset M_R\). Its fraction-field span is all of \(M_K\), by the characteristic-zero Heisenberg Fock decomposition. This is an actual submodule of the given carrier; no integral tensor factorization is asserted.

Apply \(\mathcal E\) to (9). Equation (19) makes its coefficient operator integral on every \(L_{-1}^{[k]}b\). Equation (9) makes it commute with every creator, so it is integral on the entire submodule (20). Therefore

\[
\boxed{
F_{\mathcal T}=\mathcal E(OT_M)\otimes1:
K(x;\mathcal T(M_R))\longrightarrow K(x;N_R)
}
\tag{21}
\]

is a genuine integral chain map, with the actual charge and grade shifts. It agrees with \(\Phi\) on every original source-ground vector. The construction gives the same statement in the reverse cap direction with its original source and target grades.

The finite-grade cokernel

\[
Q=M_R/\mathcal T(M_R)
\tag{22}
\]

is torsion. It is not proved to vanish. The exact sequence of Koszul complexes induced by (22) retains \(K(x;Q)\); replacing \(\mathcal T(M_R)\) by the entire seed would require an actual comparison through that torsion. This is the extension problem that the independent current relation detects.

## Independent Virasoro contact and the first extension class

The source translation has the full Virasoro conjugation formula

\[
\boxed{
T_M L_{-m}T_M^{-1}
=L_{-m}-\frac13\sum_{j>0}p_j^-h_{j-m}
 +\frac23\sum_{j=1}^{m-1}p_j^-p_{m-j}^-.
}
\tag{23}
\]

It follows directly from \([h_j,L_{-m}]=j h_{j-m}\) and \([h_j,h_{-j}]=12j\). Only the first two commutators occur; the second is scalar. Formula (23), iterated on a word of negative Virasoro modes, is a complete recurrence retaining the actual current operators. It is stronger than treating oscillator denominators separately.

For a charge-one ground vector \(b\), (23) gives

\[
\boxed{
T_M L_{-2}b
=L_{-2}b-\frac13p_1^-x_1b
 +\frac13\bigl(2(p_1^-)^2-p_2^-\bigr)b.
}
\tag{24}
\]

This is the independent \(L_{-2}\) descendant, not the Hasse-translation string (17). Put

\[
\Psi_m(b)=\mathcal E(p_m^-Ob),\qquad
\Psi_{i,j}(b)=\mathcal E(p_i^-p_j^-Ob).
\tag{25}
\]

Commuting \(x_1\) through \(O\) before evaluating (24) gives the exact characteristic-zero extension

\[
\boxed{
F_K(L_{-2}b)
=\Phi(L_{-2}b)
-\frac{x_1}{3}\Psi_1(b)
-\frac13\bigl(\Psi_2(b)+2\Psi_{1,1}(b)\bigr).
}
\tag{26}
\]

The first-moment and second-moment ideals give \(\Psi_1(b),\Psi_{1,1}(b)\in3N_R\). Hence, for this particular descendant,

\[
\boxed{
F_K(L_{-2}b)\in N_R
\quad\Longleftrightarrow\quad
\Psi_2(b)\in3N_R.
}
\tag{27}
\]

This is an exact actual coefficient condition, not a proved nonintegrality statement. The scalar evaluator alone cannot imply it: \(I((t^{-2}+1)\mathcal A)=R\). Modulo three, its numerator is the explicit antipodal coefficient

\[
\boxed{
\overline{\Psi_2(b)}
=2\,\overline{G(-1)}\,
\operatorname{CT}_s\!\left(
s^{2D-4}\,\overline{O(s,-1)b}\right).
}
\tag{28}
\]

The two insertion points are distinct at \(t=-1\); this is a retained actual product coefficient. Its vanishing has not been established.

There is also a formulation that applies to arbitrary marked integral chain maps, without requiring their degree-zero maps to commute strictly with creators. The integral vector

\[
g_2=12L_{-2}b-x_2b-\frac12x_1^2b
\tag{29}
\]

is Heisenberg ground, as follows by applying every positive current mode. Thus

\[
12L_{-2}b=g_2+x_2b+\frac12x_1^2b\in\mathcal T(M_R).
\tag{30}
\]

The class of \(L_{-2}b\) in (22) is killed by twelve. In source Koszul homology, (29) says \([g_2]=12[L_{-2}b]\). Let \(q_N:N_R\to H_0K(x;N_R)\) be the actual quotient. Any integral chain map that induces the prescribed ground operation must therefore send \(\Phi(g_2)\) into \(12H_0K(x;N_R)\). The commutator (3) gives

\[
q_N\Phi(g_2)
\equiv-4q_N\Psi_2(b)
\pmod{12H_0K(x;N_R)},
\]

because \(I((t^{-1}+1)^2\mathcal A)\subset3R\). The invariant obstruction is consequently

\[
\boxed{
\mathfrak c_2(b)=
[\Psi_2(b)]\in
H_0K(x;N_R)/3H_0K(x;N_R).
}
\tag{31}
\]

If this class is nonzero, no such marked integral chain map exists on the full source carrier. Nonvanishing has not been proved; if it is zero, higher extension and cap conditions still remain. At the original fixed grade, this test applies only when the charge-one ground vector \(b\) two physical grades below it is present.

The general integral ground relation is

\[
g_m=12L_{-m}b-x_mb
-\frac12\sum_{i=1}^{m-1}x_ix_{m-i}b\in\Omega_{M,R}.
\tag{32}
\]

It gives the corresponding necessary class

\[
\left[
\Psi_m(b)+2\sum_{i=1}^{m-1}\Psi_{i,m-i}(b)
\right]
\in H_0K(x;N_R)/3.
\tag{33}
\]

Using \(I(f)\equiv f(-1)\pmod3\), this first residue vanishes identically for odd \(m\). For even \(m\), its scalar coefficient at the antipodal product is \(m s^{-m}\) modulo three. This is a uniform current-relation formula, not a family scan or a claim that the actual remaining class is nonzero.

## Endpoint placement and the retained target quotient

The source placement in (7) is necessary to preserve the input ground vector without a scalar contact. If the same annihilator translation is put on the target, the Ward relation gives an extra scalar. With separated translation endpoints \(w_1,w_2\), put

\[
T_N(w)=\exp\!\left(
-\sum_{m>0}\frac{w_1^{-m}+w_2^{-m}}{3m}h_m^N\right).
\]

In the formal region where the ratios \(z_i/w_j\) are small,

\[
\boxed{
T_N(w)O(z_1,z_2)
=\prod_{i,j=1}^2(1-z_i/w_j)^{-4/3}
O(z_1,z_2)T_M(w).
}
\tag{34}
\]

This follows from the scalar commutator
\(\frac43\sum_{m>0}(z_1^m+z_2^m)(w_1^{-m}+w_2^{-m})/m\).
Putting \(w_i=z_i\) produces two diagonal endpoint singularities. A target-placed translation must retain (34) and its endpoint regularization, or use the source normal ordering (7). It cannot be substituted with scalar one. No new cap normalization is supplied by this comparison.

Finally, the creation-Koszul quotient is not automatically the original integral ground lattice. Characteristic zero gives

\[
H_0K(x;N_K)\cong\Omega_{N,K},\qquad
H_jK(x;N_K)=0\quad(j>0).
\]

Integrally there is only the injective original-ground mark

\[
\Omega_{N,R}\hookrightarrow H_0K(x;N_R),
\tag{35}
\]

with possible torsion cokernel and possible higher torsion homology. The original cap with a contragredient ground state kills creation boundaries over \(K\), so it factors through this quotient there. Its integral descent, conductor, and original inverse Gram factors are additional data. The trace factor of an oscillator product cannot replace them.

The resulting construction is therefore an actual integral partial chain map (21), together with an explicit full characteristic-zero extension (7), (23). The remaining comparison is concrete: the torsion quotient (22), the antipodal extension class (31), higher current relations, and the original ground-cap conductor. None is eliminated by the complete Hasse-translation cancellation.
