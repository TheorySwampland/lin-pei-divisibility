# The natural current norm and its retained creator edge

Research date: 2026-10-28. This note continues the existing derived undoubled \(C_2\) cap. Its next norm equation is controlled by a specific two-cycle: the norm of an actual integral filling of the original symmetric-dual vacuum-right cycle. The endpoint-moving collision contributes zero to that norm by the literal identity \(N(\tau-1)=0\). This supplies an exact secondary obstruction and a sufficient source condition, without dividing an antisymmetric doubled filling by two.

A separate original creator-kernel edge supplies a concrete detector that every higher comparison must retain. Its physical exterior polarization has a nonzero split tensor-vacuum Tate class even though its complete weight-two OPE endpoint vanishes. Resolving the natural-current \(H_1\) and norm equations cannot erase this augmented class; a relative quadratic comparison must carry it in an additional marked edge cell.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the twelfth batch. The [derived undoubled cap](undoubled-creator-comparison.md) and [full contact transgression](exterior-contact-transgression.md) are accepted inputs. No preceding proof is reaudited. The original duals, physical antisymmetric pairing factor two, both endpoint contacts, repeated-label lower path and original tensor vacuum remain fixed. These are self-contained author derivations awaiting review.

## The fixed finite source

Let \(R\) be the dyadic DVR, \(S\) the conformal integral seed, \(\mathcal T=S\otimes S\), and
\[
C_\bullet=C_\bullet^{\mathrm{sp}}(\mathcal T;\mathcal T^\vee,\mathcal T).
\]
Write \(\tau\) for the actual tensor flip, \(\delta=\tau-1\), and \(N=1+\tau\). The full differential includes the diagonal-pole collision and all four endpoint residues, with the original divided Hasse relations.

The actual creator is
\[
\mathsf H(\Phi\otimes X)
=[X;-1;\Phi;\mathbf1_{\mathcal T}],
\qquad
d\mathsf H(p)=p-\epsilon(p)c_0.
\tag{1}
\]
The original evaluation \(\epsilon:C_\bullet\to R[0]\) and tensor-vacuum section split integrally. They are flip-equivariant and have zero positive-degree component.

For a finite original exterior operator \(L\), the accepted derived lift is
\[
z_L=(p_L)_{(0,0)}+(J_L)_{(1,1)}
=\operatorname{Tr}(L)c_0+D\mathsf H(p_L),
\tag{2}
\]
where \(p_L\) is an ordered integral original-dual lift,
\(J_L=-\delta\mathsf H(p_L)\), and \(D=d+(-1)^q\delta^p\) in total degree \(q-p\). The group differential is \(\delta\) for even \(p\) and \(N\) for odd \(p\). Rational averaging of (2) is the original physical half-cap
\[
c_L^{\mathrm{phys}}
=\frac12\sum_\alpha j^\vee(\epsilon^\alpha)\otimes j(Le_\alpha).
\tag{3}
\]
The factor \(1/2\) in (3) is inherited from the original tensor pairing. It is not absorbed into a new evaluator.

## The next norm equation has an actual source

Let \(q\) be a current in the negative flip module with its natural ordered-dual current lift \(I_s(q)\). Its complete corrected current cycle is
\[
Z_s(q)=I_s(q)-\mathsf H(dI_s(q)).
\tag{4}
\]
This expression retains the original dual-extension contact in \(dI_s(q)\); it does not project the current to its finite endpoint matrix.

For the actual original contact transfers, the accepted two-current formula has
\[
\boxed{
\delta Z_s(q)=d(\delta\mathcal B_s(q))+\mathfrak V_s(q),
\qquad N\mathfrak V_s(q)=0.}
\tag{5}
\]
Here \(\mathcal B_s(q)\) is the prescribed endpoint-moving two-current chain, and \(\mathfrak V_s(q)\) is the full finite symmetric-dual vacuum-right one-cycle. Both are original chiral chains, not chosen homology representatives.

Suppose a genuine integral two-current chain \(F\) is supplied with
\[
dF=\mathfrak V_s(q).
\tag{6}
\]
Then the next \((1,2)\) component of the natural current comparison is explicitly
\[
\boxed{X_s(q)=\delta\mathcal B_s(q)+F,\qquad
dX_s(q)=\delta Z_s(q).}
\tag{7}
\]
Its norm is exactly
\[
\boxed{NX_s(q)=NF,\qquad d(NF)=0.}
\tag{8}
\]
Thus no endpoint-moving term has been omitted in passing to the norm: it cancels by \(N\delta=0\) before homology.

