# The actual endpoint extension and its translation bar obstruction

Research date: 2026-10-28. These are author derivations awaiting independent review. The unit [entry](../ENTRY.md) was read in full. The [integral sphere extension comparison](finite-sphere-period-saturation.md), [conditional unscaled period theorem](unscaled-selected-period.md), and [strict secondary current comparison](incoming-secondary-quadratic-coherence.md) are inputs.

The current construction does not supply a finite divided-translation lift of a nonzero selected character. A direct calculation below identifies the two additional cochains that an equivariant derived-current construction must furnish. A concrete tensor product of two accepted PBW stress detectors then gives a physically graded, finite-torsion sphere character for which the second distribution cannot exist. This is a source limitation, not a counterexample to the holomorphic Lin–Pei problem.

## The original normalized extension

Fix an actual character
\[
\chi:H_1(C_\bullet^{\mathrm{sp}}(S;S^\vee,S))\longrightarrow M
\]
and its creation-normalized extension
\[
E_\chi=(S\otimes_R M)\oplus S,
\qquad
Y_{E_\chi}(a,z)=
\begin{pmatrix}Y(a,z)&\xi(a,z)\\0&Y(a,z)\end{pmatrix}.
\]
The cocycle is the one recovered from the original current character; it is not replaced by the secondary cap. Assume its actual stress defect is zero, so the extension has physical grading. Write
\[
U(t)=\sum_{j\ge0}T^{[j]}t^j,
\qquad U(-t)U(t)=1.
\]
All following expressions may instead be read modulo terms of total parameter degree greater than the specified finite order \(J\). The parameter has degree \(-1\), so a coefficient of \(t^j\) is an actual map raising physical grade by \(j\).

## The actual translation cochain

For a degree-compatible module cocycle define
\[
\rho_t\xi(a,z)=U(-t)\xi(a,z+t)U(t),
\qquad
\rho_tB=U(-t)BU(t).
\tag{1}
\]
The translated fields are actual module fields: the original state Hasse automorphism gives
\[
Y_E(a,z+t)=Y_E(U(t)a,z).
\]
Thus their full Borcherds, unit and state Hasse identities remain. Moreover
\(U(-t)Y(a,z+t)U(t)=Y(a,z)\), so (1) preserves the ordinary cocycle identities. All degree shifts are retained during this calculation. It is not an assertion that each transported cocycle separately has zero stress defect in the original frame.

Put
\[
(dB)(a,z)=Y(a,z)B-BY(a,z).
\]
For a proposed endpoint action
\[
D(t)=\begin{pmatrix}U(t)&A(t)\\0&U(t)\end{pmatrix},
\qquad B(t)=U(-t)A(t),
\]
its exact covariance condition is
\[
\boxed{dB(t)=\xi-\rho_t\xi.}
\tag{2}
\]
This follows by multiplying the upper-right block of
\(D(t)Y_E(a,z)=Y_E(a,z+t)D(t)\) by \(U(-t)\). In particular, an equivariant map of coefficient bar complexes does not prove (2) for an independently supplied \(\xi\).

Both \(\xi\) and \(\rho_t\xi\) are creation-normalized. Taking their mode \(-1\) on the vacuum in (2) forces
\[
\boxed{B(t)(v)=v_{-1}b(t),\qquad b(t)=B(t)\mathbf1.}
\tag{3}
\]
Write \(C_b(v)=v_{-1}b\). The required cochain is therefore a series of actual states
\(b_j\in S_j\otimes M\), with
\[
dC_{b(t)}=\xi-\rho_t\xi.
\tag{4}
\]
If \(t(t)=D(t)e-e=\sum_{j>0}t_jt^j\), then
\[
t(t)=U(t)b(t),\qquad
A_j(v)=\sum_{\ell=1}^j(T^{[j-\ell]}v)_{-1}t_\ell.
\tag{5}
\]
The first coefficient is fixed by the original extension:
\(b_1=t_1=L_{-1}e\). It is not a freely selectable group cochain.

## An original sphere-cycle formula for every obstruction coefficient

