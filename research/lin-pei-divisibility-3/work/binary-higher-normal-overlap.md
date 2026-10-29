# The higher binary normal overlap

Fourteenth-batch author construction, 2026-10-28; awaiting independent review. The new geometric result is the actual physical opposite-mark transport through the precision acting on the quartic divided insertion. After the right component is normalized as an elliptic curve, the remaining positive coordinate germ is the identity modulo eight through normal order two, point degree five, and elliptic degree four. The point translation, parameter Ward displacement, full Hodge multiplier, and regular endpoints remain.

The [entry](../ENTRY.md) and [input convention](../input/README.md) govern this task. The moving binary family, its coefficient torsion, original Hodge frame, first normal scalar row, and rank64-lift obstruction are inputs from [lifted-binary-separating-source.md](lifted-binary-separating-source.md) and [binary-lifted-overlap.md](binary-lifted-overlap.md). No fixed characteristic-zero quaternion fiber, perfect cap, integral full sixth coefficient, or scalar VOA evaluator is assumed.

## The achieved finite transport

Work at two, with \(\zeta^2+\zeta+1=0\), and put \(\theta=1+2\zeta\), so \(\theta^2=-3\). Use the actual binary family
\[
y^2+(1+a x+b s x^2+s^3x^3)y=x^3
\]
and its original Hodge basis
\[
\omega_1=\frac{dx}{2y+h},\qquad
\omega_2=\frac{s x\,dx}{2y+h},\qquad
\lambda=\omega_1\wedge\omega_2.
\tag{1}
\]
The full lifted target \((a',b',s')\) is retained. Only the source is restricted to \(a=0\) in the calculation below.

Let \(q\) be the canonical good coordinate on the normalized right elliptic component, and let \(\bar b'\) be its actual normalized parameter. For the \(r=1\) quaternion branch, the result is
\[
\boxed{
\bar b'-b=(3-b^3)s^2,\qquad
\tau=-\theta s-bs^2
}
\tag{2}
\]
modulo \((8,b^5,s^3)\). With the old-from-new pullback convention, the physical right coordinate is
\[
\boxed{
q_{\rm old}
=\mathsf T_\tau\!\left(q-(\bar b'-b)H_b(q)\right)
}
\tag{3}
\]
through point degree five, at the same coefficient precision. Here \(\mathsf T_\tau\) is an actual elliptic group translation and \(H_b\) is the original meromorphic Ward lift. After these two actual faces are retained, the remaining positive formal coordinate germ is the identity. This statement does not discard either face.

The right elliptic normalization contributes Hodge phase one modulo eight through this order, for weight \(12n\). The original Ward scalar phase
\[
h_b=\frac{12nb^2}{\Delta_b},\qquad \Delta_b=b^3-27
\tag{4}
\]
is still present in the parameter transport. The full genus-two multiplier \(M^{12n}\) and smoothing unit \(T=s'/s\) are not replaced by one.

These orders are precisely the opposite positive-coordinate orders acting on the weighted \(s^4q_b\) insertion through normal degree six. The boundary germ for the separate \(s^6\widehat H_3\) endpoint is retained independently. No assertion is made about arbitrary higher state weights or an integral scalar genus-two evaluator.

## The higher moving-base input

The actual higher projective coefficients are saved in [binary-higher-projective-jet.md](binary-higher-projective-jet.md), with [script](binary-higher-projective-jet.py) and [coefficient data](binary-higher-projective-jet.json). They are computed on
\[
\mathcal B/(8,\mathfrak m^{12},s^7),
\qquad
\mathcal B=W(\mathbb F_4)[[a,b,s]],\quad
\mathfrak m=(2,a,b,s).
\tag{5}
\]
The whole \(a\)-variable remains in the solve and in the moved target. This is a stable coefficient ring, unlike the naive modulo-four lift of the residual rank64 ideal.

The computation retains all projective columns, \(a',b',s',T,M\), and the composed central map. Its curve identities, fourth-power identities and Hodge cocycle checks passed. On the source \(a=0\), the recorded multiplier has, in the retained total degrees,
\[
M^{12}
=1+4b^2s^2+(4b+2b^4)s^4+
(4+4\zeta+4b^3)s^6\pmod8.
\tag{6}
\]
In particular the selected weight-\(12n\) Hodge contacts are \(2n\) at \(b^4s^4\) and \(4n\) at \(b^3s^6\), modulo eight. These are contacts in the full multiplier, not replacements for its other terms.

The exact node map remains
\[
u_{\rm old}=u\chi,\qquad
v_{\rm old}=\frac{v}{T\chi},\qquad uv=s',
\tag{7}
\]
with the original \(T^{-2},T^{-3},T^{-4}\) factors inside \(\chi\). The opposite-mark calculation uses that full map before source specialization.

## The actual right elliptic normalization

The raw node coordinate is not yet the canonical physical mark away from the boundary. This distinction accounts for the first mixed-coordinate term isolated in the preceding work.

Put \(t=a s\). On the punctured right branch, set \(X=-v,Y=-Q\), where \(Q\) is the original node unit. Through normal order two, the actual equation is
\[
(1-t/X)Y^2+(bX+1)Y=X^3\pmod{s^3}.
\tag{8}
\]
The omitted term is the original \(u^3Q^3\) term, which begins in normal order three on this punctured branch.

Set
\[
Z=X-t,\qquad \mathsf Y=(1-t/X)Y.
\]
Then (8) becomes the integral Weierstrass equation
\[
\boxed{
\mathsf Y^2+(bZ+1+bt)\mathsf Y
=Z^3+2tZ^2+t^2Z
}
\pmod{s^3}.
\tag{9}
\]
No power of two is divided.

The actual attaching section is \(P_t=(-t,-1)\); its inverse is \((-t,0)\). Translating by that inverse gives
\[
\widehat x=-t-\mathsf Y/X^2,\qquad
\widehat y=-t/X-\mathsf Y/X^3.
\]
Consequently
\[
-\widehat x/\widehat y=-X=v.
\tag{10}
\]
Thus \(v\) is still the good marked coordinate after the actual translation, now on the general Weierstrass model (9). The invariant differential of (9) equals the right specialization of (1). This fixes the marked point and Hodge frame before the next normalization.

Normalize (9) by
\[
\widehat x=\upsilon^2x+\rho,\qquad
\widehat y=\upsilon^3y+\upsilon^2\sigma x+\kappa.
\]
The integral solution through \(t^2\) is
\[
\boxed{
\begin{aligned}
\upsilon&=1+\frac b9t-\frac{4b^2}{81}t^2,\\
\rho&=-\frac23t-\frac b9t^2,\\
\sigma&=-\frac13t^2,\qquad
\kappa=0
\end{aligned}}
\pmod{t^3}.
\tag{11}
\]
Substitution in the general Weierstrass coordinate-change equations makes \(a_2,a_4,a_6\) zero and \(a_3=1\). The resulting elliptic parameter is
\[
\boxed{
\bar b=b-\frac{b^2}{9}t+
\left(\frac{5b^3}{81}-\frac23\right)t^2.
}
\tag{12}
\]
All displayed denominators are dyadic units.

Let \(q=-x/y\) and \(w=-1/y\) on the normalized \(E_{\bar b}\), so
\[
w(1-\bar bq-w)=q^3.
\]
The actual physical coordinate comparison is
\[
\boxed{
v=\frac{\upsilon^2q+\rho w}
{\upsilon^3-\upsilon^2\sigma q-\kappa w}
=\upsilon^{-1}q+\rho\upsilon^{-3}w
+\sigma\upsilon^{-2}q^2
}
\pmod{t^3}.
\tag{13}
\]
This is a positive integral formal coordinate. It is not a chosen scalar gauge or a Hasse exponential.

In the overlap calculation, (11)–(13) are applied to the target with \(t'=a's'\), not with \(a'=0\). The physical opposite coordinate is therefore the literal composition of the raw node map (7) with the target map (13). This retains precisely the moved-component correction which a raw-node substitution misses.

## Cancellation of the first raw coordinate face

For orientation, the first raw mixed germ on source \(a=0,r=1\) is
\[
v_{\rm old}
=v+\theta s\left(-1+\frac{7b}{9}v+\frac{2v^3}{3R_b(v)}\right)
+O(s^2),
\tag{14}
\]
where
\[
R_b^2+(bv-1)R_b+v^3=0,\qquad R_b(0)=1.
\]
Removing the actual first-order point translation by \(-\theta s\) leaves
\[
J(v)=-\frac{2\theta b}{9}v-\frac{4\theta}{3}\frac{v^3}{R_b(v)}.
\tag{15}
\]
This was a valid raw frame face, but not the full physical opposite germ.

At the moved target, \(t'=-2\theta s+O(s^2)\). The first coefficient of (13) is exactly \(-J\). Thus the actual right-Weierstrass normalization cancels (15). Simultaneously, (12) cancels the first normal motion of the raw \(b'\). The normalized physical parameter starts moving in normal degree two. Both cancellations precede any claim about a current evaluator.

## The translation and Ward face

On the original \(E_b\), put
\[
D(q)=1-bq-2w(q),\qquad
\Delta_b=b^3-27.
\]
The elliptic group law gives the integral expansion
\[
\boxed{
\mathsf T_\tau(q)
=q+\tau D(q)-\tau^2(3q^2+bw(q))+O(\tau^3).
}
\tag{16}
\]
For example, the second coefficient follows from
\(D^2q+bDq=-2D(w)\) and \(D(w)=3q^2+bw\); the right side of (16) is integral without adjoining a divided ordinary connection on all state modules.

The original meromorphic Ward lift is
\[
\boxed{
H_b(q)=
\frac{9xq+5b^2q+6bq/x-6b}{\Delta_b},
\qquad x=q/w.
}
\tag{17}
\]
The old-from-new parameter comparison has sign
\[
q_{\rm old}=q_{\rm new}-(\bar b'-b)H_b(q_{\rm new})+\cdots.
\]
Since the normalized parameter displacement begins in \(s^2\), only this first Ward coefficient is needed for the positive germ through normal order two. Its scalar phase (4) is not discarded.

Substituting the actual projective coefficients, target node unit, and (11)–(17) gives (2)–(3). The Laurent pole in the second raw opposite coefficient cancels against the parameter Ward term. The constant remainder fixes the second point-translation coefficient \(-bs^2\). Every remaining positive coefficient through \(q^5\) is zero modulo eight at \(b\)-degree at most four.

This is a comparison of actual geometric coordinate maps. It does not state that the translation current, the Ward parameter current, or their regular endpoint is zero.

## The other quaternion branch and Hodge phase

The result preserves the two characters needed for the second-Hasse test. For \(k^3=1\), the actual curve scaling
\[
x_{\rm old}=k^2x,\qquad y_{\rm old}=y
\]
has
\[
(a,b,s)\longmapsto(k^2a,b,ks).
\]
It fixes the right node coordinate exactly and has weight-\(12n\) Hodge multiplier one. It also fixes \(t=a s\), so it preserves the normalization (11)–(13).

Conjugating by this scaling, with \(r=k^2\), gives
\[
\boxed{
\bar b_r'-b=r(3-b^3)s^2,\qquad
\tau_r=-\theta r^2s-rbs^2
}
\tag{18}
\]
at the same precision. The remaining positive germ is again the identity. Thus the \(r\) and \(r^2\) channels are not merged.

The right normalization unit on the moved target has
\[
\upsilon
=1-\frac{2\theta b}{9}s-\frac{2b^2}{27}s^2+O(s^3).
\]
Hence
\[
\boxed{\upsilon^{-12n}\equiv1\pmod8}
\tag{19}
\]
through this order, for every integer \(n\). The full genus-two multiplier (6), the smoothing powers \(T^4,T^6\), and the Ward scalar phase remain independent retained factors.

The companion [opposite-frame comparison](binary-opposite-frame-comparison.md) retains the actual new-to-old factors. In particular the sixth-order endpoint has boundary factor
\[
T_0^6M_0^{-12n}
=u_0^{12n+6}=-3^{2n+1}.
\tag{20}
\]
Its difference from one is divisible by four with odd quotient. The resulting primal \(4\widehat H_3\) correction and its regular target-degree-one endpoint therefore remain even though the positive germ in (3) is trivial to the selected precision.

## Exact finite execution and its scope

The new [opposite-mark script](binary-opposite-normal-jet.py) reads the saved actual [projective coefficient data](binary-higher-projective-jet.json). It uses only the Python standard library and was executed as

    uv run python research/lin-pei-divisibility-3/work/binary-opposite-normal-jet.py

The [output](binary-opposite-normal-jet.json) retains the raw and normalized first and second opposite coefficients, the normalized parameter displacement, the point translation, and the Hodge phase.

The calculation works modulo eight, \(b^5\), and \(s^3\), and reports point coefficients through degree five, retaining the intermediate negative powers. It verifies:

* the actual target node equation at the retained orders;
* the full modulus-eight precision of every projective coefficient used after the normal shifts;
* that the normalized first row is exactly actual point translation;
* that the normalized elliptic parameter has no first normal displacement;
* cancellation of the remaining positive germ, including its Laurent pole;
* the right Hodge phase (19).

The point-series workspace extends to degree fourteen, beyond the output degree needed after the bounded Laurent shifts. No residual rank64 ideal is used as a mixed-characteristic lift. The source specialization \(a=0\) is made only after the full moved target has been kept.

## The cubic scalar and original physical row

The higher central calculation also supplies actual scalar information at the next odd normal order. With \(F=F_0+sF_1+s^2F_2+s^3F_3+\cdots\) in the original Hodge frame, the source \(a=0\) satisfies
\[
2F_3=A_3\,\partial_bF_0-B_2\,\partial_aF_1-H_3F_0,
\tag{21}
\]
where \(A_3=[s^3]b'\), \(B_2=[s^2]a'\), and \(H_3=[s^3]M^{12n}\). There is no \(F_2\) contribution: its potential coefficients vanish by the exact first central jet. The finite data give
\[
A_3=4b+6b^4,\qquad B_2=H_3=0\pmod8
\]
in the selected elliptic range. Consequently the actual coefficients through \(b^6\) are integral and
\[
[b^3]F_3=2na_n^2,\qquad [b^6]F_3=na_n^2\pmod4.
\tag{22}
\]
The moved-parameter and Hodge terms in (21) remain; (22) is not a claim that \(F_3=0\).

The [higher physical cap comparison](binary-higher-physical-cap.md) retains the original weight-three row and its integral primal correction. At the stated finite precision, the difference from the contribution \(-C_3^{\rm node}\) in \(\epsilon=-s\) is the evaluation of
\[
\mathbf1\otimes(b+2b^4)\nabla_b\mathbf1.
\tag{23}
\]
Its original scalar phase is included. This comparison does not replace the unknown canonical \(F_6\) by the marked half-Hasse return.

## The selected quotient retains the marked sixth-order return

The selected scalar obstruction does not require integral coefficients of the entire actual sixth normal row. Let
\[
\delta_gF=F(a',b',s')-M_g^{12n}F(a,b,s).
\]
Use the noncentral defects only through normal degree four and the central involution defect through degree six:
\[
\boxed{
\operatorname{Def}_{\rm sel}(F)
=\bigl(\delta_{g_1}F\bmod s^5,\ \delta_{g_\zeta}F\bmod s^5,\ \delta_\iota F\bmod s^7\bigr).
}
\tag{24}
\]
For any coefficient \(H(a,b)\), including a fractional one,
\[
\boxed{\operatorname{Def}_{\rm sel}(s^6H)=0.}
\tag{25}
\]
The noncentral rows cannot see degree six. For the center, the actual boundary data are \(a'=a,b'=b,T_0=-1,M_0^{12n}=1\), so the two sixth-order terms cancel exactly before arithmetic reduction. Thus no bounded denominator for the genuine primary-six or lower-primary-derivative contribution to \(F_6\) is required.

There is a legitimate two-term evaluated detector quotient
\[
[\text{canonical vacuum scalar jets}\longrightarrow
 \text{retained defect rows}]
\big/
[s^6H\longrightarrow0].
\tag{26}
\]
The original generic current/sewing evaluator may be composed with this quotient; its current boundaries still evaluate to zero. The companion physical note retains the original \(\Omega_6\) representative as a kernel source. This is an evaluation pushout, not a claim that these VOA states are current boundaries or an integral replacement of their cap.

The quotient (26) is made only in the degree-zero canonical vacuum coefficient observation. It does **not** quotient the group-cochain target or the actual marked \(s^6\widehat H_3\) return. The latter comes from the divided quartic insertion and still carries its opposite-leg, scalar, moving-parameter, and regular target-degree-one endpoints. All \(F_5\) and lower moving terms also remain.

## The remaining source comparison

The previously missing bounded positive opposite germ has now been supplied at the required selected precision. Its actual translation and parameter faces, the normalization (11), the Hodge factors, and the frame corrections must be used together. The earlier isolated raw \(J\) face is not the complete physical right transport.

The current branches retain the complete quartic return, its coefficient-cone corrections and the marked half-Hasse endpoint. This note does not prove that their coupled scalar extension vanishes or construct the integral scalar VOA Hodge evaluator. It supplies the new geometric input and an exact detector quotient that avoids the false stronger requirement of full physical sixth-coefficient integrality.