The next \((2,3)\) component \(Y_s(q)\) must satisfy
\[
\boxed{dY_s(q)=-NF.}
\tag{9}
\]
If the supplied filling is already norm zero, equations (7)–(8) close this part of the equivariant comparison with no further component. This is a sufficient actual source condition. Replacing \(F\) by \(F-\tau F\) fills \(2\mathfrak V_s(q)\), so it does not produce (6) without an integral division theorem.

For fixed \(\mathfrak V_s(q)\), changing \(F\) by a genuine two-cycle \(K\) changes the norm class by \(N[K]\). The exact secondary obstruction to choosing (6) so that (9) is soluble is therefore
\[
\boxed{
\mathfrak n(q)=
[NF]\ \in\
H_2(C_\bullet)^\tau/NH_2(C_\bullet).}
\tag{10}
\]
The representative is the norm of the actual filling. Vanishing of (10) permits subtracting an original two-cycle from \(F\) and then choosing an integral three-current primitive of its norm. A change of the prescribed endpoint-moving comparison also carries its actual higher collision chain; it is not covered by replacing (10) with a freely chosen scalar.

The companion [secondary contact](current-norm-secondary-contact.md) records the exact choices, actual \(d_2/d_3\) replacements and the doubled-source normalization. No integral filling in (6), and no vanishing of (10), is assumed here.

## The two original vacuum-right targets remain present

For the first collision transfer, write \(a\in S_h\), \(b\in S_k\), \(h+k=n\), \(\varphi\in S_n^\vee\), and use original dual bases \(e_i,\eta_i\) of \(S_k\). With
\[
\beta=\Delta b,\qquad
X_i=j(a_{-1}e_i\wedge\mathbf1),\qquad
S_i=\varphi\otimes\eta_i+\eta_i\otimes\varphi,
\]
the target in (6) is the specified finite cycle
\[
\begin{aligned}
\mathfrak V_{\mathcal O}={}&
\sum_i\sum_{r=1}^{n}
[X_i;r-1;S_i\beta_{-r-1};\mathbf1_{\mathcal T}]\\
&+\sum_i\sum_{r=0}^{k-1}
[\beta;r;S_i(X_i)_{-r-2};\mathbf1_{\mathcal T}].
\end{aligned}
\tag{11}
\]
Its two families come from the full dual endpoint residues. Their grade bounds do not discard the original off-critical paths.

The source that produces (11) retains separately
\[
\begin{aligned}
\mathcal O={}&
\sum_i(\varphi\wedge\eta_i)\otimes
(b_{-1}a_{-1}e_i\wedge\mathbf1)\\
&-\sum_i((\varphi b_{-1})\wedge\eta_i)\otimes
(a_{-1}e_i\wedge\mathbf1).
\end{aligned}
\tag{12}
\]
The invariant-current two-current relation also retains the exchange state \(b\otimes a+a\otimes b\) and every endpoint family. None is removed in (5)–(10).

For the repeated-label transfer, let \(A=a_m:S_q\to S_p\), \(p>q\), let \(\chi=\varphi A\), and put \(x=v_1\wedge v_2\). Its current extension retains
\[
\mathcal K_{\mathrm{merge}}
=(\varphi\wedge\varphi A^2)\otimes x,\qquad
\theta_s=-\chi\otimes\chi.
\tag{13}
\]
The target in (6) is the explicit finite endpoint-moving cycle with symmetric dual \(\varphi\otimes\chi+\chi\otimes\varphi\). Its current boundary still contains
\[
S_{2q-p}\xrightarrow{A}S_q\xrightarrow{A}S_p,
\tag{14}
\]
and further current transport retains \(\varphi A^2B\). Formulas (7)–(10) apply to this actual source as well. A finite matrix square set to zero is not an admissible replacement of (14).

## A creator-kernel edge is a concrete detector