Equation (4) can be evaluated without replacing the original sphere source by an ordinary current Lie complex. Let \(a,v\) be homogeneous, let \(m\in\mathbb Z\), and put
\[
k=\operatorname{wt}(a)-m-1+\operatorname{wt}(v),
\qquad \eta\in S_{k+j}^{\vee}.
\]
For \(r+h+\ell=j\), set
\[
q_{r,h,\ell}
=[a;m-h;\eta T^{[r]};T^{[\ell]}v].
\]
Every term has total physical degree zero with its literal original dual. Define the actual normalized cycle
\[
\boxed{
\Omega_j(a,m;\eta,v)
=\sum_{r+h+\ell=j}(-1)^{r+h}\binom mh
\bigl(q_{r,h,\ell}-\mathsf H(dq_{r,h,\ell})\bigr).
}
\tag{6}
\]
Every summand is closed by the original creator identity. The coefficient formula for (1) gives exactly
\[
\boxed{
\eta\bigl([t^j]\rho_t\xi(a,z)_m v\bigr)
=\chi([\Omega_j(a,m;\eta,v)]).
}
\tag{7}
\]
Here the mode of the transformed field is taken after expanding \(z+t\); its coefficient is the literal integer \((-1)^h\binom mh\), also for negative \(m\). Thus a covariance state \(b_j\) must satisfy
\[
\boxed{
\eta\bigl(a_m(v_{-1}b_j)-(a_mv)_{-1}b_j\bigr)
=-\chi([\Omega_j(a,m;\eta,v)])
}
\tag{8}
\]
for every original state, mode and dual. This is a linear system with an explicitly specified original source on its right side. No scalar cap or newly assigned character enters it.

On the vacuum rows \(v=\mathbf1\), \(m\ge0\), formula (6) simplifies to an actual sum of the original endpoint cycles:
\[
\boxed{
\Omega_j(a,m;\eta,\mathbf1)
=(-1)^j\sum_{h=0}^{\min(j,m)}\binom mh
Q(a,m-h;\eta T^{[j-h]}).
}
\tag{9}
\]
Consequently
\[
a_mb_j=(-1)^{j+1}\sum_{h=0}^{\min(j,m)}\binom mh
T^{[j-h]}(a_{m-h}e).
\tag{10}
\]
These are actual state equations, rather than equalities after a physical cap. The companion endpoint-integration derivation reconstructs the full covariance from the vacuum rows by the integral iterate identity; (6)–(8) also give its direct all-mode form.

## The additional group-bar face

Even after (4) has been solved, the distribution law is the separate equation
\[
\boxed{b(t+u)=b(u)+U(-u)b(t).}
\tag{11}
\]
Indeed the upper-right block of \(D(t)D(u)=D(t+u)\), multiplied by \(U(-t-u)\), gives (11). Equivalently,
\[
\boxed{t(t+u)=t(t)+U(t)t(u),\qquad
T^{[i]}t_j=\binom{i+j}{i}t_{i+j}\quad(i,j>0).}
\tag{12}
\]
All these identities are interpreted only through total parameter degree \(J\) when a finite lift is sought.

The precise extra group-bar defect of chosen covariance primitives is
\[
c(t,u)=b(t+u)-b(u)-U(-u)b(t).
\tag{13}
\]
Equation (4), together with \(\rho_{t+u}=\rho_u\rho_t\), implies
\[
dC_{c(t,u)}=0.
\]
Thus every coefficient of (13) is an actual vacuum-like state representing an original module map
\[
\mathcal V_j(M)
=\operatorname{Hom}^{j}_{S}(S,S\otimes M)
\hookrightarrow S_j\otimes M.
\tag{14}
\]
The coefficient is not an arbitrary scalar. The next additive bar differential of (13) is zero. Changing the covariance primitive by a polynomial with coefficients in (14) changes (13) by its actual group coboundary. The coefficient of degree one must stay fixed because \(D_1=L_{-1}\) is prescribed.

This gives the exact two-stage derived obstruction. First, every coefficient of \(\rho_t\xi-\xi\) must be a mode coboundary with the normalized primitive (3). Second, the resulting group-bar class (13) must be removable by the permissible vacuum-like states (14). A strict source bar map by itself supplies neither of these primitives for the fixed character.

Physical grading restricts the possible second-stage coefficient: if \(w\in\mathcal V_j(M)\), then \(L_0w=0\) because the corresponding module map commutes with \(L_0\), while physical grading gives \(L_0w=jw\). Hence
\[
j\mathcal V_j(M)=0.
\tag{15}
\]
This explains why the new group faces occur at residue-characteristic degrees. Through order \(J<p\), the ordinary formula \(D_j=L_{-1}^j/j!\) is legitimate and solves the problem. It supplies no order-\(p\) or higher lift.

