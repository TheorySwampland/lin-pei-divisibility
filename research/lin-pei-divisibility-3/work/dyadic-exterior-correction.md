# Exterior correction of the holomorphic circle relation

Research date: 2026-10-28. The residual coefficient \(2n\binom D2\bmod4\) has an actual exterior carrier: the negative flip module of the original tensor VOA, with its inherited physical grading and pairing. The full holomorphic circle witness lifts to this module only after adding a specified two-state contact. That contact has an exact finite trace in lower seed grades, supported on even mode shifts.

This is additional VOA information beyond the exterior-square dimension identity. It does not yet force the parity of \(\binom D2\). The literal state row retains its clearing scalar \(\alpha\), and the critical exterior slice is not a module for all modes. The missing parity has been localized to a complete, finite trace identity with the contact retained.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the eighth batch. The global seed, complete original coevaluation, and literal holomorphic state witness retain their established scope. These are author derivations awaiting independent review. The companion [exterior mode note](dyadic-exterior-mode.md) constructs the actual middle-slice quadratic operation and its original-dual normalization.

## The physical exterior module

Work over the dyadic DVR \(R\), with conformal seed \(S\), central charge \(24n\), and \(P=S_n\) of rank \(D\). Let \(\sigma\) exchange the two tensor factors. The negative eigenspace of the actual tensor VOA identifies integrally with
\[
\mathcal A=\Lambda_R^2 S,\qquad
a\wedge b\longmapsto a\otimes b-b\otimes a.
\tag{1}
\]
Over the characteristic-zero DVR the negative eigenspace has no diagonal tensor coefficients, so (1) is an isomorphism onto that eigenspace. Every mode of \(\mathcal W=(S\otimes S)^\sigma\) preserves it. Thus \(\mathcal A\) is an actual integral \(\mathcal W\)-module, without a projector divided by two.

Its grade \(M\) is the sum of the two physical seed grades. In particular
\[
\boxed{
\mathcal A_{2n}
=\bigoplus_{r=0}^{n-1} S_r\otimes S_{2n-r}
\ \oplus\ \Lambda^2P.}
\tag{2}
\]
The two-tensor conformal vector is
\(\Omega=\omega\otimes\mathbf1+\mathbf1\otimes\omega\), acting on this grade by \(2n\). The middle block \(\Lambda^2P\) is only a graded direct summand; nonzero-degree modes move it into the other summands.

Write \(f=Z_V\), \(d_r=\operatorname{rank}S_r\), and \(\rho=\binom D2\). The full antisymmetric character is
\[
Z_{\mathcal A}(\tau)=\frac{f(\tau)^2-f(2\tau)}2,\qquad
\dim\mathcal A_{2n}
=\rho+\sum_{r<n}d_rd_{2n-r}.
\tag{3}
\]
The established character congruence \(\operatorname{CT}f^2=D^2+24\gamma\), retained in [the dyadic source](dyadic-jacobi-source.md), gives
\[
\sum_{r<n}d_rd_{2n-r}=12\gamma,\qquad
\dim\mathcal A_{2n}\equiv\rho\pmod2.
\tag{4}
\]
Thus the middle exterior parity is the parity of an actual full physical module grade. Equation (4) is a source reduction, not a vanishing statement.

The inherited tensor pairing restricts under (1) to twice the determinant pairing on \(\Lambda^2P\). Its physical dual coevaluation consequently retains a factor \(1/2\); the companion gives the complete formula. Ordinary traces on the preserved exterior lattice are integral, but no perfect physical pairing is inferred.

## The diagonal operation has a circle contact

For a homogeneous state \(u\in S_h\), write
\[
\Delta u=u\otimes\mathbf1+\mathbf1\otimes u.
\tag{5}
\]
This is an actual invariant state. It is not being treated as a vertex-algebra coproduct. Indeed, the tensor-product vertex operators and creation give the literal state identity
\[
\boxed{
(\Delta u)\circ(\Delta v)
=\Delta(u\circ v)+\kappa(u,v),}
\tag{6}
\]
where
\[
\boxed{
\kappa(u,v)=((T+h)u)\otimes v
+v\otimes((T+h)u),\qquad T=L_{-1}.}
\tag{7}
\]
The circle product on the left is that of the two-copy VOA. To derive (6), its two same-factor terms give \(\Delta(u\circ v)\). Each cross term has the form \(e^{zT}u\otimes v\) or \(v\otimes e^{zT}u\). The coefficient selected by \((1+z)^h z^{-2}\) is exactly \(Tu+hu\).

Both weights in the inhomogeneous state \((T+h)u\) remain. In particular its zero mode cannot be computed by keeping only \(Tu\) or only \(hu\).

