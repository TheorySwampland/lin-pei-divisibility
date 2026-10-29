# The coupled binary scalar comparison

Fifteenth-batch author derivation, 2026-10-28; awaiting independent review. This record combines the established selected geometry with a new physical left-component normalization and records the coupled source terms that remain. The full scalar VOA evaluator has not been constructed. Work stopped at the requested resource checkpoint; no higher jets or certificates were rerun.

The governing [entry](../ENTRY.md) and [input convention](../input/README.md) are retained. Inputs include the [actual higher normal geometry](binary-higher-normal-overlap.md), [original physical marked rows](binary-higher-physical-cap.md), [opposite-frame comparison](binary-opposite-frame-comparison.md), and [original current/cone construction](q8-current-hasse-comparison.md). The unmarked top-normal quotient never removes a marked half-Hasse return.

## The retained source and a single comparison path

The original coefficient complexes are
\[
C=[S\longrightarrow L_e],\qquad
C^{(2)}=[L_e\xrightarrow{12}L_e],
\]
with the actual two-input product
\[
\mu_0(x\otimes y)=12Y(x,z)y,\qquad
\mu_1(u\otimes y,x\otimes v)=Y(u,z)y+Y(x,z)v.
\tag{1}
\]
Both target degrees remain. All pairings use the original form, including \(B(\omega,\omega)=12n\).

The physical mark identities are literal original-propagator identities:
\[
\pi_0M_q(\epsilon,b)\Omega(\epsilon)
=\epsilon^4\mathbf1\otimes q_b,
\qquad
\pi_0M_H(\epsilon,b)\Omega(\epsilon)
=\epsilon^6\mathbf1\otimes\widehat H_3(b).
\tag{2}
\]
They do not replace the entire unmarked sixth sewing coefficient by \(\widehat H_3\).