## Injective coefficients do not remove a source relation

Replacing \(M\) by an injective coefficient module can make some divisibility equations solvable. It cannot remove a relation obtained by an integral linear combination of (8) and (12) whose left side is identically zero and whose right side is a nonzero value of the original \(\chi\). Such a nonzero value remains nonzero under an injective coefficient embedding.

The first dyadic equation already has this form. On a source with \(S_1=0\), one has \(t_1=0\) and \(2t_2=0\). If the original physical Gram map is divisible by two, then
\[
\beta_2(t_2)=(\beta_2/2)(2t_2)=0
\]
for every coefficient module. The original mode-three covariance equation is
\(\beta_2(t_2)=-3s\), with \(s(a)=a_1e\). At a dyadic place it therefore forces \(s=0\). A nonzero original \(s\) cannot be repaired by passing to \(K/R\).

## A narrow actual source detector

The preceding failure can occur for a genuine physically graded sphere character, so it is not merely a hypothetical deficiency of a chosen bar resolution. This example is used only to rule out an automatic lift theorem based on the supplied integral module identities.

Let \(R\) be dyadic and let
\[
S=\mathcal V_{24,R}\otimes_R\mathcal V_{48,R}
\]
be the tensor product of two universal integral Virasoro seeds. Denote the two conformal states by \(\omega_1,\omega_2\), so the total conformal state is \(\omega=\omega_1+\omega_2\). Use the actual PBW deformation modules from [the accepted stress detector](hasse-generator-period.md#a-pbw-deformation-that-detects-the-class), over
\[
A=(R/2R)[\varepsilon]/(\varepsilon^2).
\]
For each factor its deformed module is free over \(A\), and its Virasoro zero mode is shifted by \(\varepsilon I\). Tensor the two actual VOA modules over \(A\), using the same \(\varepsilon\). The total zero-mode shift is \(2\varepsilon I=0\). Thus this tensor module is physically graded, while
\[
(\omega_1)_1e=\varepsilon e,
\qquad
(\omega_2)_1e=\varepsilon e,
\qquad
(\omega_1+\omega_2)_1e=0.
\tag{16}
\]
Reduction modulo \(\varepsilon\) is \(S\otimes R/2R\), and multiplication by \(\varepsilon\) identifies the kernel with that same module. Pulling this extension back along \(S\to S\otimes R/2R\) gives an actual integral extension
\[
0\longrightarrow S\otimes R/2R\longrightarrow E\longrightarrow S\longrightarrow0.
\]
The accepted sphere-extension comparison produces its genuine character \(\chi\). It satisfies
\[
\chi(Q(\omega_1,1;\varphi_0))
=\chi(Q(\omega_2,1;\varphi_0))=1,
\qquad \chi(q_\omega)=0.
\tag{17}
\]
Its actual original weight-two Gram matrix is
\[
\begin{pmatrix}12&0\\0&24\end{pmatrix}.
\]
Since \(S_1=0\), the preceding dyadic relation makes a second distribution impossible. The same conclusion holds after every injective coefficient embedding of this character.

The finite source can be described exactly here. Weight-two strong generation and the accepted original Griess relation give an upper bound \((R/2R)^2\) for sphere \(H_1\); the two separate PBW detectors detect its two generators independently. Hence
\[
H_1\cong(R/2R)^2,\qquad
H_{\mathrm{phys}}\cong R/2R,
\]
while the nonzero physical character (17) has no order-two lift. The seed is not asserted to be strongly rational or holomorphic. This is no counterexample to Lin–Pei divisibility and supplies no character of an eligible target.

## Remaining selected input

Equations (6)–(13) keep the original character fixed and give its exact derived-current and additive-bar obstruction. They do not construct the still missing selected character or show that its obstruction vanishes. A successful incoming derived comparison must provide actual states solving (10) and (12), or the equivalent all-mode system (8), for that same character through
\[
J=p^s>n,\qquad s\ge k+v_p((n-1)!),\qquad p^kH=0.
\]
No original dual conductor is replaced, and none of the inherited \(n/2\), \(12n\), \(\alpha\), selected weighting or opposite endpoint is rescaled by this construction. The relative cap-kernel primitive remains a different operation. The universal divisibility problem remains unresolved.