The actual holomorphic witness is
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad0\ne\alpha\in R.
\tag{8}
\]
It comes from the full state relation \([\omega]=0\) in the characteristic-zero Zhu algebra, with the integral clearing retained, as in [the finite holomorphic source](holomorphic-trace-source.md). Applying (6) gives
\[
\boxed{
\alpha\Omega=
\sum_i(\Delta u_i)\circ(\Delta v_i)
-\sum_i\kappa(u_i,v_i).}
\tag{9}
\]
This is a literal equality of original two-copy states. It uses holomorphicity through (8), rather than only a rank or a finite operator identity.

In the ordinary Zhu algebra of \(\mathcal W_K\), it gives the genuine Harish–Chandra-type relation
\[
\left[\sum_i\kappa(u_i,v_i)\right]
=-\alpha[\Omega].
\tag{10}
\]
It does not say that this contact has zero action at the excited physical grade \(2n\). The higher-mode returns below measure that distinction explicitly.

## Complete mode form of the contact

For \(u\in S_h\), let \(U_s=u_{h-1-s}\), so \(U_s\) changes physical grade by \(s\). Define \(V_s\) similarly for \(v\). On the exterior module put
\[
d\Gamma(A)(a\wedge b)=Aa\wedge b+a\wedge Ab,
\]
and
\[
C(A,B)(a\wedge b)=Aa\wedge Bb+Ba\wedge Ab.
\tag{11}
\]
These are actual restrictions of \(A\otimes1+1\otimes A\) and \(A\otimes B+B\otimes A\). They obey
\[
d\Gamma(A)d\Gamma(B)=d\Gamma(AB)+C(A,B).
\tag{12}
\]

The inhomogeneous zero mode of (7) is
\[
\begin{aligned}
o(\kappa(u,v))
&=\sum_{s\in\mathbb Z}s\,C(U_s,V_{-s})\\
&=\boxed{\sum_{s\ge1}s
\bigl(C(U_s,V_{-s})-C(V_s,U_{-s})\bigr).}
\end{aligned}
\tag{13}
\]
For the first line, the degree-\(s\) mode of \(Tu\) is \((s-h)U_s\); adding \(hu\) supplies the coefficient \(s\). The \(s=0\) term vanishes, and pairing \(s\) with \(-s\) gives the second line.

Each sum is finite on a fixed physical grade. A negative-degree factor annihilates a state below its lowering degree. Formula (13) is precisely the correction that is lost by applying the primitive diagonal operation to products of modes.

## Exact trace of the exterior contact

Let \(A_s:S_r\to S_{r+s}\) and \(B_{-s}:S_t\to S_{t-s}\), with \(s>0\). On the exterior grade \(M\), the cross operator has trace
\[
\boxed{
\operatorname{Tr}_{\mathcal A_M}C(A_s,B_{-s})
=
\begin{cases}
-\operatorname{Tr}_{S_{(M-s)/2}}(B_{-s}A_s),
 &M-s\text{ even and }M\ge s,\\
0,&\text{otherwise}.
\end{cases}}
\tag{14}
\]
A direct integral proof uses the unordered grade-pair decomposition. A cross term can return to the same unordered pair only by exchanging its two grades. This requires \(t=r+s\) and \(2r+s=M\); rewriting the exchanged wedge contributes the minus sign. The trace is then the ordinary trace of \(B_{-s}A_s\). No division by two or replacement of the original dual is used.

At the selected physical grade \(M=2n\), only even shifts \(s=2j\) contribute. Put
\[
K_{i,s}=V_{i,-s}U_{i,s}-U_{i,-s}V_{i,s}.
\tag{15}
\]
Then (13)–(14) give
\[
\boxed{
\operatorname{Tr}_{\mathcal A_{2n}}
o\!\left(\sum_i\kappa(u_i,v_i)\right)
=-2\sum_i\sum_{j=1}^{n}
j\,\operatorname{Tr}_{S_{n-j}}K_{i,2j}.}
\tag{16}
\]
Every return has physical intermediate grades \(n-j\) and \(n+j\), both at most \(2n\). The actual witness fields may have higher weights and remain in the formula.

The contact is thus an even integral trace, but its half is a specified lower-grade mode-path sum. That half cannot be set to zero merely because the unhalved trace is even.

## The lifted finite trace relation