The complementary [creator-kernel calculation](creator-conductor-quadratic-defect.md) supplies the complete physical OPE adjoint
\[
\Phi:\operatorname{End}_R(P)\longrightarrow S_2^\#,\qquad
B(\Phi X,a)=\operatorname{Tr}_P(Xo(a)),\qquad P=S_n.
\tag{15}
\]
All endpoints use original critical duals. On the residual odd-\(n\), \(D\equiv2\pmod4\) branch, take the supplied primitive actual kernel element
\[
Y\in\ker\Phi\subset\operatorname{End}_R(P).
\tag{16}
\]
The conformal test in (15) gives \(n\operatorname{Tr}Y=0\), hence \(\operatorname{Tr}Y=0\). Its literal original creator is
\[
h_Y=\sum_{i,j}Y_{ij}[u_i;-1;\varphi_j;\mathbf1],
\qquad dh_Y=Y.
\tag{17}
\]
The endpoint is not a formal matrix substitution: every summand is the original creation mode with the original dual.

Primitivity of \(Y\) supplies an actual matrix-unit creator endpoint \(X\) with \(\operatorname{Tr}(XY)\in R^\times\). Retain the complete original rows \(R_X=X-\operatorname{Tr}(X)P_0\) and \(R_Y=Y\), including their shared vacuum. On the original exterior module of \(S_0\oplus P\), define the full polarized operator
\[
L_{X,Y}=\mathfrak X(R_X,R_Y)
=
\begin{cases}
\mathfrak X(X,Y),&\Lambda^2P,\\
-\operatorname{Tr}(X)Y,&S_0\wedge P,
\end{cases}
\tag{18}
\]
Here \(\mathfrak X(A,B)(u\wedge v)=Au\wedge Bv+Bu\wedge Av\). The vacuum-critical block in (18) has trace zero but remains part of the actual cap.
Its exact trace is
\[
\boxed{
\operatorname{Tr}L_{X,Y}
=\operatorname{Tr}X\,\operatorname{Tr}Y-\operatorname{Tr}(XY)
=-\operatorname{Tr}(XY)\in R^\times.}
\tag{19}
\]
The physical cap of (18) is therefore an actual original-dual polarization with a nonzero split vacuum Tate class.

Indeed its derived lift (2) satisfies
\[
\boxed{
[z_{L_{X,Y}}]
=-\operatorname{Tr}(XY)[c_0]
\ne0
\quad\text{in the split }R/2R\text{ summand}.}
\tag{20}
\]
This uses the actual augmentation and vacuum section of the full tensor sphere source. Every higher-current component in (7)–(9) has zero augmentation, so those corrections cannot erase (20).

The enlarged physical quadratic comparison uses
\[
\Delta(X)=\frac{e_2(X)}2-\frac n2B(\Phi X,\Phi X)\pmod R.
\]
Its polarization on the actual edge \((X,h_Y)\) is
\[
\boxed{
\Delta(X+Y)-\Delta(X)-\Delta(Y)
=-\frac{\operatorname{Tr}(XY)}2\pmod R.}
\tag{21}
\]
Equations (19)–(21) identify the exact original physical half-unit that a comparison through the OPE conductor must retain. Setting \(\Phi Y=0\) in a degree-zero quotient does not remove the mixed creator edge.

This is not a prohibition on all derived quadratic comparisons. It rules out a compression that contracts this kernel edge and its polarization while preserving the original tensor-vacuum augmentation. A viable relative quadratic target must retain an additional marked edge or secondary cell with the value (21). The separate derived-quadratic branch studies such cells; their existence and physical comparison are not obtained merely by filling (6).

## The complete polarized creator correction keeps its return block

The kernel-edge detector can also be stated using the entire polarized current correction. For the actual creator chains \(h_X,h_Y\), the return operators on \(S_0\wedge P\) are \(T_X=-X\) and \(T_Y=-Y\). Polarizing the full quadratic correction, with every label retained, gives
\[
\boxed{
\mathcal P_{X,Y}
=T_XT_Y+T_YT_X-\mathfrak X(R_X,R_Y)
=
\begin{cases}
-\mathfrak X(X,Y),&\Lambda^2P,\\
XY+YX+\operatorname{Tr}(X)Y,&S_0\wedge P.
\end{cases}}
\tag{22}
\]
The second line is the original complete paired return, including its vacuum-critical block. It has not been removed because twice its trace is even. Instead the full trace is computed exactly:
\[
\operatorname{Tr}\mathcal P_{X,Y}=3\operatorname{Tr}(XY).
\tag{23}
\]
Thus the original complete correction also has a nonzero split Tate vacuum class. Its physical half-value agrees modulo \(R\) with (21); the actual return block remains present as a source.

