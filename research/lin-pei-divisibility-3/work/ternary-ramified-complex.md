# A ramified total complex for the ternary return

Research date: 2026-10-28. On the branch \(P_V(0)\ne0\), the marked full crossed intertwiner has an arithmetic coefficient field, and this note constructs a finite integral comparison complex for the completed order-three return, with all three actual intertwiners retained. Its first determinant coefficient recovers the normalized selected Jacobi moment after division by an explicit lattice index. That division has not been shown to be integral. If \(P_V(0)=0\), the selected scalar already vanishes. An unconditional calculation over the seed DVR with \(\zeta_3\) identifies an actual weight-two comparison cone with an \(R/3R\) quotient; replacing the permutation lattice by a root-stack character lattice discards this quotient unless it is retained in the total complex.

The original Lin–Pei proposition remains unresolved. The constructions below are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full. The [full-coordinate integral seed](integral-coordinate-action.md), the [fixed cover normalization](ternary-cover-normalization.md), and the [finite triple source](ternary-jacobi-source.md) are used with their stated scope. No individual integral twisted module, perfect pairing, or integral vacuum sewing section is assumed.

## Arithmetic setting

Write

\[
f=Z_V=P_V(j),\qquad a=P_V(0),\qquad h=\frac{8n}{3}.
\]

After character-preserving arithmetic specialization, let \(S\) be the full-coordinate seed over a DVR \(R\) of residue characteristic three. A finite extension of \(R\) is permitted to contain the marked cover parameters and \(\zeta=\zeta_3\). Put

\[
\pi=\zeta-1,\qquad \pi^2=-3\zeta,
\qquad t=2u^3,\qquad v_3(t)=\frac34.
\tag{1}
\]

Here \(v_3(3)=1\); \(\pi\) need not be a uniformizer of the extended DVR. At each of the three unramified attachment nodes, the original coordinate is exactly

\[
q_{\mathrm{node}}=tY.
\tag{2}
\]

There is no omitted unit power series in (2). Such a series occurs only if the algebraic parameter \(Y\) is subsequently replaced by an Abel parameter.

The actual geometric intertwiners retain their unscaled cubic coupling

\[
\kappa_V=3^{-6n}a.
\tag{3}
\]

The single arithmetic normalization of the completed scalar is multiplication by \(3^{6n}\). It will be placed in the complete kernel weight, rather than distributed among, or used to replace, the three intertwiners.

The matrix construction below is over the arithmetic coefficient field of the full marked crossed intertwiner established next. Its proof uses the algebraic state sheaf, the fixed cover and cap convention, and the nonzero coefficient (3). Ordinary seed integrality alone is not being cited as the descent theorem.

### A finite coefficient-field lemma

There is an algebraic route which does not evaluate a complex CM period. Let \(K_0\) be a number field of definition of the three relevant modules, their actions, and their chosen homogeneous bases. Suppose the formal coefficient equations defining a specified intertwiner space are row-finite homogeneous \(K_0\)-linear equations, and that its complex solution space is one-dimensional. Then an intertwiner whose one specified nonzero coefficient is algebraic has all its formal coefficients in the same finite extension of \(K_0\).

To prove this, let \(F=K_0^{(\mathcal A)}\) be the free vector space on the coefficient coordinates and \(N\subseteq F\) the span of the equation rows. The solution space over an extension \(L\) is

\[
\operatorname{Hom}_L((F/N)\otimes_{K_0}L,L).
\tag{3a}
\]

Its dimension over \(\mathbb C\) is one. A basis of \(F/N\), followed by faithful scalar extension, shows that \(F/N\) itself has dimension one: dimension zero would give no solution, and two independent basis vectors would give at least two independent functionals after extension. The nonzero anchor coefficient therefore identifies every other coordinate with a \(K_0\)-multiple of the anchor. This proves the assertion even though the initial coefficient list is infinite.

### The complete crossed line and its algebraic presentation

