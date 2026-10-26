# Charged average state return

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was reread in full for this continuation. The genuine magnetic reflection permits a complete state-level comparison of the two original neutral grades. After a charge average, the shifted return moves to the same physical grade as the first return, and the VOA commutator fuses both into explicit actual states. All reversed rank-one terms cancel in the odd cyclic charge average.

The resulting formula retains the full selected defect, the original top coevaluation and interchange, the physical reflection, and every nonvacuum singular return. It does not prove the needed arithmetic cancellation. Its state-integrality application uses an actual full magnetic model; this stronger premise is distinct from the three-sector map construction sufficient for the original selected traces.

## Common actual extension

Put

\[
h=nm,\qquad N=2h,\qquad
A=\bigoplus_{c\in\mathbb Z/m}U_{c,0},\qquad
\mathcal T=A\otimes A.
\tag{1}
\]

Let \(g\) act on \(U_{c,0}\) by \(\zeta_m^c\), and let \(\sigma\) be the actual involution from [the reflection lift](charged-reflection-lift.md). Thus

\[
\sigma|_U=r_0,\qquad \sigma g\sigma=g^{-1},\qquad
r=1\otimes\sigma\quad\text{on }\mathcal T.
\tag{2}
\]

The original charged sectors and base are

\[
B=U\otimes U,\qquad
\mathcal M=U_{1,0}\otimes U_{-1,0},\qquad
\overline{\mathcal M}=U_{-1,0}\otimes U_{1,0}.
\tag{3}
\]

Their actual mode contractions can be computed inside \(\mathcal T\). To justify this identification, restrict both the original endpoint and \(\mathcal T\) to the cyclic magnetic line \(\bigoplus_cU_{c,0}\otimes U_{-c,0}\). Their products have the same one-dimensional intertwining spaces. The ratios of their actual products form a normalized symmetric cyclic two-cocycle, so the same cyclic splitting used in the reflection-lift construction gives a sectorwise scalar isomorphism fixing \(B\). It preserves the normalized invariant form. The original interchange \(J\) acts within each selected sector and is unchanged by its scalar identification. Thus the contracted quantities below are the original ones, rather than new choices of extension multiplication.

Choose actual invariant-form dual bases

\[
x_I\in\mathcal M_N,
\qquad y^I\in\overline{\mathcal M}_N,
\qquad B(x_I,y^J)=\delta_{IJ},
\qquad z_I=Jx_I.
\tag{4}
\]

All these states are primary of even weight \(N\), so their invariant and top OPE pairings agree. In particular,

\[
\sum_I B(z_I,y^I)=\operatorname{Tr}_{\mathcal M_N}J=D,
\qquad D=\dim V_n.
\tag{5}
\]

## Replacing the trace selector by automorphisms

Let

\[
e_c=\frac1m\sum_{j=0}^{m-1}\zeta_m^{-cj}g^j,
\qquad
R_j=g^j\otimes\sigma,
\qquad
\mathscr D=e_0\otimes\sigma=\frac1m\sum_jR_j.
\tag{6}
\]

Every \(R_j\) is an actual automorphism of \(\mathcal T\). If \(Q\) is a degree-zero operator preserving both magnetic charges, then

\[
\boxed{
\operatorname{Tr}_{\mathcal T_s}(\mathscr DQ)
=\operatorname{Tr}_{B_s}(rQ).}
\tag{7}
\]

The first charge is selected to be zero by \(e_0\). Reflection sends the second charge \(b\) to \(-b\), so its trace has only \(b=0\), since \(m\) is odd. This is a trace identity; it does not assert equality of the two projection operators on every charged sector.

Set

\[
X_I=(z_I)_{2N-1},\qquad Y_I=(y^I)_{-1}.
\tag{8}
\]

These lower and raise the physical weight by \(N\). Their two products preserve both charges. Therefore the original [charged comparison](charged-sewing-reduction.md) becomes

\[
\begin{aligned}
F_0/m&=\sum_I\operatorname{Tr}_{\mathcal T_N}(\mathscr D X_IY_I),\\
G_{\mathrm{sh}}/m&=\sum_I\operatorname{Tr}_{\mathcal T_{2N}}(\mathscr D Y_IX_I).
\end{aligned}
\tag{9}
\]

Finite-dimensional cyclicity moves the second line to physical grade \(N\), giving the exact complete identity

\[
\frac{E_0}{m}
=\frac1m\sum_{j,I}
\operatorname{Tr}_{\mathcal T_N}([R_j,X_I]Y_I).
\tag{10}
\]

The old selector does not intertwine charged fields. Formula (10) resolves it into genuine automorphisms, so its commutator can now be computed on actual states.

## Actual fused states

The charge of \(z_I\) is \((1,-1)\), so

\[
R_j^{-1}z_I=\zeta_m^{-j}rz_I,
\qquad
[R_j,X_I]
=R_j\bigl(z_I-\zeta_m^{-j}rz_I\bigr)_{2N-1}.
\tag{11}
\]

Define the two finite actual states

\[
\boxed{
\begin{aligned}
Z_0&=\sum_{I,\ell=0}^{2N-1}
\binom{2N-1}{\ell}(z_I)_\ell y^I,\\
Z_2&=\sum_{I,\ell=0}^{2N-1}
\binom{2N-1}{\ell}(rz_I)_\ell y^I.
\end{aligned}}
\tag{12}
\]