## A norm-zero comparison for the complete weight-two reduction

The [literal current reduction](holomorphic-current-homotopy.md) supplies an actual stronger specialization for
\[
a\in S_2,\qquad k=n-2>0.
\]
There is no assumption that \(S_1=0\). Put \(w_i=a_{-1}e_i\) and retain both original dual coefficients
\[
\ell=\varphi b_{-2}\in S_1^\vee,\qquad
c=\varphi(T^{[2]}b).
\]
The second family of (11) is zero as an original dual precomposition: \((X_i)_{-r-2}\) raises one tensor factor by \(n+r+1\), above either retained dual grade. The first family retains its complete \(r=1,2\) part:
\[
\boxed{
\mathfrak V_{\mathcal O}
=(1-\tau)(A_1+B_1)
+c(1-\tau)\left(Q_{\mathrm{cross}}+\Theta^L_{k,a}\right),}
\tag{24}
\]
where
\[
\begin{aligned}
A_1&=\sum_i[w_i^L;0;\ell\otimes\eta_i;\mathbf1_{\mathcal T}],\\
B_1&=\sum_i[w_i^L;0;\eta_i\otimes\ell;\mathbf1_{\mathcal T}],\\
Q_{\mathrm{cross}}
&=\sum_i[w_i^L;1;\varphi_0\otimes\eta_i;\mathbf1_{\mathcal T}],\\
\Theta^L_{k,a}
&=\sum_i[w_i^L;1;\eta_i\otimes\varphi_0;\mathbf1_{\mathcal T}].
\end{aligned}
\]
Here \(w_i^L=w_i\otimes\mathbf1\). Equation (24) is a factorwise full-mode support identity, not deletion by scalar trace.

The supplied \(r=1\) filling uses the following actual two-current cells, with \(a^L=a\otimes\mathbf1\), \(e_i^L=e_i\otimes\mathbf1\), and \(\omega^R=\mathbf1\otimes\omega\):
\[
\begin{aligned}
N_i&=\frac1{z_1-z_2}\,
a^L\otimes e_i^L\otimes(\ell\otimes\eta_i)\otimes\mathbf1_{\mathcal T},\\
E_i&=z_1\,\omega^R\otimes w_i^L
\otimes(\eta_i\otimes\ell)\otimes\mathbf1_{\mathcal T},\\
E_i'&=z_1\,\omega^R\otimes a^L
\otimes(\varphi_0\otimes\eta_i)\otimes\mathbf1_{\mathcal T}
\qquad(k=1).
\end{aligned}
\]
The full residue identities are
\[
dE_i=B_i,\qquad
dN_i=-A_i+\mathbf1_{k=1}\ell(e_i)C_i,\qquad
dE_i'=C_i,
\]
where \(A_i,B_i\) are the corresponding summands of \(A_1,B_1\) and \(C_i=[a^L;0;\varphi_0\otimes\eta_i;\mathbf1_{\mathcal T}]\). The passive Euler coefficient is exactly one, so no nonunit is divided. Thus the literal source
\[
P_1=\sum_i(E_i-N_i)
+\mathbf1_{k=1}\sum_i\ell(e_i)E_i'
\]
has \(dP_1=A_1+B_1\), and \((1-\tau)P_1\) has zero norm.

The \(r=2\) cross term also has an actual unpaired integral primitive:
\[
B_{\mathrm{cross}}
=\sum_i\frac{z_2}{z_1-z_2}\,
a^L\otimes e_i^L
\otimes(\varphi_0\otimes\eta_i)
\otimes\mathbf1_{\mathcal T},
\qquad
\boxed{dB_{\mathrm{cross}}=-Q_{\mathrm{cross}}.}
\tag{25}
\]
Both right vacuum families vanish by creation. The left \(a\) family raises the vacuum dual grade by at least two. The left \(e_i\) family raises it by at least \(k-1\); its possible degree-zero term at \(k=1\) is \(e_{i,0}\mathbf1=0\). Every endpoint family is therefore accounted for before taking the flip difference.

