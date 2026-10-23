# Completed translation invariant

Research date: 2026-10-23. An ordinary global Ward lift, if it exists, can be chosen invariant under every distribution of formal Tate translation. The complete positive-weight invariant module is an explicit inverse limit of the actual correction grades at weights \(3^r\), with integral unit-normalized divided \(L_1\) transition maps. This limit is nonzero: its projection to the conformal line is surjective already in \(K=\nu I/A\). Divided negative stress states supply the compatible tails that pure translation descendants miss. Finite nonvacuum pairings have an exact dual direct-limit criterion, and the first stress endpoint survives that criterion. No full global Ward lift or selected Lin–Pei cancellation is constructed.

The [entry](../ENTRY.md) was reread in full, starting from clean `08d0b24`. The inputs are the [global translation normalization](global-translation-normalization.md), the [original-row extension](original-row-invariant.md), the [actual stress endpoint](torsion-stress-restriction.md), and the full negative coordinate action retained in the [Frobenius conformal quotient](saturated-virasoro-invariant.md). This is an author derivation. The only external topological fact used below is linear compactness of inverse limits of discrete finite-length modules, as in Gérard Elie Cohen, [*Profinite modules*, Lemma 2.2 and Theorem 4.3](https://doi.org/10.4153/CMB-1973-064-5).

## The continuous normalization

Work over the coefficient DVR \(S\) above three, with \(3\nmid n\), \(V_2=F\omega\), and

\[
\nu=n/12,\qquad \kappa=12n,\qquad
0\longrightarrow H_I\longrightarrow E\longrightarrow A/I\longrightarrow0.
\tag{1}
\]

Each conformal grade of \(H_I\) has finite length, and \(H_{I,0}=0\). Give

\[
\widehat H_I=\prod_{b>0}H_{I,b}
\tag{2}
\]

the product of the discrete grade topologies. At a fixed finite sewing cutoff \(Q^{N+1}\), the correction module is a finite product of copies of (2), hence is linearly compact. This refers to the finite-intersection property for closed affine submodules; it does not require a finite residue field or ordinary topological compactness.

Use the already established actual global translation action

\[
U_{1+t}=(1+t)^{L_0}\sum_{j\ge0}t^jL_1^{(j)}.
\tag{3}
\]

Every coefficient of a fixed output weight uses only finitely many input weights. On \(\mu_P\), \(P=3^r\), a fixed output killed by \(3^e\) receives only the finitely many terms with \(j<eP\). Thus the restriction and its character-zero Reynolds operator \(\Pi_P\) are continuous on (2), even when the torsion exponents grow with conformal weight. The actual global \(I\)-current algebra is normalized by (3), as proved in the preceding note.

Let \(\mathscr S_N\) be the affine space of ordinary global Ward-invariant lifts

\[
s=v_\nu-h,\qquad h\in\widehat H_I[Q]/Q^{N+1}.
\tag{4}
\]

It is closed. Indeed, after fixing an output weight and a sewing coefficient, each Ward equation is the transpose of an actual residue operator on a discrete finite state input, so it is a finite continuous linear equation. The prescribed quotient is already fixed in (4).

Suppose \(\mathscr S_N\ne\varnothing\). For each \(r\), the subset fixed by \(\mu_{3^r}\) is a closed affine subspace and is nonempty: apply \(\Pi_{3^r}\) to any element of \(\mathscr S_N\). These subsets are nested because \(\mu_{3^r}\subseteq\mu_{3^{r+1}}\). Linear compactness therefore gives

\[
\boxed{
\mathscr S_N\ne\varnothing
\quad\Longrightarrow\quad
\mathscr S_N\cap\bigcap_{r\ge1}\operatorname{Fix}(\mu_{3^r})
\ne\varnothing.
}
\tag{5}
\]

Fixing every \(\mu_{3^r}\) is exactly fixing all formal translation distributions. To see the nontrivial implication, fix an output annihilated by \(3^e\) and a parameter order \(k\). For sufficiently large \(r\),

\[
(1+t)^{3^r}-1\in t^{k+1}(S/3^eS)[[t]],
\tag{6}
\]

since each of its first \(k\) binomial coefficients is divisible by \(3^e\). Invariance modulo this relation then implies invariance through parameter degree \(k\). Taking every \(k\) proves the assertion. All operations are coefficientwise; no evaluation of \(e^{L_1}\) at one is used.

The same argument applies to a given formal sewing solution by taking the product over its sewing coefficients. It does not claim that unrelated solutions at separate sewing cutoffs already form a compatible solution. No successor-horizontal equation is added.

## The exact distribution equation

Write a positive completed correction as \(h=(h_b)_{b>0}\). At conformal output weight \(b\), (3) gives

\[
(U_{1+t}h)_b
=(1+t)^b\sum_{j\ge0}t^jL_1^{(j)}h_{b+j}.
\tag{7}
\]

Consequently full translation invariance is equivalent to

\[
\boxed{
L_1^{(m-b)}h_m=c(m,b)h_b
\quad(m\ge b\ge1),\qquad
c(m,b)=(-1)^{m-b}\binom{m-1}{b-1}.
}
\tag{8}
\]

This follows by multiplying (7) by \((1+t)^{-b}\) and comparing coefficients. It retains every divided distribution, not merely \((L_0+L_1)h=0\).

For \(P=3^r\) and \(1\le b\le P\),

\[
c(P,b)\equiv1\pmod3.
\tag{9}
\]

Indeed, all base-three digits of \(P-1\) are two, and the binomial coefficient \(\binom{P-1}{b-1}\) is congruent to \((-1)^{b-1}\). Since \(P\) is odd, the sign in (8) cancels it. In particular \(c(P,b)\) is a unit of \(S\), including when \(H_{I,b}\) has higher torsion.

## An actual inverse limit

Put \(P_r=3^r\). For \(s\ge r\), define the actual graded map

\[
\phi_{s,r}:H_{I,P_s}\longrightarrow H_{I,P_r},
\qquad
\phi_{s,r}=c(P_s,P_r)^{-1}L_1^{(P_s-P_r)}.
\tag{10}
\]

The divided-power law and the integer identity

\[
c(P,b)\binom{P-b}{m-b}=c(P,m)c(m,b)
\quad(P\ge m\ge b)
\tag{11}
\]

prove that these maps compose. They also give the topological isomorphism

\[
\boxed{
(\widehat H_I)^{\widehat{\mathbb G}_m}
\simeq\varprojlim_r(H_{I,P_r},\phi_{r+1,r}).
}
\tag{12}
\]

Here the formal multiplicative group denotes precisely the Tate translation action (3). The forward map takes the components \(h_{P_r}\). Conversely, given a compatible tower \((x_r)\), set

\[
\boxed{
h_b=c(P_r,b)^{-1}L_1^{(P_r-b)}x_r
\qquad(P_r\ge b).
}
\tag{13}
\]

Identity (11) makes this independent of \(r\) and proves all of (8). Each component in (13) is a finite actual coordinate operation. Thus (12) classifies the entire completed invariant module without an uncontrolled change of basis.

The identical statement holds for \(K=\nu I/A\). Since \(3K=0\), every unit in (9) acts as one there, and its transition map is simply

\[
K_{3P}\longrightarrow K_P,
\qquad L_1^{(2P)}.
\tag{14}
\]

For each fixed \(r\), the descending images

\[
Z_r=\bigcap_{s\ge r}\operatorname{im}\phi_{s,r}
\subseteq H_{I,P_r}
\tag{15}
\]

stabilize because the target has finite length. The projection of (12) to grade \(P_r\) is exactly \(Z_r\): the stabilized image system has surjective transition maps and the same inverse limit. Hence the admissible truncation through any \(B\le P_r\) consists exactly of the vectors reconstructed from \(Z_r\) by (13). There is no asserted uniform bound on the stabilization index.

A nonzero invariant has infinite conformal support. More strongly, once one of its components is nonzero, all sufficiently large components at weights \(3^r\) are nonzero by (13).

## The conformal line is attained

The actual conformal-line calculation gives

\[
H_{I,2}=K_2=\nu S\omega/S\omega,
\qquad B(\omega,\omega)=\kappa.
\tag{16}
\]

The pure translation descendant does not generate the needed stable image. It satisfies

\[
L_1^{(P-2)}T^{(P-2)}\omega
=\binom{P+1}{3}\omega,
\qquad
v_3\!\binom{3^r+1}{3}=r-1.
\tag{17}
\]

Thus this particular lift is zero on \(K_2\) for \(r\ge2\). The supplied negative coordinate hull contains more states, and they repair the loss.

Because two is invertible, the integral negative coordinate flow

\[
g_s(z)=z(1+2sz^{-2})^{1/2}
\tag{18}
\]

has actual action \(\exp(-sL_{-2})\). Its coefficients therefore supply

\[
w_m=\frac{L_{-2}^{m}\mathbf1}{m!}\in A_{2m}
\qquad(m\ge1).
\tag{19}
\]

This integrality is a consequence of the full negative coordinate action, even when \(m!\) is not a unit. Since ordinary translation acts by zero on \(A/I\),

\[
x_P=Tw_m\in I_P,
\qquad P=3^r,\quad m=(P-1)/2.
\tag{20}
\]

These are the required actual states. Their lowering coefficient is

\[
\boxed{
L_1^{(P-2)}x_P
=2^{m-1}(m+1)^2\omega.
}
\tag{21}
\]

For completeness, put \(F_m=L_{2m}L_{-2}^m\mathbf1\). The Virasoro commutator gives

\[
F_1=\kappa\mathbf1,
\qquad F_m=(2m+2)F_{m-1},
\qquad F_m=\kappa2^{m-2}(m+1)!\mathbf1.
\tag{22}
\]

In the commutator expansion, every term with a left factor \(L_{-2}\) has a negative-weight intermediate output and is zero. Since \(T^{(P-2)}\omega=L_{-P}\mathbf1\), adjointness gives

\[
\begin{aligned}
B(\omega,L_1^{(P-2)}Tw_m)
&=B(L_{-P}\mathbf1,Tw_m)\\
&=(P+1)B(L_{-(P-1)}\mathbf1,w_m)\\
&=\kappa2^{m-1}(m+1)^2.
\end{aligned}
\tag{23}
\]

The assumption \(V_2=F\omega\) now proves (21). Its scalar is a unit above three, since \(m+1=(P+1)/2\).

Multiplication by \(\nu\) in (20) provides elements of \(K_P\) mapping onto all of \(K_2\) under (13), at every \(P=3^r\). Each prescribed element of \(K_2\) therefore extends to a compatible tower by the finite-intersection argument, or equivalently the stable-image theorem. Thus

\[
\boxed{
(\widehat K)^{\widehat{\mathbb G}_m}
\longrightarrow K_2=H_{I,2}
\quad\text{is surjective}.
}
\tag{24}
\]

This is a positive existence theorem for actual completed translation invariants. In particular, any prescribed conformal weight-two value, including \(\nu\omega/2+A_2\), has such an extension. The chosen representatives \(x_P\) need not themselves be compatible; compactness supplies a compatible tower with the prescribed low component. The theorem does not assert that this extension solves the global Ward equations or preserves the finite stress repair when higher components are added.

## A finite pairing is a direct-limit class

Use the actual linking dual

\[
W_\nu=U/(A+C),\qquad C=L\cap\nu^{-1}U,
\qquad W_{\nu,b}^{\vee}=H_{I,b}.
\tag{25}
\]

The transpose of (10) is

\[
\psi_{s,r}:W_{\nu,P_r}\longrightarrow W_{\nu,P_s},
\qquad
\psi_{s,r}=c(P_s,P_r)^{-1}T^{(P_s-P_r)}.
\tag{26}
\]

For an actual finite positive state carrier \(y=\sum_{1\le b\le B}y_b\), define, for \(P=3^r\ge B\),

\[
\boxed{
\Xi_P(y)=\sum_{1\le b\le B}
c(P,b)^{-1}T^{(P-b)}y_b\in W_{\nu,P}.
}
\tag{27}
\]

Identity (11) gives \(\psi_{s,r}\Xi_{P_r}(y)=\Xi_{P_s}(y)\). For every completed translation invariant,

\[
\langle y,h\rangle=\langle\Xi_P(y),h_P\rangle.
\tag{28}
\]

Equivalently, the direct limit of (26) is the positive state carrier modulo all actual divided translation relations

\[
T^{(j)}y_b-(-1)^j\binom{b+j-1}{j}y_b.
\tag{29}
\]

Every finite set of grades moves into one grade \(P\) by (27), and (11) proves that the relations give exactly this direct limit. The injective cogenerator \(F/S\) over the DVR separates its nonzero elements. Hence

\[
\boxed{
\langle y,h\rangle=0\text{ for every }h\in
(\widehat H_I)^{\widehat{\mathbb G}_m}
\iff
\Xi_{3^s}(y)=0\text{ for some }3^s\ge B.
}
\tag{30}
\]

The right-hand side is equality in the actual quotient \(W_{\nu,3^s}\). It is an exact eventual-vanishing criterion, not an assumption that high conformal weight is negligible.

There is a concrete surviving class in this direct limit. For \(y=\omega/\kappa\in W_{\nu,2}\), equations (20)–(23) give

\[
\Xi_P(y)=\frac{c(P,2)^{-1}}{\kappa}L_{-P}\mathbf1,
\qquad
\langle\Xi_P(y),\nu x_P\rangle
=\nu c(P,2)^{-1}2^{m-1}(m+1)^2\pmod S.
\tag{30a}
\]

The last factor is a unit. Since \(3y=0\), every transported class, and its class in the direct limit, has exact annihilator \(3S\). Thus the complete divided-translation quotient retains the entire conformal-line linking value.

For the selected endpoints \(\overline{\widetilde S_n}\) and \(\overline{\widetilde G_n^+}\), with their weight bounds \(4n\) and \(2n-1\), a normalized global Ward lift would satisfy, at every \(P=3^r\ge4n\),

\[
\boxed{
\left\langle\Xi_P(\overline{\widetilde S_n}),h_{n,P}\right\rangle
-\left\langle\Xi_P(\overline{\widetilde G_n^+}),h_{0,P}\right\rangle
=-\nu d_n\pmod S.
}
\tag{31}
\]

Here \(h_{q,P}\) is the conformal weight-\(P\) part of sewing coefficient \(h_q\). Both belong to the stable image (15). Eventual vanishing of both transported endpoints would annihilate the left side for every normalized correction; with existence of a Ward lift, this would force the desired selected scalar to vanish. Conversely, (30) characterizes cancellation on all translation-invariant corrections. The global Ward equations may impose additional relations between the two towers, so this converse is not a characterization of cancellation on the smaller Ward solution space.

There is already an actual nonzero endpoint test. For the first stress current, write \(y=\omega/\kappa\in W_{\nu,2}\). Its positive endpoint is

\[
G_2^+=2y-Ty.
\tag{32}
\]

Translation invariance implies \(\langle Ty,h\rangle=-2\langle y,h\rangle\), so

\[
\boxed{\langle G_2^+,h\rangle=4\langle y,h_2\rangle.}
\tag{33}
\]

By (24), this functional on actual translation invariants already attains every value in \(\nu S/S\). Thus the full-distribution normalization does not annihilate this finite nonvacuum endpoint. This test concerns the actual stress current and makes no claim that the critical selected endpoint for general \(n\) has been evaluated.

## Remaining global equation

The completed tails are now classified, and their ability to carry the full conformal-line correction is established using actual integral coordinate states. Ordinary global Ward existence is equivalent to existence inside the normalized inverse-limit space (12), but the latter still has to satisfy the current equations. The selected pairing has been transported without loss to (31); its cancellation requires an additional statement about these actual direct-limit endpoint classes or the Ward-compatible towers. No successor horizontality, finite-support replacement, or vanishing of the full connecting class \(\beta_I\) has been imposed or proved.

The subsequent [global Ward translation relation](global-ward-translation-relation.md) gives an exact finite-certificate criterion for completed Ward solvability and transports the first stress equation. It uses the full current/input relation map: translation normalizes the current family, but an individual current need not preserve the translation relations, so no individual current action on the quotient is assumed.

The [ternary stress tail repair](ternary-stress-tail-repair.md) now constructs a translation-invariant \(h(Q)=Q^2k\), with \(h_0=h_1=0\), solving only the specified first selected stress line modulo \(Q^3\). Actual pairings prove that \(S_2,S_3\) and the divided-square \(w_2\) smoothing endpoint persist in the full translation quotient. The separate [nodal normalizer](ternary-nodal-normalizer.md) proves \(X^3-X=3Z\) on nodal Ward coinvariants and supplies no additional Ward eigencondition.
