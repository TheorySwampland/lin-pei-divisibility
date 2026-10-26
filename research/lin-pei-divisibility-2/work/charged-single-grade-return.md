# Charged single-grade return

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was read in full. The relative reflected trace at two different neutral grades has an exact expression as a trace of one finite actual OPE state on a single physical grade. Its vacuum contribution is an even integer for every target. Consequently that vacuum contribution disappears from the relative square modulo four at the same charged-top conductor.

The remaining square is the trace of a product of two actual nonvacuum state zero modes, plus an explicit second elementary-symmetric term. This gives a literal mixed-charge and same-charge associativity target for the full charged defect. It does not prove that this target cancels the reflection defect, and it does not omit the secondary contraction needed modulo four.

## Actual relative trace

Use the actual extension and reflection lift from [reflected crossing](charged-reflected-crossing.md):

\[
A=\bigoplus_{c\in\mathbb Z/m}U_{c,0},\qquad
\sigma^2=1,\quad\sigma|_U=r_0,
\qquad h=nm,\quad N=2h.
\tag{1}
\]

Put \(P^\pm=U_{\pm1,0}\), \(H=P^+_h\), and \(D=\dim H\). Choose invariant-form dual bases

\[
u_i\in H,\qquad v^i\in P^-_h,
\qquad B(u_i,v^j)=\delta_{ij}.
\tag{2}
\]

All these top states are primary of weight \(h\). The original selected interchange is unchanged when its semilinear map is normalized to \(\sigma|_{P^+}\).

The single-block trace in [the relative Frobenius identity](charged-relative-frobenius.md) is

\[
\tau_{\rm rel}
=\operatorname{Tr}_H\mathcal R_{h,h}
-\operatorname{Tr}_H\mathcal R_{N,0}.
\tag{3}
\]

The actual two-mode formula gives

\[
\begin{aligned}
\operatorname{Tr}_H\mathcal R_{h,h}
&=(-1)^h\sum_i\operatorname{Tr}_{U_h}
r_0(v^i)_{N-1}(u_i)_{-1},\\
\operatorname{Tr}_H\mathcal R_{N,0}
&=(-1)^h\sum_i\operatorname{Tr}_{U_N}
r_0(v^i)_{-1}(u_i)_{N-1}.
\end{aligned}
\tag{4}
\]

These traces can be taken on the full physical grades \(A_h\) and \(A_N\), with \(r_0\) replaced by \(\sigma\). Each displayed mode product is neutral, while \(\sigma\) exchanges charge \(c\) with \(-c\). Since \(m\) is odd, only charge zero contributes to the trace.

Take the bilinear adjoint of the second degree-zero product in (4). The two primary signs cancel, and its trace becomes

\[
\operatorname{Tr}_{A_N}\sigma(u_i)_{-1}(v^i)_{N-1}.
\]

Finite-dimensional cyclicity between grades \(h\) and \(N\) then gives

\[
\operatorname{Tr}_{A_N}\sigma(u_i)_{-1}(v^i)_{N-1}
=\operatorname{Tr}_{A_h}(v^i)_{N-1}\sigma(u_i)_{-1}
=\operatorname{Tr}_{A_h}\sigma(\sigma v^i)_{N-1}(u_i)_{-1}.
\tag{5}
\]

Thus the two original grades have genuinely been compared:

\[
\boxed{
\tau_{\rm rel}
=(-1)^h\sum_i\operatorname{Tr}_{A_h}
\sigma\bigl(v^i-\sigma v^i\bigr)_{N-1}(u_i)_{-1}.}
\tag{6}
\]

No integral projector or change of the top coevaluation is involved.

## Literal single-grade OPE state

Define the finite inhomogeneous actual state

\[
\boxed{
\Theta=(-1)^h\sum_i\sum_{\ell=0}^{N-1}
\binom{N-1}{\ell}
\left((v^i)_\ell u_i-(\sigma v^i)_\ell u_i\right).}
\tag{7}
\]

Its first summand has charge zero. Its second summand has charge two and vanishes for \(\ell\geq h\), because the charge-two module has no weights below \(h\). Every displayed positive-weight return remains an actual state.

Commute the two modes in (6). Their commutator is \(o(\Theta)\), since the mode-index sum is \(N-2\). In the reverse ordering on \(A_h\), the high mode first lands in the vacuum grade. The opposite-charge part has zero \(\sigma\)-trace: it maps the charge-one top to the charge-minus-one top after reflection. The same-charge part gives

\[
\sum_i\sigma\circ(u_i)_{-1}\circ(\sigma v^i)_{N-1}
=(-1)^h I_{P^-_h}
\tag{8}
\]

