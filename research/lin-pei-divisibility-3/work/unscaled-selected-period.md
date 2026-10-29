# The unscaled selected period and its endpoint distribution obstruction

The canonical selected period has an unscaled vanishing theorem for a precise class of genuine sphere-period characters. If the character's actual torsion-coefficient vacuum extension carries physical grading and a compatible divided-translation action at sufficiently high finite order, its value on
\[
W_n=\frac D6\sum_{r=0}^{n-2}(n-r-1)\Theta_{r,\omega}
\]
is zero. The proof does not divide two or the original holomorphic clearing coefficient \(\alpha\). Its higher \(p\)-power is the order of a divided translation, not a new multiple of the marked source.

The unresolved premise is the endpoint action on that extension. The current incoming construction supplies Hasse covariance of its original states and coefficient modules, but has not constructed this action on a torsion vacuum extension representing the selected observation. The strict output map is a secondary relative map, not such a scalar \(H_1\) character. These distinctions prevent promoting the new theorem to Lin–Pei divisibility.

The unit [ENTRY.md](../ENTRY.md) was reread in full. These are author derivations awaiting independent review. The full reflected trace-adjoint source, all lower original dual conductors, the opposite vacuum return, the exchange field, and the original \(\alpha\) are retained as inputs. The new all-Hasse trace proof is in the companion [divided-translation-period.md](divided-translation-period.md).

## The original character and its actual extension