Let \(T_g,T_{g^2}\) be the complete BDM twisted modules of \(W=V^{\otimes3}\), before restriction to the fixed-point VOA. [Gui, arXiv:2111.04662v3, Definition 4.1.1 and Theorem 4.1.10](https://arxiv.org/html/2111.04662v3#S4.SS1) define the full twisted intertwiner using all fields of \(W\) and identify evaluation at \(1\) with its three-point twisted block. [Theorem 2.2.6](https://arxiv.org/html/2111.04662v3#S2.SS2) identifies that same multilinear functional with the untwisted block on the permutation cover. These are statements about the complete modules.

For the type

\[
\mathcal I_{\mathrm{cross}}
=\mathcal I\binom{T_{g^2}}{T_g\ T_g},
\tag{3b}
\]

the three puncture monodromies are \(g,g,(g^2)^{-1}=g\). Their connected degree-three cover is the genus-one curve

\[
E:\quad y^3=x(x-1),
\]

with one copy of the seed vacuum module \(V\) at each of its three ramification points. Holomorphy and the factorization formulas [Gui, Appendix A, (A.1), (A.2), and Corollary A.1](https://arxiv.org/html/2111.04662v3#A1) give

\[
\boxed{\dim_{\mathbb C}\mathcal I_{\mathrm{cross}}=1.}
\tag{3c}
\]

One must still distinguish the analytic definition from a row-finite algebraic presentation. Gui's definition includes convergence and analytic continuation. We do not infer convergence from an unspecified formal twisted Jacobi identity. Instead, use the ordinary cover Ward quotient, whose definition is [Gui, §1.2.1](https://arxiv.org/html/2111.04662v3#S1.SS2.SSS1); Theorem 1.2.2 supplies its analytic characterization.

Here is the arithmetic presentation and the base-change argument. Put \(K_0=K(\zeta_3)\), with a further finite algebraic branch extension if required by the fixed marking. The curve, its three marked points, and the root coordinates above \(0,1,\infty\) are algebraic over this field. The full \(\operatorname{Aut}\mathcal O\)-action constructs the filtered algebraic state sheaf \(\mathscr V_{E,K_0}\). For each finite weight bound \(H\) and pole bound \(m\), its piece

\[
\mathscr V_{E,K_0}^{\le H}\otimes\Omega_E(mD),
\qquad D=P_0+P_1+P_\infty,
\]

is a finite-rank algebraic vector bundle. Global sections commute with the extension \(K_0\subset\mathbb C\), by [flat base change, Stacks Project, Lemma 30.5.2](https://stacks.math.columbia.edu/tag/02KH). GAGA identifies the resulting global sections with the analytic ones. Passing through all finite \(H,m\) recovers the global meromorphic state-valued differentials in the cover definition.

Let \(\mathcal R_{K_0}\subset V_{K_0}^{\otimes3}\) be the span of their residue actions. In algebraic local coordinates its generators are

\[
\sum_{i=1}^3
v_1\otimes\cdots\otimes
\operatorname{Res}_{t_i=0}
Y(s_i(t_i),t_i)v_i
\otimes\cdots\otimes v_3.
\tag{3d}
\]

Every such row is finite. The section has a finite lower Laurent bound and a finite state-weight bound; positive mode truncation then leaves only finitely many terms on the specified input state. Its coefficients belong to \(K_0\). The preceding global-section comparison shows that \(\mathcal R_{K_0}\otimes\mathbb C\) is the entire analytic cover relation space, not just a chosen family of necessary local identities. Hence

\[
Q_{K_0}=V_{K_0}^{\otimes3}/\mathcal R_{K_0},
\qquad
\operatorname{Hom}_{\mathbb C}(Q_{K_0}\otimes\mathbb C,\mathbb C)
\simeq\mathcal I_{\mathrm{cross}}.
\tag{3e}
\]

By (3c) and faithful field extension, \(Q_{K_0}\) is one-dimensional. This is the row-finite algebraic presentation of the entire crossed line needed by the lemma.

When \(a\ne0\), the class of the bare triple vacuum is nonzero in this quotient because its marked value is \(\kappa_V=3^{-6n}a\ne0\), up to the already fixed algebraic branch unit. Every other class is a \(K_0\)-multiple of that class. Therefore the whole marked functional at \(1\) takes values in \(K_0\). The \(L_0\)-covariance formula in [Gui, Proposition 4.1.5, equation (4.1.9)](https://arxiv.org/html/2111.04662v3#S4.SS1) recovers the complete formal intertwiner from this value. The BDM modules have diagonal rational weights, so a homogeneous matrix coefficient is a single rational-power monomial in the insertion variable, with this algebraic value as coefficient.

Consequently every middle map in (9) is an algebraic restriction of the same full operator. The centralizer projections have coefficients in \(K_0\); they introduce no independently chosen fusion-line normalizations. The canonical BDM creation and opposite-cap maps provide the algebraic right and left maps as well. Thus all bounded matrices used by (16) have a common number field of definition compatible with (3).

If \(a=0\), the complete scalar \(\mathcal J_n\) is already zero by the Ward evaluation, so the potentially obstructed branch does not require a nonzero bare anchor. This argument proves field descent, with denominators allowed. It proves neither integral twisted lattices nor the determinant divisibility (19), and assigns no valuation to a complex CM period.

## Paired jet and Rees transport

The [elliptic local-duality calculation](elliptic-local-duality.md) proves the exact paired-jet identity

\[
\sum_{r=0}^{H}q^r\otimes q^{-r-1}\,dq
\longmapsto
\sum_{r=0}^{H}Y^r\otimes Y^{-r-1}\,dY
\qquad(q=tY).
\tag{4}
\]

Its untruncated form is \(dq_2/(q_2-q_1)=dY_2/(Y_2-Y_1)\). The jet and its full residue dual must be transported together before truncation. The factors \(t^r\) and \(t^{-r}\) cancel term by term in (4).

On the finite state filtration \(F_HS=\bigoplus_{r\le H}S_r\), the linear coordinate map is

\[
A_t|_{S_r}=t^r I.
\]

Its image is the Rees lattice \(\bigoplus_{r\le H}t^rS_r\). The corresponding algebraic dual is \(\bigoplus_{r\le H}t^{-r}S_r^\vee\). Via the original generic invariant form, \(S_r^\vee\) is identified with the actual dual lattice \(S_r^\#\), not with \(S_r\). Thus

\[
\sum_i e_i\otimes e^i
\longmapsto
\sum_i A_te_i\otimes(A_t^{-1})^\vee e^i
\tag{5}
\]

is the same coevaluation. For a further unit formal coordinate, the full-coordinate seed supplies the corresponding integral filtered matrix; its dual must still be the inverse transpose. Full coordinate action is not an assertion that the invariant form is a scalar metric fixed by every such matrix.

For the finite three-node problem, take the tensor product of the three finite dual pairs in (4), regarded as complexes in degree zero, with the required total grade bound. This is an explicit integral paired-jet totalization in the algebraic \(Y\)-charts. It removes no original inverse Gram matrix. It also supplies no arithmetic vacuum functional on the resulting state module.

The same cancellation is visible in every closed triple return. If changes of the lattices at its three vertices are represented generically by \(A,B,C\), the actual matrices change by

\[
R'=BRA^{-1},\qquad M'=CMB^{-1},\qquad L'=ALC^{-1}.
\]

Therefore

\[
\boxed{L'M'R'=A(LMR)A^{-1},\qquad
\operatorname{Tr}(L'M'R')=\operatorname{Tr}(LMR).}
\tag{6}
\]

Rees weights and parabolic shifts can make the coordinate comparison integral. Keeping all three maps and their duals makes those weights telescope in the closed scalar. They cannot, by themselves, improve its valuation.

For a cubic root chart \(x=\xi^3\), the underlying seed grade \(k\) of the bare twisted module can be recorded as root degree \(8n+k\). This gives an integral grading on the cover chart. The base Euler operator remains \(\xi\partial_\xi/3\); no integral action of this divided operator is asserted. The integral total charge of the three external fields does not justify applying it separately to the intermediate modules.

## Bounded actual return

Retain the notation of [the finite source](ternary-jacobi-source.md#the-finite-triple-return). For each index

\[
I=(w,j,k,\ell),\qquad
0\le w\le3n,\quad k,\ell\ge0,\quad
k+\ell\le36n,\quad k\equiv j,\quad\ell\equiv-j\pmod3,
\tag{7}
\]

put \(\delta=(k+\ell)/3\), \(\alpha=h+k/3\), and \(\beta=h+\ell/3\). There are three finite generic spaces

\[
E_{0,I}=W_w,\qquad E_{1,I}=P_j[\alpha],\qquad
E_{2,I}=Q_j[\beta],\qquad W=V^{\otimes3}.
\]

The outer space is the full original tensor grade. Its electric projection is explicitly

\[
e_j=\frac13\sum_{b=0}^2\zeta^{-jb}g^b.
\tag{8}
\]

Use the actual right intertwiner followed by its restriction to \(e_jW_w\), written as a map on \(W_w\) by including (8), and the actual middle and left intertwiners:

\[
\begin{aligned}
R_I&=u_{w+h-\alpha-1}e_j:E_{0,I}\longrightarrow E_{1,I},\\
M_I&=u_{\alpha+h-\beta-1}:E_{1,I}\longrightarrow E_{2,I},\\
L_I&=\iota_j u_{\beta+h-w-1}:E_{2,I}\longrightarrow E_{0,I}.
\end{aligned}
\tag{9}
\]

Here \(\iota_j\) is the inclusion of the electric constituent. Thus

\[
\operatorname{Tr}_{E_{0,I}}(L_IM_IR_I)
=\operatorname{Tr}_{U_j[w]}(L_IM_IR_I).
\tag{10}
\]

Formula (8) is a generic projector, not an integral splitting of the tensor seed.

Let \(K_{N,s}\) be the explicit prime-form kernel in equation (5) of [the source note](ternary-jacobi-source.md#the-complete-charged-kernel), and set

\[
\gamma_{w,\delta}
=3^{6n}\sum_{r=1}^{6n}r^2K_{3n-w,r+2w-\delta}.
\tag{11}
\]

Terms with impossible indices are zero. These weights may be rational and may have negative three-adic valuation. They contain the one anomaly multiplier \(3^{6n}\). The exact completed scalar is

\[
\boxed{
\mathcal J_n
=\sum_I\gamma_{w,\delta}
\operatorname{Tr}(L_IM_IR_I).
}
\tag{12}
\]

All original pairings and all three actual intertwiners in (9) remain. The same finite bounds (7) suffice; no individual charged coefficient is required to be integral.

## Integral determinant complex

For each \(I\), introduce an auxiliary scalar variable \(s\), unrelated to the curve coordinate, and the generic matrix

\[
D_I(s)=
\begin{pmatrix}
I&0&-s\gamma_{w,\delta}L_I\\
-R_I&I&0\\
0&-M_I&I
\end{pmatrix}
=D_{0,I}+sD_{1,I}.
\tag{13}
\]

The middle and outer blocks can have different dimensions. Block elimination gives

\[
\det D_I(s)
=\det\bigl(I-s\gamma_{w,\delta}L_IM_IR_I\bigr),
\qquad \det D_{0,I}=1.
\tag{14}
\]

Choose at the vertices the finite seed and cover lattices, transported as paired Rees lattices when the node chart changes. Their direct sum is a full lattice \(\Lambda_I\) in \(E_{0,I}\oplus E_{1,I}\oplus E_{2,I}\). No stability of \(\Lambda_I\) under (9) is assumed. Define the full graph lattice

\[
\boxed{
C_I=D_{0,I}^{-1}\Lambda_I\cap D_{1,I}^{-1}\Lambda_I.
}
\tag{15}
\]

Since \(D_{0,I}\) is invertible and only finitely many matrix entries occur, \(C_I\) is a finite free full lattice. It can be found by finite lattice intersection, or by clearing the finite matrices and applying Smith reduction. Both \(D_{0,I}\) and \(D_{1,I}\) map \(C_I\) into \(\Lambda_I\). Consequently

\[
\boxed{
\mathscr C_{\mathrm{ret}}
=\bigoplus_I
\left[C_I\otimes_RR[s]
\xrightarrow{\ D_I(s)\ }
\Lambda_I\otimes_RR[s]\right]
}
\tag{16}
\]

is an explicit finite complex of free \(R[s]\)-modules, in degrees \(-1,0\). Its differential is integral even when the individual twisted maps and kernel weights are not. The total complex retains every map in (9); it does not replace them by an Euler rank or by a finite-order operator. It is generically acyclic away from its determinant divisor.

Choose bases and let \(d_I\in R\setminus\{0\}\) generate the determinant ideal of the finite-index inclusion

\[
D_{0,I}C_I\subseteq\Lambda_I.
\]

Let \(d=\prod_Id_I\), up to a unit. The determinant polynomial \(p(s)\) of (16) then satisfies

\[
\boxed{
p(s)=d\prod_I
\det\bigl(I-s\gamma_{w,\delta}L_IM_IR_I\bigr)
\in R[s],\qquad p(0)=d.
}
\tag{17}
\]

In particular,

\[
\boxed{
\mathcal J_n=-\frac{p'(0)}{p(0)}.
}
\tag{18}
\]

Changing the lattice bases multiplies \(p\) by a constant unit, which cancels in (18). Rescaling the vertex lattices as in (6) changes the index presentation while leaving the generic determinant ratio and its first coefficient unchanged.

Equation (16) is the promised integral total complex on the nonzero-anchor branch, whose coefficient field was established above. Its existence does not prove the desired arithmetic, because the correct specialization at \(s=0\) is a torsion complex with determinant \(d\), not a canonically trivial integral complex. The remaining assertion is only

\[
\boxed{p'(0)\in p(0)R.}
\tag{19}
\]

There is no requirement that \(p(0)\) be a unit, that every return preserve its lattice, or that all coefficients of \(p(s)/p(0)\) be integral. Thus (19) allows precisely the complete first-order cancellation sought in (12).

An integral perfect complex does not imply (19): the two-term complex with differential \(3-s\) has first negative logarithmic derivative \(1/3\). This elementary example is a statement about the inference from integral complexes, not a VOA counterexample. The next section locates a corresponding nonunit comparison in the actual VOA source.

## Root-stack comparison on the actual stress orbit

A \(\mu_3\)-comodule is \(\mathbb Z/3\)-graded, so its invariant summand is exact even in residue characteristic three. This is the diagonalizable-group statement of [Abramovich–Olsson–Vistoli](https://aif.centre-mersenne.org/articles/10.5802/aif.2378/). The interpretation as a parabolic or root-stack module is developed by [Borne–Vistoli](https://arxiv.org/abs/1001.0466). Neither fact identifies this integral grading with the constant permutation action on the original tensor seed.

That difference occurs in weight two without any family construction. The three unscaled stress vectors span

\[
P_\omega=R\omega_1\oplus R\omega_2\oplus R\omega_3,
\]

and \(g\) rotates them. The character lattice has basis \(v_0,v_1,v_2\), with integral comparison

\[
F:E_\omega\longrightarrow P_\omega,
\qquad Fv_j=\sum_{i=0}^2\zeta^{ij}\omega_{i+1}.
\tag{20}
\]

Subtracting the first row and column, then using \(\zeta^2-1=\pi(\zeta+1)\), gives Smith factors

\[
\boxed{
F\sim\operatorname{diag}(1,\pi,\pi^2),\qquad
\operatorname{coker}F\simeq R/\pi R\oplus R/3R.
}
\tag{21}
\]

Equivalently \(F^{-1}=\frac13\overline F^{\mathsf T}\). The comparison complex

\[
\mathscr C_\omega=[E_\omega\xrightarrow{F}P_\omega]
\tag{22}
\]

is integral and generically acyclic, but is not integrally acyclic. On reduction, the permutation \(g\) is nontrivial unipotent on \(P_\omega\). On a \(\mu_3\)-character lattice the section \(\zeta\) acts as the identity after reduction. Hence the original permutation lattice cannot be silently treated as that character lattice.

The node comparison multiplies weight-two states by \(t^2\). On this stress orbit its combined matrix is \(t^2F\). Factoring out the common Rees line leaves exactly (22); absorbing the tangent valuation \(3/4\) therefore does not remove the \(R/3R\) comparison quotient.

## The retained residue map

Let

\[
b=3^{6n}v_2
\]

be the actual anomaly-normalized fused state. The complete Ward calculation in [the source note](ternary-jacobi-source.md#what-the-integral-seed-supplies) gives

\[
B(b,\omega_i)=\frac{8na}{3},\qquad
B(b,\omega_W)=8na.
\tag{23}
\]

Thus its evaluation on the character lattice (20) is the integral row

\[
\bigl(B(b,Fv_0),B(b,Fv_1),B(b,Fv_2)\bigr)
=(8na,0,0).
\tag{24}
\]

Extending this row across \(F\) gives (23), with its possible denominator. The exact comparison residue is the well-defined map

\[
\boxed{
\operatorname{coker}F\longrightarrow K/R,
\qquad
[x_0\omega_1+x_1\omega_2+x_2\omega_3]
\longmapsto
\frac{8na}{3}(x_0+x_1+x_2)\pmod R.
}
\tag{25}
\]

It is well defined because the column sums of \(F\) are \(3,0,0\). The augmentation gives a surjection \(\operatorname{coker}F\to R/3R\); its kernel is the \(R/\pi R\) summand in (21). Formula (25) kills that kernel and retains the rational-prime-three quotient. On the possible forbidden branch \(na\in R^\times\), it detects that quotient with exact annihilator \(3R\).

This is also the connecting class of the row (24) under the dual exact sequence

\[
0\longrightarrow P_\omega^\vee
\longrightarrow E_\omega^\vee
\longrightarrow\operatorname{Ext}^1_R(\operatorname{coker}F,R)
\longrightarrow0.
\tag{26}
\]

Consequently exact root-stack invariants can produce an integral evaluation on the character lattice while the comparison to the original tensor stress vectors remains nonintegral. The complete return complex (16) retains the generic electric projector (8), so it does not discard this distinction.

## Boundary of the construction

The positive constructions are (4)–(6), which transport the complete paired jet and its residue dual, and (13)–(18), which package the bounded actual three-intertwiner kernel into a finite integral determinant complex. The explicit stress cone (22) identifies a comparison term which cannot be removed merely by changing to a good node chart, adding a root grading, or citing generic acyclicity.

These calculations do not prove that the residue of the entire determinant complex equals the stress residue term by term; the actual descendant and contact contributions must still be retained. Their complete scalar evaluation is already

\[
\mathcal J_n
=\operatorname{Tr}_{W_{3n}}o(b)-16na
\sum_{r=1}^{3n}\sigma_1(r)\dim W_{3n-r}.
\tag{27}
\]

The contact is integral. A new holomorphic relation would need to show that the marked first determinant coefficient in (19) is divisible by its constant index, or construct an integral primitive for its full residue. No such primitive has been obtained here. Rees transport and the existence of the integral total complex are valid without it; selected-moment integrality is the remaining assertion.
