# An undoubled creator comparison with its actual chiral obstruction

Research date: 2026-10-28. The original physical antisymmetric cap has an integral lift to the derived flip-invariant full tensor sphere source. The lift contains an explicit symmetric-dual current contact. It gives a genuine derived primitive for a trace-zero exterior correction and recovers the original half-normalized cap after rational averaging. For the complete critical creator correction, it leaves the actual tensor vacuum multiplied by the original trace.

This degree-zero construction does not yet preserve the natural higher current map from the negative flip module. That compatibility has a specified obstruction in integral sphere \(H_1\): the flip difference of an actual current cycle, with all original-dual extension contacts retained. The distinction matters because a creator-only filling can change this higher current map.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the eleventh batch. The [complete creator correction](quadratic-exterior-descent.md#the-original-creator-sum-gives-the-selected-exterior-carrier), [full collision contact](exterior-collision-relation.md), original physical pairing factor two, and all clearing coefficients are inputs. These are author derivations, not an independent audit of the preceding batch.

## The actual tensor sphere source

Let \(R\) be the dyadic DVR, \(S\) the established conformal seed, and
\[
\mathcal T=S\otimes_R S,\qquad \tau(x\otimes y)=y\otimes x.
\]
Use the full integral sphere complex
\[
C_\bullet=C_\bullet^{\mathrm{sp}}(\mathcal T;\mathcal T^\vee,\mathcal T).
\]
The flip is an actual VOA automorphism, hence acts on every state, dual endpoint, rational kernel, Hasse relation and collision differential. The complex is the full residue source; it is not replaced by an ordinary current Lie complex.

For a finite original zero-chain \(p=\sum_\alpha\Phi_\alpha\otimes a_\alpha\), with each state and functional in matching physical grade, define the actual creator
\[
\mathsf H(p)=
\sum_\alpha[a_\alpha;-1;\Phi_\alpha;\mathbf1_{\mathcal T}].
\tag{1}
\]
Creation gives
\[
\boxed{
d\mathsf H(p)=p-\epsilon(p)c_0,\qquad
\epsilon(p)=\sum_\alpha\Phi_\alpha(a_\alpha),\qquad
\tau\mathsf H(p)=\mathsf H(\tau p).}
\tag{2}
\]
Here \(c_0=\varphi_{0,\mathcal T}\otimes\mathbf1_{\mathcal T}\) is the actual tensor vacuum cap. The evaluation \(\epsilon:C_\bullet\to R[0]\), zero in positive degree, and its vacuum section are integral chain maps. No negative flip module is assigned a new vacuum.

Choose a finite direct sum \(U\) of complete original grades containing the prescribed states and all relevant mode paths. Put \(A=\Lambda^2U\), and use
\[
j(x\wedge y)=x\otimes y-y\otimes x.
\]
For the original invariant pairing,
\[
(B\otimes B)(j\xi,j\eta)=2B_\wedge(\xi,\eta).
\tag{3}
\]
Thus the physical dual embedding is the original half-normalized one. No perfect primal pairing is assumed.

## The coefficient obstruction to a strict invariant lift

Choose homogeneous original dual bases \(e_a,\eta_a\) of \(U\), put \(w_{ab}=e_a\wedge e_b\) for \(a<b\), and let \(L\) be a finite integral grade-preserving exterior operator. The physical tensor and an ordered integral lift are
\[
\begin{aligned}
c_L^{\mathrm{phys}}
&=\frac12\sum_{a<b}
(\eta_a\otimes\eta_b-\eta_b\otimes\eta_a)
\otimes j(Lw_{ab}),\\
p_L
&=\sum_{a<b}(\eta_a\otimes\eta_b)\otimes j(Lw_{ab}).
\end{aligned}
\tag{4}
\]
The ordered functional restricts to the literal exterior dual on \(jA\), so \(\epsilon(p_L)=\operatorname{Tr}L=:t_L\). It does not equal the physical half-dual on the entire tensor VOA.

Define the full symmetric-dual defect
\[
\boxed{
K_L=
\sum_{a<b}(\eta_a\otimes\eta_b+\eta_b\otimes\eta_a)
\otimes j(Lw_{ab}).}
\tag{5}
\]
Then
\[
(\tau-1)p_L=-K_L,\qquad
(1+\tau)p_L=2c_L^{\mathrm{phys}}.
\tag{6}
\]
Every functional in \(K_L\) annihilates \(jA\), but \(K_L\) remains an original tensor-dual zero-chain.

This is a genuine coefficient extension. In
\[
0\longrightarrow
\operatorname{Ann}(jA)\otimes jA
\longrightarrow
(U\otimes U)^\vee\otimes jA
\longrightarrow
A^\vee\otimes A
\longrightarrow0,
\tag{7}
\]
the kernel has flip action \(-1\), while the quotient has trivial flip action. The image of the invariant middle term in the quotient is exactly
\[
2(A^\vee\otimes A).
\tag{8}
\]
Indeed an invariant middle tensor has antisymmetric first functional, whose restriction to \(jA\) is twice an exterior functional. Conversely twice every original exterior tensor has the integral invariant lift in (6). Equivalently the connecting class is represented by \(K_L\bmod2\) in the sign-kernel quotient.

Consequently the fixed physical tensor (4) has a strict integral invariant lift in this source exactly when \(L\in2\operatorname{End}_R(A)\). For the complete creator correction, \(L=-I\) on \(\Lambda^2S_n\); whenever that block is nonzero, the strict lift is obstructed coefficientwise. Evenness of its trace would not remove this coefficient obstruction. Higher chiral data are therefore necessary even when the selected scalar eventually vanishes.

## The symmetric-dual current is the derived correction

The defect (5) has an explicit original current primitive:
\[
\boxed{
J_L=\mathsf H(K_L)=
\sum_{a<b}
[j(Lw_{ab});-1;
\eta_a\otimes\eta_b+\eta_b\otimes\eta_a;
\mathbf1_{\mathcal T}].}
\tag{9}
\]
Since a symmetric functional evaluates to zero on an antisymmetric state,
\[
dJ_L=K_L,\qquad
\tau J_L=-J_L,\qquad
(\tau-1)\mathsf H(p_L)=-J_L.
\tag{10}
\]
This is the retained contact. It is not discarded because its scalar evaluation is zero.

Use the actual periodic \(C_2\) resolution with cochain degree \(p\), internal homological degree \(q\), total degree \(q-p\), and
\[
\delta=
\begin{cases}
\tau-1,&p\text{ even},\\
N=1+\tau,&p\text{ odd},
\end{cases}
\qquad
D=d+(-1)^q\delta.
\tag{11}
\]
For nonnegative \(p\), this is the homotopy-fixed total complex. The finite element
\[
\boxed{
z_L=(p_L)_{(0,0)}+(J_L)_{(1,1)}
}
\tag{12}
\]
is a total cycle. The \((1,0)\) terms cancel by (6) and (10), and the next term is \(-NJ_L=0\). There are no omitted higher terms.

More strongly,
\[
\boxed{
z_L=t_L(c_0)_{(0,0)}
+D\bigl(\mathsf H(p_L)_{(0,1)}\bigr).}
\tag{13}
\]
This is a literal integral derived comparison built from the original state creators and duals. If \(t_L=0\), it supplies an actual primitive of the derived lift.

After inverting two, averaging the \(p=0\) component gives the original physical tensor:
\[
\frac{1+\tau}{2}p_L=c_L^{\mathrm{phys}},\qquad
\frac{1+\tau}{2}\mathsf H(p_L)
=\frac12\Pi_L,
\tag{14}
\]
where
\[
\Pi_L=(1+\tau)\mathsf H(p_L)
=2\mathsf H(p_L)-J_L,\qquad
d\Pi_L=2c_L^{\mathrm{phys}}-2t_Lc_0.
\tag{15}
\]
Thus the previously established doubled primitive is exactly the norm of this creator. Its missing undoubled contact is the displayed \(J_L\), not an arbitrary chosen cochain.

Two integral dual extensions give homotopic derived lifts. If \(p'_L-p_L=k\) restricts to zero on the original exterior source, then \(\epsilon(k)=0\), and
\[
z'_L-z_L=D\bigl(\mathsf H(k)_{(0,1)}\bigr).
\tag{16}
\]
This includes a change of ordered bases. It proves independence as a derived class, while retaining the actual extension-change chain.

## The complete creator leaves a split vacuum class

For the actual full creator correction from the tenth batch,
\[
L=G_C(h_n)
=(f+D)I_{S_0\wedge S_n}\oplus(-I)_{\Lambda^2S_n},
\qquad f=n(2n+1),
\tag{17}
\]
the derived comparison (13) has the original vacuum coefficient
\[
t_L=D(f+D)-\binom D2.
\tag{18}
\]
The construction does not set this coefficient to zero.

In the complete Tate total complex, allowing all \(p\in\mathbb Z\), the split vacuum subcomplex has
\[
H_0^{\mathrm{Tate}}(R[0])=R/2R,\qquad
D(c_0)_{(-1,0)}=2(c_0)_{(0,0)}.
\tag{19}
\]
The integral augmentation and vacuum section split this subcomplex from the actual tensor sphere source. Therefore
\[
\boxed{[z_L]=t_L[c_0]\quad\text{in the split vacuum summand }R/2R.}
\tag{20}
\]
No higher current or norm boundary in this same augmented source can change that summand. For even \(D\), it is the retained exterior parity \(\binom D2\bmod2R\). This is an exact source obstruction to annihilating the selected derived cap within the existing augmented complex, not a proof that the universal selected value is nonzero.

The target vacuum in (13)–(20) is the actual tensor-VOA vacuum. A comparison from it to the separately defined selected quadratic module cone, with its physical vacuum value and quadratic secondary cell, is additional data. Rational averaging alone does not construct that map or prove that the fixed marked evaluator extends through (12).

## The next obstruction when the natural current map is retained

The degree-zero lift (12) can be extended by creator-only fillings, but that need not preserve the natural current insertion. Its exact discrepancy can be stated in the actual sphere complex.

Let \(\mathcal W=(S\otimes S)^\tau\), let the negative flip module be \(j\Lambda^2S\), and choose a source current
\[
q=[a;m;\psi;v]
\]
with \(a\in\mathcal W\), \(v\in\Lambda^2S\) representing the module state \(jv\), and \(\psi\) its original literal dual. Write \(A_a=a_m\) for the full mode on the exterior module. Let \(s\) be a graded integral extension of module duals to full tensor duals. The natural current lift is
\[
I_s(q)=[a;m;s\psi;jv].
\]
The complete dual extension defect is
\[
\theta_s(q)=s(\psi A_a)-(s\psi)a_m.
\tag{21}
\]
It annihilates the negative flip module because its two restrictions agree. Its full precomposition on all tensor grades is retained. With \(p_s\) the corresponding zero-chain lift,
\[
dI_s(q)=p_s(dq)+c_{\theta_s(q)},
\qquad
c_{\theta_s(q)}=\theta_s(q)\otimes jv.
\tag{22}
\]
Since \(\epsilon(c_{\theta_s(q)})=0\), the corrected natural current
\[
F_{1,s}(q)=I_s(q)-\mathsf H(c_{\theta_s(q)})
\]
has boundary \(p_s(dq)\). It differs from a creator-only filling by the actual one-cycle
\[
\boxed{
Z_s(q)=F_{1,s}(q)-\mathsf H(p_s(dq)),
\qquad dZ_s(q)=0.}
\tag{23}
\]

To retain \(F_{1,s}(q)\) as the \((0,1)\) component of a map to the derived flip source, its next \((1,2)\) component \(X_s(q)\) must satisfy
\[
\boxed{
dX_s(q)=(\tau-1)Z_s(q).}
\tag{24}
\]
This follows directly by comparing \(DF_{1,s}(q)\) with \(z_{dq}\); their unmatched \((1,1)\) component is exactly the right side of (24). Thus the first new obstruction is the specified actual class
\[
[(\tau-1)Z_s(q)]\in H_1(C_\bullet).
\tag{25}
\]
If a primitive is found, its next norm \(NX_s(q)\) is an actual two-cycle and must in turn be handled by a \((2,3)\) component. The natural current map is therefore not established merely by the degree-zero formula (13).

The [sphere homology theorem of Cardoso–van Ekeren–Guzman–Heluani](https://arxiv.org/html/2408.06444v1#S4), in its characteristic-zero hypotheses, identifies the relevant first chiral homology with the dual module-extension space. Strong rationality kills it after extension to the characteristic-zero field. This supplies no integral primitive of (24), no uniform denominator, and no parity statement for its original dual contact.

The companion [contact transgression](exterior-contact-transgression.md) applies the full two-current differential to the previously retained collision and repeated-label contacts. Those computations are needed to determine (25) for the actual holomorphic paths; their zero scalar evaluations are not substitutes for that comparison.

## A finite original-dual representative of the obstruction

The child [contact transgression](exterior-contact-transgression.md#the-exact-class-required-by-the-undoubled-current-lift) identifies (25) by actual two-current chains, without replacing it by a generic homology symbol.

For the original collision transfer, take \(a\in S_h\), \(b\in S_k\), \(h+k=n\), \(\varphi\in S_n^\vee\), and original dual bases \(e_i,\eta_i\) of \(S_k\). Put
\[
\beta=\Delta b,\qquad
X_i=j(a_{-1}e_i\wedge\mathbf1),\qquad
S_i=\varphi\otimes\eta_i+\eta_i\otimes\varphi.
\]
The exact class for the natural transfer \(\Gamma\) is represented by
\[
\boxed{
\begin{aligned}
\mathfrak V_{\mathcal O}={}&
\sum_i\sum_{r=1}^{n}
[X_i;r-1;S_i\beta_{-r-1};\mathbf1_{\mathcal T}]\\
&+\sum_i\sum_{r=0}^{k-1}
[\beta;r;S_i(X_i)_{-r-2};\mathbf1_{\mathcal T}],\\
[(\tau-1)Z_s(\Gamma)]={}&[\mathfrak V_{\mathcal O}].
\end{aligned}}
\tag{26}
\]
Both sums use full tensor-VOA modes. Their original dual grades are respectively \(n-r\) and \(k-r-1\). Every term is a literal vacuum-right one-cycle. The cycle is flip odd, and its norm is zero termwise; neither fact supplies its integral sphere primitive.

The derivation retains the two original contact tensors
\[
\begin{aligned}
\mathcal O={}&
\sum_i(\varphi\wedge\eta_i)\otimes
(b_{-1}a_{-1}e_i\wedge\mathbf1)\\
&-\sum_i((\varphi b_{-1})\wedge\eta_i)\otimes
(a_{-1}e_i\wedge\mathbf1).
\end{aligned}
\]
An actual two-current comparison inside the negative flip module introduces the cross state \(b\otimes a+a\otimes b\) and seven complete endpoint families. A separate actual full-tensor two-current chain moves the endpoint to the vacuum and gives (26). These comparisons are linked in [the child's equations (4)–(6) and (14)–(21)](exterior-contact-transgression.md). No contact is deleted between the two sources.

There is a uniform finite representative for every natural current. The extension contact in (21) cancels algebraically inside the full reduced current, giving
\[
Z_s(q)=I_s(q)-\mathsf H(dI_s(q)).
\]
For an actual tensor current \(Q=[u;m;\Phi;X]\), the diagonal kernel \((z_1-z_2)^m/z_2\) gives
\[
\begin{aligned}
Q-\mathsf H(dQ)&=d_2\mathcal B_m(Q)-\mathcal V_m(Q),\\
\mathcal V_m(Q)
&=\sum_{r\ge1}(-1)^r\binom mr
[X;r-1;\Phi u_{m-r};\mathbf1_{\mathcal T}]\\
&\quad-\sum_{r\ge0}(-1)^{m+r}\binom mr
[u;r;\Phi X_{m-r-1};\mathbf1_{\mathcal T}].
\end{aligned}
\tag{27}
\]
The generalized binomial coefficients are integral, and the original dual support makes both sums finite. All their indices are nonnegative. This realizes the obstruction in the actual finite generator-cycle presentation, with the full divided Hasse relations retained.

For the repeated-label transfer, let \(A=a_m:S_q\to S_p\), \(p>q\), put \(\chi=\varphi A\), and retain \(x=v_1\wedge v_2\). The ordered dual defect has the explicit value
\[
\theta_s=-\chi\otimes\chi,
\]
while the original exterior contact remains \((\varphi\wedge\varphi A^2)\otimes x\). The next obstruction is
\[
\boxed{
[(\tau-1)Z_s(\Gamma_{\mathrm{merge}})]
=
[\mathcal V_m(\Delta a;m;
\varphi\otimes\chi+\chi\otimes\varphi;
jx)].}
\tag{28}
\]
The full lower path \(S_{2q-p}\xrightarrow{A}S_q\xrightarrow{A}S_p\) remains in its current boundary. The child's subsequent two-current coherence also retains \(\varphi A^2B\) and its full mode commutators. Equations (26) and (28) are precise actual obstruction classes; their integral vanishing is not established.

## Scope of the new comparison

The strict integral coefficient lift is obstructed by the actual sign-kernel extension (7)–(8). The explicit symmetric-dual current resolves it in the derived flip source, giving the undoubled comparison (13) and recovering the original physical half-cap under rational averaging. This is stronger than a doubled scalar identity.

For trace-zero collision corrections, the derived lift is a boundary. For the full critical creator correction, the split vacuum coefficient (18) remains. Preserving the natural full current and collision map further requires the actual integral class (25) and its norm successors to be resolved. No cancellation of the original \(\alpha^2\), the physical pairing factor two, the conformal factor \(12n\), or the selected quadratic class is inferred.