Let \(R\) be the accepted coefficient DVR, with residue characteristic \(p\), and let \(S\) be the actual conformal seed. Put
\[
H=H_1(C_\bullet^{\mathrm{sp}}(S;S^\vee,S)).
\]
This is the full diagonal-pole and Hasse sphere source, with every endpoint term. Its accepted finite presentation and characteristic-zero rationality comparison make \(H\) a finite torsion \(R\)-module. The underlying complex-module comparison is [Cardoso–van Ekeren–Guzman–Heluani, Theorems 1.1–1.2 and §5](https://arxiv.org/html/2408.06444v1#S5); the integral finite-source and extension constructions used here are the specific ones proved in [finite-sphere-period-saturation.md](finite-sphere-period-saturation.md#an-integral-low-degree-extension-comparison).

For a genuine character
\[
\chi:H\longrightarrow M,
\]
with a torsion coefficient module \(M\), the creation-normalized cocycle is
\[
f_\chi(q)=\chi\bigl([q-\mathsf H(dq)]\bigr),
\qquad
\varphi\bigl(\xi(a)_m v\bigr)
=f_\chi([a;m;\varphi;v]).
\tag{1}
\]
It defines the actual extension
\[
E_\chi=(S\otimes_RM)\oplus S,\qquad
Y_{E_\chi}(a,z)=
\begin{pmatrix}
Y(a,z)&\xi(a,z)\\
0&Y(a,z)
\end{pmatrix}.
\tag{2}
\]
The vacuum lift is \(e=(0,\mathbf1)\), and its canonical section is \(s(v)=v_{-1}e\). Physical grading means
\[
L_0|_{(E_\chi)_m}=mI,
\]
equivalently the stress-extension class \(\chi(q_\omega)\) is zero in this normalized construction.

Define
\[
X_r(v)=v_{r-1}e,\qquad
E_r(q)=\operatorname{Tr}_{S}
\bigl(L_{-r}X_rq^{L_0}\bigr),\qquad r\ge2.
\tag{3}
\]
The trace uses the actual finite free grade and its original dual. Its values are coefficients in \(M\). It is not an ordinary zero-mode trace of a state.

The accepted full normal-product trace identity gives, under physical grading,
\[
\theta_{\chi,\omega}(q)=\sum_{r\ge2}E_r(q),
\qquad E_r(q)\in q^rM[[q]],
\tag{4}
\]
and the original complete weighting has
\[
\boxed{
\chi(W_n)=\frac D6[q^{n-2}]
\frac{\theta_{\chi,\omega}(q)}{(1-q)^2}.
}
\tag{5}
\]
The reflection sign, all lower physical dual lattices, and the complete incoming return tensor are specified in [the canonical weighted comparison](selected-single-factor-period.md#the-complete-trace-adjoint-fixes-the-canonical-weights). Equation (5) applies after a genuine character has been supplied. It does not manufacture that character from a scalar cap.

## The exact endpoint lifting equation

A divided-translation action on \(E_\chi\) has the form
\[
D_j=
\begin{pmatrix}
T^{[j]}&A_j\\
0&T^{[j]}
\end{pmatrix},
\qquad
A_j:S_m\longrightarrow S_{m+j}\otimes_RM,
\qquad A_0=0.
\tag{6}
\]
It must have \(D_1=L_{-1}\), satisfy the additive distribution law, and obey full field covariance. In the normalized splitting these conditions are the concrete equations
\[
\boxed{
T^{[i]}A_j+A_iT^{[j]}
=\binom{i+j}{i}A_{i+j}
}
\tag{7}
\]
and
\[
\boxed{
\begin{aligned}
T^{[j]}\xi(a,z)+A_jY(a,z)
=\sum_{h=0}^{j}
\bigl(
Y(T^{[h]}a,z)A_{j-h}
+\xi(T^{[h]}a,z)T^{[j-h]}
\bigr).
\end{aligned}
}
\tag{8}
\]
Equation (8) is the off-diagonal coefficient of
\[
D(t)Y_{E_\chi}(a,z)
=Y_{E_\chi}(a,z+t)D(t).
\]
It is required for all actual state modes, not only the vacuum matrix element or the conformal generator.

The unknown operators are determined by their vacuum defects
\[
t_j=D_je=A_j\mathbf1\in S_j\otimes_RM.
\]
Indeed covariance applied to the normalized section forces
\[
\boxed{
A_j(v)=\sum_{\ell=1}^{j}
(T^{[j-\ell]}v)_{-1}t_\ell.
}
\tag{9}
\]
Thus a proposed endpoint lift can be tested by actual vectors \(t_j\) and the full mode equations (7)–(9); it is not an arbitrary choice of scalar values on new cells.

Changing \(e\) by \(\mathbf1\otimes m\) does not change any \(t_j\), since \(T^{[j]}\mathbf1=0\) for \(j>0\). A renormalization of the vacuum lift therefore cannot remove this obstruction.

The first distribution \(D_1\) is supplied by the conformal module. The higher equations do not follow from it. For example,
\[
2t_2=Tt_1
\]
retains a weight-two torsion state, even if \(t_1=0\). The state identity
\[
X_{r+j}T^{[j]}
=(-1)^j\binom{r+j-1}{j}X_r
\tag{10}
\]
acts in the other order and does not prove (8).

## The first dyadic distribution has a finite Gram obstruction

The order-two part of (8) already imposes a concrete full-state constraint. For \(a\in S_2\), write
\[
t_a=a_0e\in S_1\otimes_RM,\qquad
s_a=a_1e\in M\mathbf1.
\]
Apply the coefficient of the second distribution to \(a_me\), for \(m=0,1,2,3\). The state Hasse coefficients are literal binomial coefficients, and one obtains
\[
\boxed{
\begin{aligned}
a_0t_2&=T^{[2]}t_a,\\
a_1t_2&=a_0t_1,\\
a_2t_2&=t_a,\\
a_3t_2&=3a_2t_1-3s_a.
\end{aligned}
}
\tag{10a}
\]
For example, the mode-two equation is
\(0=a_2t_2-2a_1t_1+a_0e\), and the accepted translation relation \(a_1t_1=t_a\) gives the third row. The mode-three equation has the retained coefficient \(3a_1e\). None of these equations substitutes an ordinary trace for the vacuum defect.

On the additional current-free branch \(S_1=0\), every \(a\in S_2\) is quasiprimary, \(t_1=t_a=0\), and \(a_3x=B(a,x)\mathbf1\). Put
\[
\mathcal A_2(M)=
\{x\in S_2\otimes_RM:
a_jx=0\ \text{for all }a\in S_2,\ j=0,1,2\}.
\]
Then a compatible second distribution requires
\[
\boxed{
t_2\in\mathcal A_2(M),\qquad
\beta_{2,M}(t_2)=-3s,
\quad
s(a)=s_a,
}
\tag{10b}
\]
where \(\beta_{2,M}\) is the original physical Gram map with coefficients in \(M\).

At the dyadic place, three is a unit. Thus the class of the actual top functional \(s:S_2\to M\) in
\[
\operatorname{coker}\!\left(
\mathcal A_2(M)\xrightarrow{\beta_{2,M}}
\operatorname{Hom}_R(S_2,M)\right)
\tag{10c}
\]
must vanish. This is a finite original-Gram obstruction to the endpoint lift. A perfect reduction or an arbitrary self-dual replacement would erase the test and is not used. The general non-current-free constraint remains (10a), with all \(t_1\) contacts.

## The finite distribution mode category

The endpoint test can be imposed in an actual mode category. Start with the accepted physically graded mode category \(\mathscr U^{\mathrm{phys}}\), retaining every original state, unit and iterate relation. For an integer \(J\), adjoin degree-\(j\) arrows \(D_j\), \(0\le j\le J\), with \(D_0=I\), \(D_1=L_{-1}\), the distribution law for \(i+j\le J\), and the literal mode relations
\[
\boxed{
D_j a_m=
\sum_{h=0}^{j}
(-1)^h\binom mh\,a_{m-h}D_{j-h}.
}
\tag{10d}
\]
Call the resulting category \(\mathscr U^{\mathrm{phys},J}\). Every coefficient in (10d) is integral, including for negative \(m\). The original modules \(S\) and \(S\otimes_RM\) have their prescribed \(D_j=T^{[j]}\) actions.

The image of the actual forgetful map
\[
\operatorname{Ext}^1_{\mathscr U^{\mathrm{phys},J}}
(S,S\otimes_RM)
\longrightarrow
\operatorname{Ext}^1_{\mathscr U^{\mathrm{phys}}}
(S,S\otimes_RM)
\tag{10e}
\]
consists exactly of extensions admitting (6)–(8) through order \(J\). This follows by writing each added arrow in upper triangular blocks; no integral geometric comparison or semisimplicity is used.

The unscaled theorem below annihilates the canonical period on this image for a specified finite \(J\). It does not assert that (10e) is onto. In particular, inherited divided operators on the original endpoints and coefficient modules are not a lift of a newly constructed extension through (10e).

## A finite original-current obstruction to that lift

For \(a\in S_h\), \(r\ge1\), and the original
\(\eta\in S_{h-r}^{\vee}\), the companion constructs the actual cycle
\[
\mathcal D_{r,j}(a;\eta)
=
Q(a,r+j-1;\eta T^{[j]})
-(-1)^j\binom{r+j-1}{j}Q(a,r-1;\eta).
\tag{11}
\]
Its genuine period value is
\[
\chi(\mathcal D_{r,j}(a;\eta))
=
\eta\left(
T^{[j]}X_{r+j}(a)
-(-1)^j\binom{r+j-1}{j}X_r(a)
\right).
\tag{12}
\]
The state Hasse relation (10) does not set (12) to zero.

The full two-current residue gives only the following unconditional finite source relation. For
\[
\begin{aligned}
K_\ell&=
z_2^{r+\ell}\omega\otimes a
\otimes(\eta T^\ell)\otimes\mathbf1,\\
C_\ell&=Q(\omega,0;\eta T^\ell a_{r+\ell}),\\
c_\ell&=(-1)^{j-\ell-1}(r+\ell+1)_{j-\ell-1},
\end{aligned}
\]
where \((x)_b\) is the rising factorial, one has
\[
\boxed{
j!\,\mathcal D_{r,j}(a;\eta)
=
d_2\sum_{\ell=0}^{j-1}c_\ell K_\ell
+\sum_{\ell=0}^{j-1}c_\ell C_\ell.
}
\tag{13}
\]
Every \(C_\ell\) is the retained opposite translation endpoint. Even on a branch where its genuine character vanishes, (13) does not divide \(j!\). The first residue-prime distribution therefore has an explicit source obstruction that the original first-order relation does not fill.

Under a compatible endpoint action, (12) instead equals the specified higher contact
\[
\eta\sum_{\ell=1}^{j}
(-1)^{j-\ell}\binom{r+j-1}{j-\ell}
W_{r+\ell-1}(t_\ell)(a),
\qquad W_b(t)(a)=a_bt.
\tag{14}
\]
The next argument cancels the appropriate trace of these contacts by full physical covariance. It does not assume that the states \(t_\ell\) vanish.

## Conditional unscaled vanishing

**Proposition.** Suppose the genuine extension (2) is physically graded and has a compatible full endpoint divided-translation action as in (6)–(8). Then
\[
\boxed{\chi(W_n)=0.}
\tag{15}
\]
This does not require \(S_1=0\).

The companion's complete trace calculation first proves
\[
L_m t_h=T^{[h-m-1]}t_1\qquad(m\ge0),
\tag{16}
\]
with a negative divided index interpreted as zero. Hence \(h\,Z(t_h)=0\), and every positive Virasoro descendant of \(t_h\) has zero ordinary trace because it is a divided translate of the actual current \(t_1\).

For the retained mode-return contact, integral cyclicity and all descendant terms then give
\[
\boxed{
\operatorname{Tr}_S
\left(L_{-r}W_{r+h-1}(t_h)q^{L_0}\right)=0
\qquad(r\ge1,\ h\ge1).
}
\tag{17}
\]
One arithmetic point is essential: the forcing coefficient in that recurrence is
\[
(rh+\ell)\binom{h+\ell-1}{\ell},
\]
which is divisible by \(h\). It therefore kills \(Z(t_h)\) without canceling \(h\). This is why the higher \(p\)-power endpoint states may remain while their selected trace returns vanish.

The resulting contact-free all-Hasse relation is
\[
\begin{aligned}
(-1)^j\binom{r+j-1}{j}q^jE_r
=\sum_{\ell=0}^{j}
(-1)^{j-\ell}
\binom{r+\ell-2}{\ell}
\binom{r+j-1}{j-\ell}
E_{r+\ell}.
\end{aligned}
\tag{18}
\]
For instance, the first new dyadic relation is
\[
3q^2E_2=3E_2-3E_3+E_4,
\]
with the vanished \(t_2\) return justified by (16)–(17), not discarded beforehand.

Choose \(p^k\) annihilating the actual finite sphere carrier. Fix a coefficient grade \(m\), and choose \(j=p^s>m\) with
\[
s\ge k+v_p((m-1)!).
\]
The left side of (18) has no coefficient at \(q^m\). Its \(\ell=0\) binomial is \(1\) modulo \(p^k\). For every remaining potentially nonzero term, \(1\le\ell\le m-r\), the numerator of
\[
\binom{r+j-1}{j-\ell}
=\binom{r+j-1}{r+\ell-1}
\]
contains the factor \(j\), while its denominator divides \((m-1)!\). Its coefficient is therefore divisible by \(p^k\). Every \(E_r\) coefficient is a value of the original finite period carrier, so those terms vanish in the coefficient module.

Thus \([q^m]E_r=0\), with no nonunit canceled. Equations (4)–(5) prove (15). This is an evaluation theorem for the original character and its actual extension. It is not the selection of a new character with the desired value.

For this fixed selected window a full infinite action can be weakened to a finite distribution lift. Choose one
\[
J=p^s>n,\qquad
s\ge k+v_p((n-1)!).
\]
It suffices to give \(D_0,\ldots,D_J\), full field covariance through order \(J\), and (7) whenever \(i+j\le J\). All contacts in (18) then involve only \(t_h\) with \(h\le J\); (16) and their trace cancellation use only those same distribution orders. The coefficient proof applies through grade \(n\), which contains the whole original selected coevaluation window. The order \(J\) depends on the actual finite torsion exponent, and no uniform numerical bound is asserted.

## The incoming comparison exposes the same divided balance

There is now a concrete source in the [literal point-relocation comparison](incoming-quadratic-current-map.md#the-literal-point-relocation-defect) where the higher endpoint premise is tested. For the original pair \(q=\varphi\otimes u\), with primal \(u\in S_r\), physical dual \(v=\varphi^\#\in S_s^\#\), and actual test endpoint \(y\in D_h\), put
\[
\ell=r+h-s-1,\qquad x_j=u_{\ell+j}y.
\]
The actual reflected return differs from the fused endpoint by the finite sum
\[
\mathfrak r\mathcal R_{\Psi,h}(q;y)
-\beta(v)\otimes y_\ell u
=\sum_j(-1)^{\ell+j+1}\Delta_j(v,x_j),
\tag{19}
\]
where
\[
\boxed{
\Delta_j(v,x)
=\beta(L_1^{[j]}v)\otimes x
-\beta(v)\otimes T^{[j]}x.
}
\tag{20}
\]
The physical cap of (20) is zero by original divided adjunction. That statement does not fill the current homotopy.

On the aggregate test \(y=b=2\tau\in S_2\), each \(x_j\) is primal. There is then a legal unscaled coefficient-level creator primitive:
\[
\boxed{
\begin{aligned}
\mathsf H\Delta_j(v,x)
={}&[x;-1;\beta(L_1^{[j]}v);\mathbf1]\\
&-[T^{[j]}x;-1;\beta(v);\mathbf1],\\
d\,\mathsf H\Delta_j(v,x)&=\Delta_j(v,x).
\end{aligned}
}
\tag{21}
\]
The two vacuum terms cancel by the same divided adjunction. The original dual \(v\) is never made a current field. The unresolved step is the full-current and additive-distribution coherence of these primitives. Their naturality discrepancies are actual sphere one-cycles. Formula (21) by itself does not solve (7)–(9) on the original extension.

For a mixed exchange endpoint \(y\in D\setminus S\), neither \(x_j\) nor \(T^{[j]}x_j\) need be primal. The creator in (21) is then outside its legal field domain. The actual first-order conformal paths still give, for example,
\[
\begin{aligned}
d\bigl(
-[\omega;0;\beta(v);Tx]
-[\omega;0;\beta(L_1v);x]
\bigr)
=2\Delta_2(v,x).
\end{aligned}
\tag{22}
\]
This factor is not divided. Thus the aggregate and mixed exchange have different ordinary sphere degree-zero lift domains.

The actual relative cap-kernel output has a stronger comparison: the complete mixed \(\Delta\) is received without an additional scalar factor by the supplied correction \(-\mathsf T(\mathfrak r\mathcal Q_\Psi)+J_\Delta\), and its full next-current face stays in the cap kernel. This retains \(\Delta\) itself in the relative target. It neither makes (20) an ordinary sphere boundary nor constructs the endpoint action (7)–(9) on \(E_\chi\). The relative correction and the missing distribution lift are therefore distinct statements.

## An ordinary state-module pushout yields only the zero character

The [actual coefficient-pushout test](incoming-secondary-quadratic-coherence.md#a-concrete-test-of-the-endpoint-action-pushout-bridge) shows that bounded physical state orders do not furnish a nontrivial period extension merely by a coefficient-module pullback. Let \(A\subset B\subset V_K\) be actual physically graded \(S\)-modules, and suppose \(B_0\subset K\mathbf1\), as holds for these state orders. Every graded module map
\[
f:S\longrightarrow B/A
\]
lifts to a module map \(S\to B\).

Indeed \(f(\mathbf1)\) has a representative \(a\mathbf1\in B_0\). Since \(B\) is an \(S\)-module,
\[
\widetilde f(v)=v_{-1}(a\mathbf1)=av
\]
belongs to \(B\). It is an actual module and coordinate map, and its image modulo \(A\) agrees with \(f\) because \(v=v_{-1}\mathbf1\). Therefore the pullback of
\[
0\longrightarrow A\longrightarrow B\longrightarrow B/A\longrightarrow0
\]
along \(f\) is split. Any subsequent equivariant pushout of \(A\) into \(S\otimes_RM\) remains split.

The induced character is consequently exactly zero: every \(X_r(v)\) vanishes for \(r\ge1\). This includes ordinary pullbacks from the vacuum quotient by \(I_v=2R\mathbf1\oplus S_{>0}\); its nonzero vacuum \(R/2R\) does not prevent the actual vacuum lift. The conclusion concerns these ordinary module pullbacks and pushouts, not the derived current or cap-kernel construction.

A nontrivial selected character cannot therefore be preserved by identifying it with this split extension. A derived-current construction can evade the statement only by supplying its actual cocycle and comparison to (1), rather than using the coefficient-state triangle alone.

## What the physical comparison currently supplies

The original coefficient modules carry inherited state Hasse operators. That fact alone does not solve (7)–(9) on \(E_\chi\). The incoming extra-point construction still retains the point at which it expands; translating that point changes its marked-point data. Its descent through the tensor, fixed-weight and point-removal faces is additional information.

There is a separate [original-dual conductor restriction](incoming-quadratic-norm-obstruction.md#the-maximal-actual-multiplication-two-domain). The full original physical dual module cannot in general be placed in a uniform multiplication-two coefficient complex. The largest compatible submodule singled out by that test is
\[
M^{(2)}=\{x\in N_{\mathrm{full}}:2x\in I_v\},
\qquad I_v=2R\mathbf1\oplus S_{>0}.
\]
It is current/Hasse stable, but can be a proper submodule of the original dual domain. The lower duals in the reflected \(Q_\Phi\) must therefore retain their true conductors. State covariance on a smaller substitute does not establish the endpoint lift of the original character.

The [strict output construction](incoming-secondary-quadratic-coherence.md#a-closed-period-has-a-specified-relative-primitive) is also of a different type. Its map is degree one into a relative cap-kernel cone. A transported closed sphere current has an explicit relative primitive which retains that current in the kernel component. It does not thereby become zero in original sphere \(H_1\). The marked vacuum value \(n/2\) comes from cap-even degree-zero endpoints and their norm comparison, not from an ordinary scalar value assigned to a closed current.

Accordingly, the full physical normalization remains
\[
B(\omega,\omega)=12n,
\]
and the complete incoming relation still has the opposite return
\[
d(\mathcal Q_{\Phi,n}(I;b)+q_{\mathrm{opp}})
=
2B(\tau,\tau)c_0-\mathcal R_{\Phi,n}(I;b).
\]
Neither endpoint is removed by (15). The general matrix-decorated exchange and merge terms are not replaced by the scalar canonical weighting.

## The remaining holomorphic step

The original holomorphic relation with coefficient \(\alpha\) remains unchanged. Its triangular combined primitive does not construct (7)–(9), and this note does not cancel \(\alpha\).

The new mechanism isolates a sufficient unscaled condition at the endpoint: a genuine period character must extend across the actual divided-translation module equations. The finite current (11) and its exact residue relation (13) specify what is missing from first-order covariance. If a physical incoming comparison supplies this lift for the original character, (15) annihilates its canonical weighted period without a further divisibility argument.

No such lift has yet been obtained from full holomorphicity. The present use of rationality is the established finite torsion of the sphere carrier; it does not distinguish a holomorphic target from a general rational target at the new endpoint step. Nor has the secondary selected cap been identified with a genuine character satisfying the proposition. Those are the unresolved implications. The result is a new conditional unscaled evaluation and an explicit source-level obstruction to applying it, not a proof of the full divisibility claim.
