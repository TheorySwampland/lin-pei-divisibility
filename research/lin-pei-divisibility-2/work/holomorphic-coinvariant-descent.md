# Integral sphere coinvariant and the single trace

Status: an exact presentation of the ordinary one-dual sphere Ward quotient, its possible torsion, and its torsion-free scalar trace sector. Full coordinate-group coinvariants are distinguished from equivariant descent. None of these statements proves the primitive cyclic norm required for Lin–Pei. Written 2026-10-22.

## Model and coordinate

Use the DVR model \(A\) supplied by the accepted [coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement). Let \(R\) be its characteristic-zero DVR, \(K\) its fraction field, and \(k\) its residue field. Its graded pieces are finite free, \(A_0=R\mathbf1\), and all coordinate distributions preserve the model. Put

\[
N=A^\vee=\bigoplus_{h\geq0}\operatorname{Hom}_R(A_h,R),
\qquad
\varepsilon(\mathbf1)=1,\quad
\varepsilon(A_{>0})=0.
\tag{1}
\]

The integral contragredient action is

\[
\langle Y_N(a,w)\phi,b\rangle
=\langle\phi,
Y_A(e^{wL_1}(-w^{-2})^{L_0}a,w^{-1})b\rangle.
\tag{2}
\]

The divided \(L_1\)-stability needed for (2) is part of the model; the integral argument is [McRae, Proposition 6.1 and formula (6.2)](https://arxiv.org/html/1401.2505v2#S6). No perfect invariant form is used to define \(N\).

Write \(a_m^t\) for the ordinary graded transpose of a mode on \(A\):

\[
(a_m^t\phi)(b)=\phi(a_mb).
\tag{3}
\]

This notation does not identify \(a_m^t\) with the mode \(a_m\) of the contragredient module in the same coordinate. Formula (2) performs the opposite-coordinate conversion.

Take \(z\) on \(\mathbb P^1\setminus\{\infty\}\) and \(w=z^{-1}\) at infinity. The integral global-current module used here is defined by

\[
\mathfrak g_A(U)
=\frac{A\otimes_R\mathcal O(U)}
{(L_{-1}\otimes1+1\otimes\partial_z)
 (A\otimes_R\mathcal O(U))},
\qquad
U=\mathbb A^1_R\ \text{or}\ \mathbb G_{m,R}.
\tag{3a}
\]

Thus its representatives are actual regular polynomial or Laurent currents on the indicated open curve. The translation identity makes the residue actions factor through the displayed module. The mode commutator identity makes their actual operator image a Lie algebra under commutators; no abstract Lie algebra structure on the unsaturated quotient (3a) is asserted at residue characteristic two. The Ward relation submodules below use only these residue operators. This is the global regular-current model, with the quotient taken after global sections. The usual coordinate-free characteristic-zero construction uses \(H^0(U,\mathcal V\otimes\omega/\operatorname{Im}\nabla)\); see [Damiolini–Gibney–Tarasca, §§1.6 and 4.1–4.3](https://www.angelagibney.org/wp-content/uploads/2020/05/conVA_journal2.pdf). No comparison with a saturated sheaf quotient, a derived chiral quotient, or its integral base change is assumed here.

A polynomial current on the affine \(z\)-line is a linear combination of \(a z^m dz\), \(m\geq0\). Its residue action on a module at infinity, after (2), is the negative of (3); the common minus sign does not change its relation submodule. Hence the one-point outgoing quotient for (3a) is exactly

\[
W=N/J,
\qquad
J=\sum_{a\in A,\ m\geq0}a_m^tN.
\tag{4}
\]

For the two-point sphere with \(A\) at zero and \(N\) at infinity, its complement is \(\mathbb G_m\), and Laurent currents allow all \(m\in\mathbb Z\). The two residue actions give the balancing presentation

\[
W^{(2)}=
\frac{A\otimes_RN}
{\langle a_mu\otimes\phi-u\otimes a_m^t\phi:
a,u\in A,\ \phi\in N,\ m\in\mathbb Z\rangle}.
\tag{5}
\]

These formulas are therefore the coinvariants of the actual global-current operator Lie images, rather than an unrestricted local residue complex. No quotient by the full coordinate-group action has been inserted.

## Exact vacuum propagation

There is an integral isomorphism

\[
W^{(2)}\xrightarrow{\sim}W,
\qquad
[u\otimes\phi]\longmapsto[u_{-1}^t\phi].
\tag{6}
\]

Its inverse is \([\phi]\mapsto[\mathbf1\otimes\phi]\). Indeed, the inverse kills \(J\) because \(a_m\mathbf1=0\) for \(m\geq0\), and the creation identity gives

\[
[u\otimes\phi]
=[u_{-1}\mathbf1\otimes\phi]
=[\mathbf1\otimes u_{-1}^t\phi].
\tag{7}
\]

For completeness, (6) respects every relation in (5) with no division by a conformal weight. The mode iterate identity gives

\[
\begin{aligned}
(a_mu)_{-1}-a_mu_{-1}
={}&\sum_{j\geq1}(-1)^j\binom mj
a_{m-j}u_{j-1}\\
&-\sum_{j\geq0}(-1)^{m+j}\binom mj
u_{m-1-j}a_j.
\end{aligned}
\tag{8}
\]

Every summand on the right ends in a nonnegative mode. Its transpose therefore has image in \(J\). All binomial coefficients are integers, including when \(m<0\), and the sums truncate on each element of the restricted dual. This proves the claimed well-definedness and (6).

The same creation-and-Ward mechanism underlies propagation of additional regular vacuum modules. For the conclusions here, the explicit one-point and two-point presentations suffice; no collision-boundary flatness theorem is inferred from propagation on the smooth sphere.

## Scalar summand and torsion

Evaluation on the vacuum defines a surjection

\[
p:W\longrightarrow R,
\qquad [\phi]\longmapsto\phi(\mathbf1).
\tag{9}
\]

It is well-defined integrally: \((a_m^t\phi)(\mathbf1)=\phi(a_m\mathbf1)=0\) for every generator of \(J\). Its section sends \(1\) to \([\varepsilon]\). The relation submodule is homogeneous and lies in \(N_{>0}\).

Let \(B\) be the integral, generically nondegenerate invariant form and let

\[
b:A\hookrightarrow N,
\qquad b(a)(u)=B(a,u),
\qquad D=N/b(A).
\tag{10}
\]

For homogeneous \(a\in A_h\), \(h>0\), invariance and creation give the explicit relation

\[
b(a)=(-1)^h\sum_{j\geq0}
\bigl(E^{(j)}a\bigr)_{2h-j-1}^{t}\varepsilon,
\qquad E^{(j)}=\frac{L_1^j}{j!}.
\tag{11}
\]

This follows by taking the coefficient of \(z^0\) in
\(B(Y(a,z)\mathbf1,u)
=B(\mathbf1,Y(e^{zL_1}(-z^{-2})^{L_0}a,z^{-1})u)\).
Only \(j\leq h\) can occur, so the mode index in (11) is nonnegative. Every term is integral. Thus

\[
b(A_{>0})\subseteq J\subseteq N_{>0}.
\]

Consequently there is an exact decomposition and an explicit torsion quotient

\[
\boxed{
W=R[\varepsilon]\oplus T,
\qquad T=N_{>0}/J,
\qquad D\twoheadrightarrow T.
}
\tag{12}
\]

Here \(D_0=0\), and the last map sends the class of \(\phi\) to its positive-degree Ward class. Each \(D_h\), hence each \(T_h\), is a finite torsion \(R\)-module. A stronger bound follows directly from \(\omega_1=L_0\), which is one of the modes in (4):

\[
hT_h=0\qquad(h>0).
\tag{13}
\]

Thus only weights divisible by the residue characteristic can contribute. This does not prove that such torsion occurs for a particular target or that it is unavoidable; it identifies the exact module whose vanishing would be needed.

The rank-one block statement is strictly weaker:

\[
\operatorname{Hom}_R(W,R)=R\,p.
\tag{14}
\]

Scalar blocks over the torsion-free DVR see none of \(T\). In fact, the generic rank-one assertion follows already from (13) and positive grading, without holomorphicity. It therefore cannot by itself be the missing holomorphicity input.

There is a concrete criterion for exact torsion-freeness. Degreewise, reduction and ordinary linear duality give

\[
\operatorname{Hom}_k(W_h\otimes_Rk,k)
=
\{v\in(A\otimes_Rk)_h:
a_mv=0\text{ for all }a\in A\otimes_Rk,\ m\geq0\}.
\tag{15}
\]

Thus \(T=0\) if and only if the reduction has no positive-weight vacuum-like vector. The forward implication is immediate, and the converse uses Nakayama's lemma on each finite \(T_h\). This is a property of the modular reduction, not a consequence asserted here from generic simplicity. Formula (15) also exhibits the possible failure of base change for scalar blocks: the reduction of (14) remains one-dimensional, whereas the dual of \(W\otimes_Rk\) can see new positive-weight classes.

The right side of (15) is exactly the degree-\(h\) vertex centre of \(A\otimes_Rk\), with centre defined by \(Y(a,z)v\in(A\otimes_Rk)[[z]]\) for every \(a\). Thus the torsion question has a concrete special-fibre formulation: positive-weight central vectors, rather than a generic block dimension.

If the chosen integral model has a finite homogeneous vertex-generating set \(S\), this criterion reduces to finite matrices in each fixed degree \(h\): test \(a_nv=0\) for \(a\in S\) and \(0\leq n\leq h+\mathrm{wt}(a)-1\). Larger modes have negative output degree. To see that the generator test suffices, the mode iterate identity shows that if all nonnegative modes of \(a\) and \(b\) kill \(v\), then all nonnegative modes of \(a_mb\) kill \(v\), for every integer \(m\). The first summand contains \(b_{n+j}v=0\), and the second contains \(a_jv=0\). Hence the states whose nonnegative modes kill \(v\) form a vertex subalgebra. Finite integral generation is an additional condition in this observation; it is not supplied merely by the coordinate-hull assumptions.

## The balanced trace already has no torsion

Give \(A_u\otimes N_v\) the balance degree \(v-u\); (6) respects this grading. If \(u\in A_h\) and \(\phi\in N_h\), then \(u_{-1}^t\phi\in N_0\), and

\[
[u\otimes\phi]
=\phi(u)[\mathbf1\otimes\varepsilon].
\tag{16}
\]

Hence the balance-zero component of the actual two-point Ward quotient is exactly \(R\), independently of \(T\). For canonical dual bases,

\[
\left[\sum_i e_i\otimes e^i\right]
=d_h[\mathbf1\otimes\varepsilon],
\qquad
\left[\sum_i L_0e_i\otimes e^i\right]
=h d_h[\mathbf1\otimes\varepsilon].
\tag{17}
\]

This is an actual Ward-compatible single trace with unit normalization. It uses no perfect identification \(A_h\cong N_h\). Eliminating the remaining \(T\) would not change (17), and it would not make its nonzero scalar generator vanish.

For additional ordinary insertions, the corresponding scalar block is the actual matrix coefficient

\[
\phi\bigl(Y(a_1,z_1)\cdots Y(a_s,z_s)\mathbf1\bigr),
\tag{18}
\]

in its formal expansion region. The coordinate-hull model makes its coefficients integral. Formula (18) has exactly one dual insertion; it does not supply a cyclic identification of different placements of \(N\), an \(N\times N\) vertex product, or an integral crossing across the merged four-point boundary.

## Full dilation quotient versus descent

The global dilation group fixing zero and infinity acts with the balance grading above. On the one-point presentation this is the grading of \(N\), up to reversing the sign according to the coordinate at infinity. If one explicitly takes the full \(\mathbb G_m\)-coinvariant quotient, it is exactly the degree-zero summand:

\[
W_{\mathbb G_m}=R[\varepsilon].
\tag{19}
\]

The same is true for invariants, since \(\mathbb G_m\)-representations over \(R\) are graded modules and the degree-zero functor is exact. In distribution notation, \(\binom{L_0}{h}\) acts as one on degree \(h>0\), belongs to the augmentation ideal of the distribution algebra, and kills the vacuum; imposing all these relations eliminates \(T_h\) with a unit coefficient.

Equation (19) is a stronger quotient than (4). Availability of the coordinate distributions on the lattice does not put their images into \(J\). Ordinary equivariant descent retains a graded representation as a sheaf on \(B\mathbb G_m\); it does not discard its nonzero weights. A subsequent pushforward taking invariants does discard them, and that additional operation must belong to the proposed geometric construction if it is used.

For a multipoint family, dilation also acts on the coordinate ring. Thus a state of weight \(h\) can combine with a coordinate monomial of weight \(-h\) to give an invariant. Quotienting the state space alone would not implement the total-coordinate descent of the OPE family. The balance-zero coevaluation sector (17) already survives the correct full action.

## What generic Zhu holomorphicity supplies

There is a parallel distinction for the integral Zhu quotient. Let \(\mathsf Z_R(A)=A/O_R(A)\), with

\[
a\circ u=\sum_{j\geq0}\binom{\mathrm{wt}(a)}j a_{j-2}u,
\qquad
a*u=\sum_{j\geq0}\binom{\mathrm{wt}(a)}j a_{j-1}u.
\tag{20}
\]

The vacuum action gives a split augmentation \(\chi_0:\mathsf Z_R(A)\to R\). Its integrality can also be checked directly from weights in (20): circle products have zero vacuum coefficient, and the vacuum coefficient of the star product is the product of the vacuum coefficients.

Generic strong rationality and holomorphicity give \(\mathsf Z_K(A_K)=K\): Zhu's semisimplicity and irreducible-module correspondence leave only the one-dimensional vacuum top; see [Zhu, Theorems 2.1.2 and 2.2.1–2.2.2](https://www.ams.org/journals/jams/1996-9-01/S0894-0347-96-00182-8/S0894-0347-96-00182-8.pdf). Formation of (20) commutes with localization. Therefore

\[
\mathsf Z_R(A)=R\mathbf1\oplus I_R,
\qquad I_R\otimes_RK=0.
\tag{21}
\]

Every element of \(I_R\) is torsion. Neither its vanishing nor finite generation over \(R\) follows from the generic equality. For example, the universally available relation
\(Ta+\mathrm{wt}(a)a\in O_R(A)\) retains its weight coefficient at a bad prime. Torsion-freeness of \(\mathsf Z_R(A)\) would imply \(\mathsf Z_R(A)=R\), but it is an extra integral assertion.

The modules \(I_R\) and \(T\) are different quotients. In particular, even a scalar special-fibre Zhu algebra would not by itself exclude extra positive-weight vacuum-like vectors inside a reducible modular vacuum representation. No equivalence between these two torsion-vanishing statements is claimed.

## Remaining cyclic comparison

The [finite collision class](nondegenerate-collision-trace.md) already evaluates to \(n d_n\) in the order-four boundary line. Equations (16)–(17) now show that ordinary genus-zero Ward coinvariants with the canonical dual retain exactly the same single scalar trace; a rank square and positive-grade Ward torsion are not obstacles in that balanced sector.

This does not supply a cyclic norm. The scalar line with trivial \(C_4\)-action has \(\widehat H^0(C_4,R)=R/4R\), so its class \(n d_n\bmod4R\) remains precisely the target. Even the stronger conclusion \(W=R\), or the additional quotient (19), would only identify that line and its normalization.

A primitive fourfold descent still needs an actual global construction identifying the corrected OPE trace with the unsplit boundary class and proving the invariant lift is a norm. It must also justify any mixed-dual crossing used to define that construction. Generic rank one, integral scalar blocks, and coordinate-group covariance prove none of these norm or boundary-extension assertions on their own.