They have charges \((0,0)\) and \((0,2)\), respectively. Their summands have weights \(2N-\ell-1\), and zero modes of these finite inhomogeneous states are taken componentwise. The actual mode commutator is

\[
[a_{2N-1},(y^I)_{-1}]
=\sum_{\ell=0}^{2N-1}
\binom{2N-1}{\ell}o(a_\ell y^I)
\tag{13}
\]

for either charged top state \(a=z_I\) or \(rz_I\).

The reversed ordering in (13) has rank at most one on \(\mathcal T_N\): the mode \(a_{2N-1}\) lands in the vacuum, and \((y^I)_{-1}\) creates \(y^I\). Its trace after \(R_j\) is

\[
B(a,R_jy^I).
\tag{14}
\]

For \(a=z_I\), this is zero by the second charge, because \(R_jy^I\) has charge \((-1,-1)\). For the second state in (11), it contributes

\[
-\zeta_m^{-j}B(rz_I,R_jy^I)
=-\zeta_m^{-2j}B(z_I,y^I).
\tag{15}
\]

The exact cyclic sum satisfies

\[
\boxed{\frac1m\sum_{j=0}^{m-1}\zeta_m^{-2j}=0.}
\tag{16}
\]

Thus **all** the reversed rank-one terms vanish in the actual charge average. Neither a positive pairing nor an integral orthogonal projector is used.

Equations (10)–(16) prove the full state comparison

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}_{\mathcal T_N}
\left((e_0\otimes\sigma)o(Z_0)
-(e_1\otimes\sigma)o(Z_2)\right).}
\tag{17}
\]

There is no omitted complementary coevaluation or regular charged return in this equality. They are all inside the literal mode products in (12).

## Exact charge support at one physical grade

The first term of (17) is supported on \(B_N\). In the second term, \(e_1\) selects first charge \(+1\). The state \(Z_2\) increases second charge by two, after which \(\sigma\) reverses it. A diagonal trace therefore requires \(b=-(b+2)\), or \(b=-1\). At total weight \(N=2h\), the two selected nonzero sectors are both at their lowest weights. Consequently

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}_{B_N}(r\,o(Z_0))
-\operatorname{Tr}_{\mathcal M_N}(r\,o(Z_2)).}
\tag{18}
\]

In the second expression, \(o(Z_2)\) maps
\(P^+_h\otimes P^-_h\) to \(P^+_h\otimes P^+_h\), and the final reflection returns it to the original top. It is not an ordinary neutral zero mode on that module, and its actual same-charge action remains part of the formula.

The vacuum and nonvacuum split is exact:

\[
Z_0=D\mathbf1+Z_0^+,
\qquad Z_2=Z_2^+.
\tag{19}
\]

The first equality follows from (5). The second state has no vacuum component because its charge is nonzero. More precisely its second factor has weight at least \(h\), so the sum defining \(Z_2\) can be cut off at \(\ell=3h-1\). Hence

\[
\boxed{
\frac{E_0}{m}
=D\operatorname{Tr}_{B_N}r
+\operatorname{Tr}_{B_N}(r\,o(Z_0^+))
-\operatorname{Tr}_{\mathcal M_N}(r\,o(Z_2^+)).}
\tag{20}
\]

This is a literal comparison between neutral and same-charge fused states at the **same physical grade**. It does not identify their two traces or erase the stress-square contribution contained among the positive states.

## Conductor and selected scope

For a fixed \(m\), let \(M\subset A\) be a full actual vertex model stable under the charge action and \(\sigma\), with integral normalized form. Let \(L_+=M\cap P^+_h\), \(L_-=\sigma L_+\), and retain the charged-top conductor \(\delta_{\mathrm{top}}\) from [positive-level reciprocity](charged-positive-level-reciprocity.md#one-top-conductor-for-every-grade).

Choose a basis \(u_i\) of \(L_+\) and its actual dual \(v^i\), so that \(\pi^{\delta_{\mathrm{top}}}v^i\in L_-\). One possible original tensor-top basis and dual are

\[
x_{ij}=u_i\otimes\sigma u_j,
\qquad y^{ij}=v^i\otimes\sigma v^j.
\tag{21}
\]

Both \(Jx_{ij}\) and \(rJx_{ij}\) are integral in the tensor model, while the dual vector has cost at most \(2\delta_{\mathrm{top}}\). Therefore the literal states satisfy

\[
\boxed{
\pi^{2\delta_{\mathrm{top}}}Z_0,
\quad\pi^{2\delta_{\mathrm{top}}}Z_2
\in M\otimes_R M.}
\tag{22}
\]

The charge averages are integral at two and three because \(m\) is a unit. Thus (17)–(20) can be used at that same conductor, without an additional base Gram or coordinate cost.

This state-level statement uses the full actual model. The weaker three-sector package controls selected compositions in the original kernels but does not automatically make every state action in (12) integral on all of \(\mathcal T_N\). The [selected single-block alternative](charged-single-grade-return.md#selected-two-block-alternative) provides a different restricted operator when only the literal three-sector maps are known. Likewise a bound for neutral composed return maps alone is weaker than full map integrality. These premises must not be exchanged when comparing the resulting residues.

The new exact cancellation is (16), and the new complete comparison is (18). The remaining arithmetic question is the difference of the two actual positive-state traces in (20), together with the retained vacuum coefficient and the chosen conductor. No integral higher sewing premise, auxiliary divisibility theorem, or vanishing of a nonvacuum state has been inferred.