Combining (5), (24), and (25) gives the complete natural-current formula
\[
\boxed{
\begin{aligned}
\delta Z_s(\Gamma)
&=dX_{\mathrm{exp}}
+c(\iota_1-\iota_2)\Theta_{k,a},\\
X_{\mathrm{exp}}
&=\delta\!\left(\mathcal B_s-P_1+cB_{\mathrm{cross}}\right),
\qquad NX_{\mathrm{exp}}=0.
\end{aligned}}
\tag{26}
\]
Here \(\iota_1,\iota_2\) are the actual two factor inclusions, and
\[
\Theta_{k,a}
=\sum_i[a_{-1}e_i;1;\eta_i;\mathbf1]
\]
is the retained original single-factor vacuum-right period. The primitive in (26) retains the \(k=1\) endpoint correction, both original contact terms, and the symmetric-dual creator correction.

If an actual integral single-factor chain \(Y\) is supplied with \(dY=c\Theta_{k,a}\), then
\[
\boxed{
X_s=X_{\mathrm{exp}}+(\iota_1-\iota_2)Y,
\qquad
dX_s=\delta Z_s(\Gamma),\qquad
NX_s=0.}
\tag{27}
\]
Thus this complete weight-two source has no additional norm obstruction after its single-factor first filling. The natural current comparison closes with the \((0,1)\) and \((1,2)\) components, retaining the original \(J_{dq}\); no \((2,3)\) component is needed.

The companion [factor projection](flip-period-tensor-source.md) identifies the remaining single-factor condition with the original first-homology filling problem on this specified source. No general integral filling of \(c\Theta_{k,a}\) is supplied here. When \(c=0\), (26) itself is an actual integral norm-zero filling for every \(k>0\). Restricting to this annihilator is not a replacement for the full original coevaluation in the selected problem.

## An unconditional detector for the first two lifting equations

The child [secondary contact](current-norm-secondary-contact.md) constructs an actual generator-and-relation detector
\[
\boxed{
\mathfrak D(C)=
\frac{C_1\oplus C_2}
{\left\langle
(d_2b,-Nb),\ (0,d_3w):
b\in C_2,\ w\in C_3
\right\rangle}.}
\tag{28}
\]
Let \(\mu(v)=[(v,0)]\) and \(\lambda(z)=[(0,z)]\). For the fixed original cycle \(\mathfrak V\), the exact equivalence is
\[
\boxed{
\mu(\mathfrak V)=0
\quad\Longleftrightarrow\quad
\exists F\in C_2,\ G\in C_3:
\ dF=\mathfrak V,\quad NF=dG.}
\tag{29}
\]
The forward implication reads off the actual two-current and three-current relation witnesses in (28); the reverse implication inserts those same witnesses. Thus (28) retains both the first filling and its norm, without assuming that a filling already exists.

A specified finite residue diagram gives a finite certificate version of this detector. Nonvanishing in such a finite diagram is only an obstruction within that diagram unless the detecting functional extends through every full relation. No global finiteness of \(H_2\) or of the full higher-current relation module is inferred.

Formula (26) makes the complete explicit part of the weight-two reduction zero in (28) by actual witnesses. Formula (27) shows that its remaining norm comparison follows from the single-factor first filling. The general cycle (11) and repeated-label source (13) still require their complete detector.

## The vacuum coefficient has a strict relative quadratic target