on its only possible diagonal charge block. This follows directly from
\((\sigma v^i)_{N-1}x=(-1)^hB(v^i,\sigma x)\mathbf1\)
and the dual-basis identity (2). Therefore

\[
\boxed{\tau_{\rm rel}=\operatorname{Tr}_{A_h}\bigl(\sigma o(\Theta)\bigr)-D.}
\tag{9}
\]

This is a trace of a literal finite state, not a new name for a difference of two base-Gram contractions.

## Zero-mode Ward reduction

There is an additional exact trace relation which can shorten this state without a denominator. Put \(z=h-1\), and let \(w^i=\sigma v^i\). The tensor \(\sum_i u_i\otimes w^i\) is symmetric: it is the coevaluation of the symmetric form \(B(x,\sigma y)\) on \(H\).

For every physical grade \(a\), cyclicity and the actual reflection give

\[
\begin{aligned}
\sum_i\operatorname{Tr}_{A_a}\sigma(v^i)_z(u_i)_z
&=\sum_i\operatorname{Tr}_{A_a}\sigma(u_i)_z(w^i)_z,\\
\sum_i\operatorname{Tr}_{A_a}\sigma(u_i)_z(v^i)_z
&=\sum_i\operatorname{Tr}_{A_a}\sigma(w^i)_z(u_i)_z.
\end{aligned}
\tag{10}
\]

The right sides agree by symmetry of that tensor. The contracted same-charge commutator \(\sum_i[(w^i)_z,(u_i)_z]\) is itself zero. Applying the ordinary mode commutator consequently shows that the state

\[
W=(-1)^h\sum_i\sum_{\ell=0}^{N-1}\binom{h-1}{\ell}
\left((v^i)_\ell u_i-(\sigma v^i)_\ell u_i\right)
\tag{11}
\]

satisfies

\[
\operatorname{Tr}_{A_a}\sigma o(W)=0
\quad\text{for every }a.
\tag{12}
\]

No assertion that \(W\) vanishes as a state or acts trivially is made. Define

\[
\widehat\Theta=\Theta-W,
\qquad
c_\ell=\binom{2h-1}{\ell}-\binom{h-1}{\ell}.
\tag{13}
\]

Then (9) holds with \(\widehat\Theta\) in place of \(\Theta\), and \(c_0=0\), so its largest possible state weight is \(N-2\). Its vacuum component is still exactly \(D\mathbf1\).

This subtraction also preserves the actual integral conductor. For example, if \(\nu=v_2(h)\), the integer polynomial

\[
\sum_\ell c_\ell x^\ell
=(1+x)^{h-1}\bigl((1+x)^h-1\bigr)
\tag{14}
\]

has no terms of degrees below \(2^\nu\) modulo two. This is a support reduction for the retained state; it is not vanishing of its nonvacuum trace.

## Even vacuum contribution

Write

\[
\widehat\Theta=D\mathbf1+\Theta_+,
\qquad
q=\operatorname{Tr}_{A_h}\sigma o(\Theta_+),
\qquad
\alpha_h=\operatorname{Tr}_{U_h}r_0.
\tag{15}
\]

All components of \(\Theta_+\) have positive weight. Equation (9) becomes

\[
\boxed{\tau_{\rm rel}=q+V,\qquad V=D(\alpha_h-1).}
\tag{16}
\]

For the actual permutation base, \(V\) is always even. To prove this, use the cyclic projector over the characteristic-zero field. Every permutation \(r_0g\), \(g\in C_m\), is a reflection with one fixed tensor position and \((m-1)/2\) transpositions. Their graded traces are identical, so the factor \(m\) cancels the projector denominator exactly. With the seed character \(Z_V(q)\),

\[
\boxed{
\alpha_h=[q^0]\,
Z_V(q)Z_V(q^2)^{(m-1)/2}.}
\tag{17}
\]

Modulo two, coefficientwise Frobenius gives \(Z_V(q^2)=Z_V(q)^2\). The inherited integral-character identity \(Z_V=P_V(j)\), together with
\([q^0]P(j)\equiv P(0)\pmod{24}\)
for every integral polynomial, gives

\[
\alpha_h\equiv[q^0]Z_V(q)^m
\equiv P_V(0)^m
\equiv D\pmod2.
\tag{18}
\]

The constant-coefficient identity is an accepted input, recorded for example in [the transfer note](net-gauging-transfer.md). This is a general character calculation, not a VOA-family divisibility test. Hence

\[
\boxed{V=D(\alpha_h-1)\in2\mathbb Z.}
\tag{19}
\]

No divisibility of \(D\) itself is used.

## Same-conductor square and fused return