The comparison must choose one path through (2). Transporting the left mark before contraction and transporting the already-contracted right mark are related by the original weighted adjoint; their contributions must not be added as independent corrections. The full factors \(T=s'/s\), \(M^{12n}\), the moved left vacuum, both physical coordinate changes, and the parameter Ward scalar phase remain on that same path.

For coordinate conventions, an old-from-new change \(q_{\rm old}=f(q_{\rm new})\) uses the direct \(U(f)\) convention. Its calibration is \(q=r-a r^3/2+\cdots\), which sends \(\omega\) to \(\omega-6na\,\mathbf1\). The parameter face \(q_{\rm old}=q_{\rm new}-\delta b\,H_b\) uses the retained Ward column
\[
\nabla_b=\partial_b-\sum_m[q^{m+1}]H_b(q)L_m+h_b,
\qquad h_b=\frac{12nb^2}{\Delta_b}.
\tag{3}
\]
The point translation remains the actual marked-curve pullback, not an assumed ordinary Hasse exponential on every coefficient module. Its global invariant-vector-field current retains
\[
D_b e=Te-2be-2n\mathbf1.
\tag{4}
\]
In particular, the shorthand \(Te\) at the separated residue-field origin must not be used to discard the other terms of (4) over the family.

## The physical left component through normal order two

The binary family is
\[
y^2+(1+a x+b s x^2+s^3x^3)y=x^3,
\qquad
u=x/y,\quad v=s y/x,\quad uv=s.
\]
On the punctured left component, put \(t=bs\), \(X=u\), and \(Y=1/y\). Through normal order two, its actual equation is
\[
\boxed{Y^2+(aX+1)Y=X^3-tX^2.}
\tag{5}
\]
The attaching section is \((X,Y)=(0,0)\). Translate it to the origin and then apply negation. The resulting coordinates \((\widehat x,\widehat y)\) satisfy
\[
\widehat x=\frac{Y+aX+1}{X^2},\qquad
\widehat y=\frac{\widehat x-t}{X}.
\]
Thus the original marked coordinate is
\[
q_{1,\rm raw}=-X
=-\widehat x/\widehat y+t/\widehat y.
\tag{6}
\]
At \(t=0\), this is the original pointed elliptic identification, including its invariant differential; the extra negation restores its original sign.

Normalize the Weierstrass equation by
\[
\widehat x=\nu^2x+\rho,\qquad
\widehat y=\nu^3y+\nu^2\sigma x+\kappa.
\]
The integral coefficients are
\[
\boxed{
\begin{aligned}
\nu&=1+\frac a9t-\frac{4a^2}{81}t^2,\\
\rho&=\frac13t-\frac a9t^2,\qquad
\sigma=-\frac13t^2,\qquad \kappa=0
\end{aligned}}
\pmod{t^3}.
\tag{7}
\]
The actual physical elliptic parameter is
\[
\boxed{
\bar a=a-\frac{a^2}{9}t+
\left(\frac{5a^3}{81}-\frac23\right)t^2.
}
\tag{8}
\]
Writing \(q=-x/y\), \(w=-1/y\), so \(w(1-\bar a q-w)=q^3\), equation (6) gives
\[
\boxed{
q_{1,\rm raw}
=\frac{\nu^2q+(\rho-t)w}
{\nu^3-\nu^2\sigma q-\kappa w}.
}
\tag{9}
\]
Since \(\rho-t=-2t/3-a t^2/9\), this is exactly the same marked-coordinate normalization as the right component, with the two parameters exchanged. The comparison is therefore an actual geometric mark map, not an inference from its scalar vacuum value.

At source \(a=0\), it gives
\[
\bar a=-\frac23b^2s^2,\qquad
q_{1,\rm raw}
=q-\frac{2bs}{3}w_0(q)-\frac{b^2s^2}{3}q^2+O(s^3),
\tag{10}
\]
and the component Hodge normalization is one through this order. The original elliptic vacuum is constant through normal order two because its nonconstant terms begin in degree three in \(\bar a\).

## The moved physical left vacuum

The established mixed-characteristic projective data, with the source \(a=0\) but the full target retained, give
\[
a'=6+4bs+4b^2s^2,\qquad
b'=b+(6+4\zeta)b^2s+(3+b^3)s^2
\pmod8.
\]
Substituting them and the existing \(s'\) into the actual normalization (8) gives
\[
\boxed{\bar a'=6+2b^2s^2\pmod8.}
\tag{11}
\]
Consequently
\[
c_4(E_{\bar a'})=0,\qquad
\Delta(E_{\bar a'})=5\pmod8
\tag{12}
\]
through the selected normal order. The left normalization's weight-\(12n\) Hodge phase is also one modulo eight there.

Thus the moved left *physical* vacuum factor is constant modulo eight through normal order two, not merely the raw elliptic factor before normalization. When it multiplies the actual quarter-bounded \(s^4q_b\) row, its omitted variation is even-primal.

This does not determine the entire nonconstant left marked operator. The full composition of the source inverse of (9), the projective left node map, and the target map (9), through point coefficients \(f_1,f_2,f_3\) and normal order two, has not yet been substituted into the marked weighted adjoint. Boundary and scalar constancy alone do not supply that mark comparison.

## Primal vacuum rows are not scalar multipliers of the divided mark

The established first scalar normal coefficient has the actual primal representative
\[
W_1=
\frac{a^2b}{\Delta_a}\omega\otimes\mathbf1
+\frac{ab^2}{\Delta_b}\mathbf1\otimes\omega
-36nab(\Delta_a^{-1}+\Delta_b^{-1})
\mathbf1\otimes\mathbf1.
\tag{13}
\]
The bounded cubic scalar row likewise has an original primal Ward representative \(N_3\), with its moved-\(a\), \(F_1\), and Hodge terms retained. The achieved comparison
\[
N_3+Q_3\equiv(b+2b^4)\nabla_b\mathbf1
\pmod{(4,b^7)}
\tag{14}
\]
is a comparison of actual evaluator rows at its stated precision.

These rows live in the unmarked absolute vacuum source. Their scalar evaluations cannot simply be multiplied into \(q_b\). A placement into the marked source must use the actual operator in (2), together with its current commutators and coefficient-cone maps. That full placement remains part of the coupled comparison. No current homotopy is inferred from the equality of scalar values in (13)–(14).

## The retained coupled cochain

The child record [binary-coupled-overlap-cochain.md](binary-coupled-overlap-cochain.md) constructs bounded relation-level rows using the actual endpoint transport and original cone. It identifies two concrete obstructions to collapsing all maps to one scalar transport.

First, the sixth endpoint factor is a transport between different moving CM frames. If its first value is
\[
k=-3^{2n+1},
\]
the next endpoint in a square relation carries the corresponding inverse factor; one must not apply the same constant \(k\) twice. Nevertheless a naive integral Teichmüller lift of the residual parameter filler has an actual square row of the form
\[
j_L\!\left(r(1+k)s^6\Delta^3\widehat H_3\right)
\tag{15}
\]
in the child's fixed convention. Its coefficient is \(2r\) modulo four. The resulting \(2\widehat H_3\) component is not removed merely because the separate \(k-1\) frame correction is a multiple of the primal \(4\widehat H_3\). A compatible central filling and the other physical faces are required.

Second, the left weighted adjoint reverses composition order. If one prematurely writes the collapsed transport as \(W_g=K_gB_gA_g\), with \(B_g\) the right action and \(A_g\) the left weighted adjoint, its product defect is, in the stated child convention,
\[
\boxed{
K_{gh}B_g
\bigl[A_g,(g^*B_h)(g^*A_h)\bigr].
}
\tag{16}
\]
The accepted residual leading row on the normal-four mark is
\[
r^2t^2\,b\,s^6Tq_b.
\tag{17}
\]
This is an actual marked/current commutator. It is not a scalar-equivalence criterion. The original two-leg source must supply its coherence with the opposite and auxiliary current endpoints.

Equations (15)–(17) are retained components of the coupled comparison, not a claim that the complete total cocycle has already been computed or made zero. The nonconstant left marked placement described after (12) still has to be included before such a conclusion.

The child records the remaining relation in the original source as
\[
\boxed{
Z(g,h)=\mathcal C(g,h)+J_g+G_gJ_h-J_{gh},
}
\tag{17a}
\]
where the specified parameter/endpoint component is
\[
\mathcal C(g,h)=
j_L\!\left(
([r]+K_{6,g}[t]-[r+t])s^6\Delta^3\widehat H_3
\right).
\tag{17b}
\]
Here \(J_g\) denotes the other retained current/mark correction rows in that source convention. The missing assertion is an actual degree-two full-current filling of \(Z(g,h)\), with the divided elliptic-current input and all opposite and auxiliary endpoints. Neither the formula nor the scalar value of its components supplies that filling.


## The regular endpoint and the two dyadic branches

The actual coefficient-cone relocation remains
\[
d(\mathbf1_S\otimes y_{6,S})
=\mathbf1_L\otimes y_{6,S}
-\mathbf1_S\otimes y_{6,L},
\qquad y_6=4\widehat H_3\in S.
\tag{18}
\]
Both degree-one product images are the same regular target \(y_6\). Relocating the row does not annihilate that endpoint.

The original CM conductor and its marked cap retain both observations:
\[
12\chi\bmod2R=na_n^2,\qquad
6\chi\bmod2R=\frac n2a_n^2
\quad(n\equiv2\pmod4).
\tag{19}
\]
The second observation is carried by the actual bounded family-Hasse source, not by iteration of the first derivative or division by \(n\). The CM order is not replaced by its four normalized branches, and its transverse drift remains.

The selected scalar detector quotient removes only a degree-zero unmarked addition \(s^6H\). It does not remove the marked \(s^6\widehat H_3\) return, the cochain rows (15)–(17), or the regular target in (18).

## Exact remaining work

The positive opposite germ, its translation/parameter faces, the Hodge/node factors, the first physical cap calibration, the primal scalar rows, and the physical left vacuum normalization are available at their recorded precision.

What remains is the nonconstant physical left marked adjoint through drops zero, one and two, placed on the same original path as (2); its combination with the right current return, moving parameters and auxiliary endpoints; and the resulting central/pair coherence in the two-input cone. Only after that source comparison can one ask whether its regular scalar evaluator annihilates the selected class. Neither an integral scalar VOA evaluator nor selected divisibility has been proved in this batch.