For this target, use the available simultaneous refinement with \(B(S_h,S_h)\subset12R\) for \(h>0\) and the stated full positive-coordinate stability. Apply the preceding source constructions to that actual seed with its original literal duals; no ideal assertion for an arbitrary unrefined seed is needed. The [derived-quadratic construction](relative-quadratic-evaluator.md#an-actual-ideal-retaining-the-odd-vacuum) supplies the vacuum-preserving relative target using
\[
I_{\mathrm{ev}}=2R\mathbf1\oplus S_{>0}
\subset N,
\qquad
E_{\mathrm{ev}}
=\operatorname{Cone}\!\left(\mathsf C(I_{\mathrm{ev}})\to\mathsf C(N)\right).
\]
Here \(\mathsf C\) is the separate retained selected-current functor. It is not identified with the full tensor sphere complex \(C_\bullet\). Its vacuum subcomplex is \(K_2=[2R\mathbf1\to R\mathbf1]\). The normalized derived divided-square complex on this actual vacuum subcomplex is
\[
C_v=L\Gamma^2K_2
=\left[
Rw\xrightarrow{(2,-2)}
Rx\oplus Ry\xrightarrow{(4,4)}Rg
\right].
\tag{30}
\]
Put \(z_v=x-y\). Then \(H_1(C_v)=R/2R\), and the original physical vacuum normalization is
\[
\chi_v([z_v])=\frac n2\pmod R.
\tag{31}
\]

Let \(T=\operatorname{Tate}_{C_2}(R[0])\), with \(d_j=2\) for odd \(j\) and zero for even \(j\), and use the homological suspension \(d_{\Sigma T}=-d_T\). The supplied strict chain map is
\[
\boxed{
j:\Sigma T\longrightarrow C_v,\qquad
j_1(t)=t(x-y),\qquad
j_2(t)=-tw,\qquad j_r=0\ (r\ne1,2).}
\tag{32}
\]
The nontrivial chain equation is \(d(-tw)=-2t(x-y)=j_1(-2t)\). There is no normalization change of the tensor vacuum.

Composing the original tensor-sphere augmentation with (32) sends the suspended cap class to
\[
\boxed{
\Sigma[z_L]\longmapsto
\operatorname{Tr}(L)[z_v],
\qquad
\chi_v=\frac n2\operatorname{Tr}(L)\pmod R.}
\tag{33}
\]
For the actual kernel edge (18), this is \(-n\operatorname{Tr}(XY)/2\), agreeing with (21) modulo \(R\) because \(n\) is odd. For the full correction (22), it is \(3n\operatorname{Tr}(XY)/2\), with the same half-unit. The original coefficient \(n/2\) is retained throughout.

This is a linear map of the cap coefficient into a derived quadratic target. It does not assert the false identity \(q(t\mathbf1)=tq(\mathbf1)\). The actual relative source can retain the remaining current complex by the homotopy pushout
\[
\Sigma\operatorname{Tate}(C_\bullet)
\mathop{\sqcup}\limits_{\Sigma\operatorname{Tate}(Rc_0)}^{h}
L\Gamma^2(E_{\mathrm{ev}}).
\tag{34}
\]
The integral augmentation splitting keeps
\(\Sigma\operatorname{Tate}(\ker\epsilon)\) as a separate unchanged summand. Hence (34) carries the nonzero vacuum cell and the original current \(H_1/H_2\) data simultaneously. It does not fill (6), (9), or the detector (29).

The [full-current vacuum retraction](relative-quadratic-evaluator.md#a-full-current-vacuum-retraction-and-evaluator) makes the coefficient observation an actual evaluator on this pushout. The original raw coefficient \([q^0]\mathsf Z\) gives
\[
r_{\mathrm v}:E_{\mathrm{ev}}\longrightarrow K_2,
\qquad r_{\mathrm v}i_{\mathrm v}=1.
\tag{35}
\]
Applying \(L\Gamma^2\) and then \(\chi_v\) evaluates (33) on the full relative current target. This observation kills the retained reduced-current summand but does not remove it from the source. Its raw vacuum coefficient is not a substitution for the original critical coefficient \([q^n]\), and its existence does not prove the vanishing of the current detector (29).

## Current scope

The new natural-current interface consists of the explicit correction (7), its exact norm reduction (8), and the secondary source obstruction (10). The unconditional detector (29) retains both required fillings. For every weight-two input and every \(k>0\), without assuming \(S_1=0\), the actual cells (26) remove both explicit endpoint parts with zero norm. Only the stated single-factor first period remains on this source; once it fills, (27) supplies a complete zero-norm choice. The general collision and repeated-label target remain unresolved.

The creator-kernel detector (20), including the complete return operator (22), shows why a successful higher-current filling still cannot erase every mixed edge. The strict map (32) and retraction (35) retain its original \(n/2\) vacuum value in an actual relative quadratic target. No general integral \(H_1\) filling, general norm-null primitive, contraction of the physical conductor kernel, cancellation of a clearing coefficient, or universal marked vanishing is asserted.