Take the actual reflection-stable model and top conductor \(\delta\) from [positive-level reciprocity](charged-positive-level-reciprocity.md#one-top-conductor-for-every-grade), over a DVR \(R\) above two. Put \(c=\pi^\delta\). Each term of (7), (11), and (13) contains exactly one dual top insertion. Thus

\[
c\Theta_+\in M,
\qquad
cT_+\in\operatorname{End}_R(M_h),
\qquad
T_+=\sigma o(\Theta_+)\big|_{A_h},
\quad q=\operatorname{Tr}T_+.
\tag{20}
\]

The fixed model supplies this premise without perfectness. A weaker selected operator package may also be used if it supplies the displayed state actions and their conductor on the full grade \(A_h\); the original three-sector trace premise alone is not silently enlarged to that statement.

Since \(V\) is an even integer and \(cq\in R\), equation (16) gives the genuine modulo-four cancellation

\[
\boxed{c^2\tau_{\rm rel}^2\equiv c^2q^2\pmod{4R}.}
\tag{21}
\]

Indeed, \(c^2V^2\in4R\), and \(2c^2Vq\in4R\). No denominator has been added to the original top bound.

The actual reflection also gives

\[
T_+^2=o(\sigma\Theta_+)o(\Theta_+)\big|_{A_h}.
\tag{22}
\]

Define

\[
\mathcal Q_+=\operatorname{Tr}_{A_h}
\bigl(o(\sigma\Theta_+)o(\Theta_+)\bigr).
\tag{23}
\]

The identity \((\operatorname{Tr}T_+)^2=\operatorname{Tr}(T_+^2)+2e_2(T_+)\) gives the exact square decomposition

\[
\boxed{q^2=\mathcal Q_++2e_2(T_+).}
\tag{24}
\]

Both terms have conductor at most \(2\delta\). The zero modes in (23) are kept as a product; the grade \(A_h\) is not replaced by a lowest module space, so an ordinary Zhu product cannot erase its lower and raised returns.

Write \(\Theta_+=\Theta_{0,+}+\Theta_2\) by charge, where the first term has charge zero and no vacuum component, and the second has charge two. Mixed products have nonzero net charge and zero ordinary trace. Thus (23) is also the exact actual two-channel expression

\[
\boxed{
\mathcal Q_+
=\operatorname{Tr}_{A_h}
o(\sigma\Theta_{0,+})o(\Theta_{0,+})
+\operatorname{Tr}_{A_h}
o(\sigma\Theta_2)o(\Theta_2).}
\tag{25}
\]

All neutral nonvacuum and same-charge state returns remain in this formula.

## Full defect and secondary term

Retain exactly \(\Xi\) and \(\Omega\) from the complete [relative Frobenius decomposition](charged-relative-frobenius.md):

\[
E_0/m=\tau_{\rm rel}^2+\Xi+2\Omega.
\]

Equations (16) and (24) give the exact identity

\[
\boxed{
\frac{E_0}{m}
=\mathcal Q_++\Xi+V^2
+2\bigl(\Omega+e_2(T_+)+Vq\bigr).}
\tag{26}
\]

At the same conductor \(c^2=\pi^{2\delta}\), the even vacuum contribution can be removed modulo four:

\[
\boxed{
c^2\frac{E_0}{m}
\equiv c^2\left(
\mathcal Q_++\Xi+2\Omega+2e_2(T_+)
\right)\pmod{4R}.}
\tag{27}
\]

In particular,

\[
\boxed{
c^2\frac{E_0}{m}
\equiv c^2(\mathcal Q_++\Xi)\pmod{2R}.}
\tag{28}
\]

The first missing residue relation is now cancellation of an explicit four-charged fused state trace on a single grade with the original reflection defect. For modulus four, \(\Omega+e_2(T_+)\) must also be retained. The actual stress-square contribution has not disappeared: the positive stress and other nonvacuum pieces remain inside \(\Theta_+\), and (24) retains their elementary-symmetric correction.

## Selected two-block alternative

The full-grade action premise in (20) can be avoided. The following actual operator uses only the neutral and opposite charged top blocks, while keeping exactly the same scalar \(q\).

Let

\[
K=U_h\oplus P^-_h,
\qquad p=N-1,
\]

and define the two diagonal blocks

\[
\boxed{
\begin{aligned}
T_{\rm sel}\big|_{U_h}
&=(-1)^h r_0\sum_i(v^i)_p(u_i)_{-1}-D r_0,\\
T_{\rm sel}\big|_{P^-_h}
&=(-1)^{h+1}\sum_i(v^i)_p r_0(u_i)_{-1}+I.
\end{aligned}}
\tag{29}
\]

The reflection in the second line acts on the neutral intermediate space \(U_N\). The two blocks respectively use the actual paths

\[
U_h\longrightarrow P^+_N\longrightarrow U_h,
\qquad
P^-_h\longrightarrow U_N\longrightarrow P^-_h.
\tag{30}
\]

They require no action of \(\sigma\) on a chosen charged lattice and no same-charge product into a nonzero charge-two sector.

The first trace in (29) is \(\operatorname{Tr}_H\mathcal R_{h,h}-D\alpha_h\). For the second, cyclicity through \(U_N\) and then the actual bilinear adjoint give

\[
\begin{aligned}
\sum_i\operatorname{Tr}_{P^-_h}(v^i)_p r_0(u_i)_{-1}
&=\sum_i\operatorname{Tr}_{U_N}r_0(u_i)_{-1}(v^i)_p\\
&=\sum_i\operatorname{Tr}_{U_N}r_0(v^i)_{-1}(u_i)_p.
\end{aligned}
\tag{31}
\]

Thus its signed trace is \(-\operatorname{Tr}_H\mathcal R_{N,0}+D\), and

\[
\boxed{\operatorname{Tr}_K T_{\rm sel}=q.}
\tag{32}
\]

One may also obtain (29) as the two possible diagonal charge blocks of \(\sigma o(\Theta-D\mathbf1)\), using the unshortened state (7). The reverse same-charge product contributes the \(+I\) by (8). The Ward subtraction (11) has zero total trace, so (32) is the same \(q\) used above; no claim that the two state representatives have the same full operator is required.

For the arithmetic statement, supply finite free neutral and charged lattices for the paths (30), stable under \(r_0\) on the neutral spaces, and suppose the actual three-sector creation and annihilation maps in both orientations are integral. Take \(u_i\) in the positive top lattice and let \(c v^i\) lie in the opposite top lattice, with the same \(c=\pi^\delta\) used for the original kernel bound. Every summand of (29) then contains one controlled dual insertion, and

\[
\boxed{cT_{\rm sel}\in\operatorname{End}_R(K_R).}
\tag{33}
\]

This is supplied by the actual three-sector map construction of [the permutation top lattice](permutation-top-lattice.md#integral-three-sector-construction), with \(c=1\) under its self-dual seed premise. It is also supplied by the fixed reflection-stable extension model, at its existing top conductor. A bound only for the neutral composed maps \(\varepsilon_{a,i}^{(m)}\), or only for the matrices \(\mathcal C_{a,i},\mathcal R_{a,i}\), does not by itself prove the second block of (33): its literal path in (30) must be controlled. No stronger interpretation of that weaker selected bound is made.

Put

\[
\mathcal Q_{\rm sel}=\operatorname{Tr}_K(T_{\rm sel}^2).
\tag{34}
\]

Then

\[
q^2=\mathcal Q_{\rm sel}+2e_2(T_{\rm sel}),
\tag{35}
\]

and both terms have conductor at most \(2\delta\) under (33). Equations (26)–(28) therefore have the equally exact selected form

\[
\boxed{
\begin{aligned}
\frac{E_0}{m}
&=\mathcal Q_{\rm sel}+\Xi+V^2
+2\bigl(\Omega+e_2(T_{\rm sel})+Vq\bigr),\\
c^2\frac{E_0}{m}
&\equiv c^2\bigl(
\mathcal Q_{\rm sel}+\Xi+2\Omega+2e_2(T_{\rm sel})
\bigr)\pmod{4R}.
\end{aligned}}
\tag{36}
\]

Modulo two the remaining target is \(c^2(\mathcal Q_{\rm sel}+\Xi)\). This version is available under the indicated three-sector map premise without integral control of all blocks of the full state operator in (20).

The full fused pair and the selected pair satisfy

\[
\mathcal Q_++2e_2(T_+)
=\mathcal Q_{\rm sel}+2e_2(T_{\rm sel})=q^2.
\tag{37}
\]

Thus a replacement at modulus four must move the elementary-symmetric term with its quadratic trace. The individual quadratic traces are not asserted equal; the selected form does not discard their difference without compensation.

## Boundary of the reflection argument

One can instead use the invariant and anti-invariant charged top combinations \(u\pm\sigma u\). Their actual twined mode traces obey the usual graded cyclicity identities with eigenvalue signs. Expanding those identities into neutral and same-charge terms exchanges the two terms already compared in (5). It reproduces (6)–(9), rather than proving that their difference is zero or even. No division by the invariant projector is justified by this expansion.

The new positive arithmetic fact is (21): the vacuum part of the relative square is removed modulo four at the unchanged top conductor. What remains is the actual relation in (28), and its secondary refinement (27). Neither the common-grade construction nor reflection symmetry proves that relation. No self-dual seed premise, perfect form, independent audit, or VOA-family scan is used. The universal Lin–Pei assertion remains unresolved.