Let
\[
\mathcal U_{i,s}=d\Gamma(U_{i,s}),\qquad
\mathcal V_{i,s}=d\Gamma(V_{i,s}),
\]
and on \(\mathcal A_{2n-s}\) define
\[
\mathcal K_{i,s}
=\mathcal V_{i,-s}\mathcal U_{i,s}
-\mathcal U_{i,-s}\mathcal V_{i,s}.
\tag{17}
\]
These are genuine products of modes of invariant states. The balanced-circle identity and trace cyclicity between physical grades give
\[
\operatorname{Tr}_{\mathcal A_{2n}}
\sum_i o((\Delta u_i)\circ(\Delta v_i))
=\sum_i\sum_{s=1}^{2n}
s\,\operatorname{Tr}_{\mathcal A_{2n-s}}\mathcal K_{i,s}.
\tag{18}
\]
Taking the full trace of (9), and using (16), proves
\[
\boxed{
2\alpha n\,\dim\mathcal A_{2n}
=
\sum_i\sum_{s=1}^{2n}
s\,\operatorname{Tr}_{\mathcal A_{2n-s}}\mathcal K_{i,s}
+
2\sum_i\sum_{j=1}^{n}
j\,\operatorname{Tr}_{S_{n-j}}K_{i,2j}.}
\tag{19}
\]
This is a finite relation on actual physical grades through \(2n\). All original mode adjoints and mixed coevaluations may be used to write these traces, with the exterior pairing factor retained.

In particular the first sum on the right is even. Its half is well defined as an integral scalar, and
\[
\boxed{
\alpha n\,\dim\mathcal A_{2n}
=
\frac12\sum_{i,s}s\,
\operatorname{Tr}_{\mathcal A_{2n-s}}\mathcal K_{i,s}
+
\sum_{i,j}j\,\operatorname{Tr}_{S_{n-j}}K_{i,2j}.}
\tag{20}
\]
The half applies to the complete first sum, not to each of its terms separately.

If \(\alpha\) were a dyadic unit, (4) and (20) would identify the desired exterior parity with the parity of this complete finite return. The available holomorphic witness does not make \(\alpha\) a unit, and actual conformal Zhu torsion prevents assuming so universally. If \(\alpha\) is even, the left side of (20) loses the parity being sought. No cancellation of \(\alpha\) in this torsion observation is justified.

## The contact is nonzero on an actual lowest module grade

Let \(\ell>0\) be the first positive weight of \(V\). Since \(\omega\ne0\), one has \(\ell=1\) or \(2\). The lowest physical grade of the antisymmetric tensor module is
\[
\mathcal A_\ell=
\{u\otimes\mathbf1-\mathbf1\otimes u:u\in V_\ell\}.
\tag{21}
\]
It is nonzero. Every circle zero mode of the invariant VOA annihilates this lowest module grade: in its balanced-circle formula the rightmost positive lowering degree lands below \(\ell\), where the module is zero. Applying the actual state row (9) therefore gives
\[
\boxed{
o\!\left(\sum_i\kappa(u_i,v_i)\right)\big|_{\mathcal A_\ell}
=-\alpha\ell I_{\mathcal A_\ell}.}
\tag{22}
\]
This is nonzero in characteristic zero. Thus the correction has a genuine nonzero Harish–Chandra class in the symmetric orbifold; original holomorphicity does not make it disappear. At the excited critical grade, (16) and (19) supply the complete additional returns rather than replacing them by the lowest-grade scalar.

Changing the witness in (8) while keeping \(\alpha\) fixed does not allow its contact to be adjusted independently. If \(\sum_i u_i\circ v_i=0\), equation (6) identifies the resulting \(\sum_i\kappa(u_i,v_i)\) with the corresponding sum of invariant circle states. Their critical traces are the same, including the full even-shift terms in (16). Hence witness variation changes the two contributions of (19) together, leaving the complete equality fixed.

## The marked exterior coefficient and the remaining condition

The actual physical-grading comparison in [the secondary-contact note](physical-grading-secondary-contact.md) leaves the vacuum coefficient
\[
-2n\rho,\qquad \rho=\operatorname{rank}\Lambda^2P=\binom D2.
\tag{23}
\]
The companion exterior note realizes \(\rho\) and its characteristic refinements by actual two-copy modes, not by an abstract dimension polynomial. It also records the nonzero return terms preventing the middle compression from being a representation of the whole invariant VOA.

Equations (9) and (19) add a genuine state-level relation to this source. They show exactly how an exterior or characteristic operation must be corrected before a holomorphic circle relation can act on it. They do not show that the finite return in (20) is even, and their clearing scalar is retained.

A further chiral or Harish–Chandra argument would have to control the complete right side of (20), or provide a normalization-independent replacement of (8) whose exterior contact is evaluated on the original dual source. Treating \(\Delta\) as a coproduct, discarding \(\kappa\), using the ordinary Zhu quotient on an excited grade, or replacing the middle compression by a module would omit actual terms of the construction. No missing parity relation has been established here.
