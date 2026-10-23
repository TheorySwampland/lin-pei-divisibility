# Global face correction period

Status: an explicit \(H_I\)-valued cochain now has compatible values on every displayed global product face, the three old-current corrections, and the unit-current endpoint. Its selected value can be preserved under an exact conformal-line lattice condition. The remaining Chevalley defect is an explicit cup expression. Actual unit-product homotopies and finite current interpolation compute its compatibility period; the color-moving primitive gives the full selected period without a conformal divisibility factor. These are concrete obstructions to extending the cochain, not an assumption that the original Ward invariant exists. Written 2026-10-23.

## Scope and the scalar extraction cochain

The [entry](../ENTRY.md) was reread in full. Use the original lattices and modules

\[
I=A\cap\nu^{-1}U,
\qquad C=L\cap\nu^{-1}U,
\qquad M=U/C,
\qquad H_I=(\nu I+L)/A.
\tag{1}
\]

Write \(\nu=u_0/d\), with \(u_0\in R^\times\), so \(I_0=dR\mathbf1\). Let \(X_J,Y_J\) be the separate main and auxiliary actions of an allowed \(I\)-current. The auxiliary module is \(A_I^\circ=R\mathbf1\oplus I_{>0}\). Since every allowed current maps that module into \(I\), the scalar extraction

\[
\boxed{
\tau_J(a)=\frac{\operatorname{pr}_0(Y_Ja)}d\in S
\qquad(a\in A_I^\circ)
}
\tag{2}
\]

is integral over the separated-mark sewing ring \(S\). This is division of an element already in the ideal \(dS\), not division of a current label or a state outside its lattice.

For \(h\in\widehat H_I\otimes S\), define

\[
\boxed{
\Psi_h([J;u\otimes a])
=\tau_J(a)B(u,h)\pmod R.
}
\tag{3}
\]

The pairing is the genuine linking \(M\times H_I\to F/R\). Equivalently, the state-dependent dual coefficient of (3) is \(\tau_J(a)h\in\widehat H_I\). Thus (3) is an actual allowed correction cochain on every finite chain carrier under consideration.

There is a useful integral cohomological interpretation of (2). Auxiliary vacuum projection modulo \(d\) is current-invariant because \(\operatorname{pr}_0(Y_Ja)\in dS\). The cochain \(\tau\) is its integral connecting cochain. Its identity

\[
\tau_{[J,K]}(a)=\tau_J(Y_Ka)-\tau_K(Y_Ja)
\tag{4}
\]

follows directly from the actual auxiliary module commutator. No invariant main functional is assumed.

## Compatibility with every product face

For the original Cauchy currents, write

\[
Y_ba=c_0\mathbf1+c_+.
\tag{5}
\]

The [global product homotopy](global-product-cone-homotopy.md) gives

\[
\partial(\mathcal T_{b,a}(u),-\Omega_{b,a}(u))
=\kappa_{b,a}(u)-\sigma(c_0,u),
\qquad
\Omega_{b,a}=\Omega_a-\Omega_b-\Omega_f.
\tag{6}
\]

The cochain (3) has the following exact values.

* Each old-current face in \(i\Omega_a,i\Omega_b,i\Omega_f\) has auxiliary input \(\mathbf1\). Its current is regular at that mark, so \(Y_J\mathbf1=0\) and its value under (3) is zero.
* The Cauchy section term \([D_a;X_bu\otimes\mathbf1]\), for positive \(a\), has value zero because \(\operatorname{pr}_0a=0\). The same applies to \([D_{c_+};u\otimes\mathbf1]\).
* The ordered face \([D_b;u\otimes a]\) and the full fused face \([D_c;u\otimes\mathbf1]\) both have value \((c_0/d)B(u,h)\).
* The retained scalar endpoint \(\sigma(c_0,u)=([D_{c_0\mathbf1};u\otimes\mathbf1],0)\) has that same value.

Consequently,

\[
\boxed{
\Psi_h(\kappa_{b,a}(u))
=\Psi_h(\sigma(c_0,u))
=\frac{c_0}dB(u,h),
\qquad
\Psi_h\partial(\mathcal T_{b,a},-\Omega_{b,a})=0.
}
\tag{7}
\]

These statements include the main-point double pole and the complete old corrections: their values vanish because the currents are actually old, not because their output grades are omitted. The cochain also vanishes on \(iC_1\) and on the degree-zero Cauchy contraction of positive auxiliary states, so it is normalized for the relative presentation.

This supplies full compatibility with the displayed global product relations. It does not yet make (3) a cocycle for every degree-two current or colored collision relation.

## The selected correction is explicit

Take \(\nu=n/12\), assume \(A_n\subseteq I_n\), and retain an allowed conformal multiple \(b=\lambda\omega\in I\). Put

\[
q_n=L_{-n}\mathbf1=T^{(n-2)}\omega\quad(n\ge2),
\qquad
v_0=\frac\lambda d q_n\pmod C,
\qquad
\mu_b=\lambda\frac{nd_n}{12}\pmod R.
\tag{8}
\]

The coefficient \(v_0\) belongs to \(M_n\). Its integrality follows from \(\lambda\omega\in I\) and divided translation. The selected scalar endpoint is

\[
[D_{d\mathbf1};f_{2,n+1}(t,Q)v_0\otimes\mathbf1].
\tag{9}
\]

The series \(f=f_{2,n+1}(t,Q)\) is a unit of the separated-mark \(Q\)-adic ring: its nodal coefficient is

\[
f(t,0)=\frac{(-1)^nt^n}{(t-1)^{n+2}}.
\tag{10}
\]

Thus no arithmetic integer is inverted in forming \(f^{-1}\).

Because \(H_{I,n}=E_n=M_n^\vee\) under the selected premise, an element \(h_0\in H_{I,n}\) with

\[
B(v_0,h_0)=\mu_b
\tag{11}
\]

exists if and only if

\[
\boxed{\operatorname{Ann}_R(v_0)\,\mu_b=0\quad\text{in }F/R.}
\tag{12}
\]

This is now the annihilator of the actual full global endpoint, not the annihilator of the earlier ordered-product face map. Necessity is immediate. For sufficiency, prescribe the functional on the cyclic submodule \(Rv_0\), and extend it to the finite torsion module \(M_n\) using the injectivity of \(F/R\) over the DVR; perfect linking identifies the extension with an element of \(E_n=H_{I,n}\).

When (12) holds, set

\[
h_t=f^{-1}h_0.
\tag{13}
\]

The cochain \(\Psi_{h_t}\) then takes the selected global product sum and its endpoint to \(\mu_b\), with all old-current faces still zero.

There is an explicit correction on the original selected cyclic carrier. For \(p\in A_n\), define

\[
\boxed{
\mathfrak h_n(p)
=\lambda\nu p
-\frac{\lambda L_np}{d}\,h_0
\quad\text{in }H_{I,n}.
}
\tag{14}
\]

The scalar \(\lambda L_np\) belongs to \(dR\), because it is the vacuum component of an actual \(I\)-product. Hence (14) is integral in the stated correction module. For dual bases \(p_i,w_i\),

\[
\sum_i B(w_i,\mathfrak h_n(p_i))
=\lambda\nu d_n-B(v_0,h_0)=0.
\tag{15}
\]

Thus the correction preserves the selected value exactly. Its corrected pairing on the ordered input is

\[
\lambda\nu B(u,p)-B(u,\mathfrak h_n(p))
=\frac{\lambda L_np}{d}B(u,h_0),
\tag{16}
\]

which is precisely the selected specialization of (7) after the factor \(f\) has canceled. The correction (14) is independent of the auxiliary parameter.

The already justified three-color cyclic orbit transports this selected correction without averaging. No cyclic action on the entire global collision complex is inferred merely from that selected orbit.

## Exact conformal-line annihilator

Condition (12) is a one-dimensional lattice calculation. For \(n\ge2\), let

\[
g_LR=B(q_n,L_n),
\qquad g_AR=B(q_n,A_n).
\tag{17}
\]

These are the content ideals of \(q_n\) in the selfdual lattice \(L_n\) and in \(U_n=A_n^\#\), respectively. Since \(v_0=(\lambda/d)q_n\), membership \(rv_0\in C=L\cap\nu^{-1}U\) is equivalent to the two integral pairing conditions

\[
r\lambda g_L\subseteq dR,
\qquad
r u_0\lambda g_A\subseteq d^2R.
\]

Consequently,

\[
\boxed{
\operatorname{Ann}_R(v_0)
=R\cap\frac{d}{\lambda g_L}R
\cap\frac{d^2}{u_0\lambda g_A}R.
}
\tag{18}
\]

For a uniformizer valuation, its exponent is

\[
\boxed{
\max\{0,\ v(d)-v(\lambda)-v(g_L),\
2v(d)-v(\lambda)-v(g_A)\}.
}
\tag{19}
\]

The selected premise implies \(q_n\in I_n\), hence \(v(g_A)\ge v(d)\). In particular, the endpoint is killed by \(d\), as already known. Equations (18)–(19) retain the finer information needed to decide whether it can carry the prescribed phase \(\mu_b\). A nonzero coefficient class of insufficient order cannot be assigned a larger-order selected value by an allowed correction.

For \(n=1\), the endpoint is zero because \(q_1=0\); in that case this endpoint normalization requires \(\mu_b=0\). No conformal-line inverse or cancellation of \(\lambda\) is inserted.

## The remaining Chevalley defect

Use the convention

\[
d_2[J,K;m]=[J;Km]-[K;Jm]-[[J,K];m].
\]

Equation (4) cancels the purely auxiliary terms in \(\Psi_h d_2\), leaving

\[
\boxed{
(d\Psi_h)(J,K;u\otimes a)
=\tau_J(a)B(X_Ku,h)
-\tau_K(a)B(X_Ju,h).
}
\tag{20}
\]

This is an actual finite cup expression involving the main Ward defect and the integral auxiliary connecting cochain. It is not set to zero by the global product relation (7).

For two positive Cauchy currents and auxiliary vacuum, both \(\tau_J(\mathbf1)\) and \(\tau_K(\mathbf1)\) vanish. This explains why the first binary commutator relation is compatible with (3). The scalar current exposes the next obstruction. Put

\[
c=D_{d\mathbf1}.
\]

Then \(c\) is central, \(X_c=-d\), and

\[
\tau_c(a)=\operatorname{pr}_0a.
\tag{21}
\]

For a current \(J\) whose auxiliary vacuum creation is positive, equation (20) becomes

\[
\boxed{(d\Psi_h)(c,J;u\otimes\mathbf1)=B(X_Ju,h).}
\tag{22}
\]

Thus completing (3) to a current cocycle cannot be justified by assuming that an old invariant correction exists. It would require actually filling (20), including the scalar-current test (22). In particular, known nonvanishing of an ordinary original-row invariants obstruction is not bypassed by the state-dependent correction (14).

## An actual unit-product relation in the original label ideal

There is a concrete chain interpretation of (22). The global product homotopy is valid also for the weight-zero allowed label \(d\mathbf1\). For a positive \(a\in I\), its auxiliary product is \(da\), and

\[
X_c=-d,\qquad D_{da}=dD_a.
\]

The two Cauchy section terms cancel. Therefore the relative product cycle is simply

\[
\kappa_{d\mathbf1,a}(u)=([c;u\otimes a],0),
\]

and the actual collision chain gives

\[
\boxed{
\partial\mathcal P_a(u)=([c;u\otimes a],0),
\qquad
\mathcal P_a(u)=(\mathcal T_{d\mathbf1,a}(u),-\Omega_{d\mathbf1,a}(u)).
}
\tag{23}
\]

The finite coefficient formulas remain valid for weight zero: the vacuum label has only mode \(-1\), so no infinite state sum is introduced. The old scalar-current correction in (23) is retained.

For \(a_J=Y_J\mathbf1\in I_{>0}\), the ordinary Chevalley chain has differential

\[
d_2[c,J;u\otimes\mathbf1]
=[c;X_Ju\otimes\mathbf1]+[c;u\otimes a_J].
\tag{24}
\]

Subtracting (23) gives the explicit original-label-ideal primitive

\[
\boxed{
\partial\left(
([c,J;u\otimes\mathbf1],0)-\mathcal P_{a_J}(u)
\right)
=\sigma(X_Ju).
}
\tag{25}
\]

Thus scalar-current endpoints of actual main-current images are boundaries in the specified integral collision enlargement. No \(D_{\mathbf1}\), dual-color field, or division by \(d\) is used.

## Finite interpolation and a computed compatibility period

For a fixed main weight \(m>0\), an allowed current with label \(\lambda\omega\) can realize \(\lambda L_0\) on that weight at nodal order. Its target scalar coefficient in the logarithmic frame is

\[
f_{\mathrm{tar}}(z)=\frac{z-1}{z},
\]

so that the ordinary current coefficient is \(z f_{\mathrm{tar}}(z)=x\), and its residue operator is \(\lambda\omega_1=\lambda L_0\).

Set \(s=(z-1)/(z-t)\), and choose \(L\ge m+2\). Truncate

\[
f_{\mathrm{tar}}(z(s))
=\frac{(1-t)s}{1-ts}
\]

modulo \(s^L\), obtaining \(P(s)\). The explicit nodal interpolant is

\[
\boxed{
F_0(z)=P(s)
-\frac{P(1)-P(t^{-1})}{1-t^{-1}}
s^L(s-t^{-1}).
}
\tag{26}
\]

It has poles only at the auxiliary mark, matches the target main jet, and has equal values at the two node branches. Every denominator in (26) is a geometric unit.

The main jet can be made exact through any fixed sewing truncation as well. Let \(S_0=R[t,t^{-1},(t-1)^{-1}]\) and \(\mathcal J_L=S_0[x]/x^L\). Formula (26), with an arbitrary input jet in place of \(f_{\mathrm{tar}}\), defines an \(S_0\)-linear nodal right inverse \(\mathcal I\) to the main-jet map. Its outputs have auxiliary pole order at most \(L+1\). Write each such output uniquely as

\[
c_0+\sum_{j=1}^{L}e_j\frac{z}{(z-t)^{j+1}}.
\]

The integral Tate lift \(\mathcal L\) replaces the rational summands by \(E_j(z,t,Q)=\partial_t^{(j)}Z(z/t,Q)\), as in [the two-mark interpolation](two-mark-current-lift.md). The finite jet matrix is

\[
\mathcal A(Q)=\operatorname{jet}_L\mathcal L\mathcal I
=\operatorname{id}+Q\mathcal M(Q).
\]

Modulo \(Q^N\), its inverse is the finite geometric series in \(-Q\mathcal M(Q)\). Thus

\[
F_Q=\mathcal L\mathcal I\mathcal A(Q)^{-1}
\bigl(f_{\mathrm{tar}}\bmod x^L\bigr)
\]

has exactly the requested main jet modulo \(Q^N\), with the same auxiliary pole bound. This construction introduces no arithmetic denominator. The current \(J_m=J_{\lambda\omega}(F_Q)\) therefore has the exact main action at the chosen sewing truncation

\[
X_{J_m}u=\lambda m u\qquad(u\in M_m).
\tag{27}
\]

The auxiliary vacuum creation \(a_{J_m}\) is a finite positive sum of divided descendants of \(\lambda\omega\), hence belongs to \(I_{>0}\). Formula (25) therefore gives

\[
\boxed{\lambda m\,\sigma(u)=\partial\mathcal U_m(u)\pmod{Q^N},}
\tag{28}
\]

with \(\mathcal U_m\) explicitly given by (25) using \(J_m\). In particular it applies to the selected relation modulo \(Q^{n+1}\). The additional carrier remains finite, although its auxiliary descendant cutoff is larger than the first product carrier: its auxiliary creation weights are at most \(L+2\).

Applying (3) to this actual boundary computes its period:

\[
\boxed{\Psi_h\partial\mathcal U_m(u)=\lambda m B(u,h).}
\tag{29}
\]

On the selected normalized endpoint, it is \(\lambda n\mu_b\). If \(\lambda n\) is a unit, the endpoint itself is a boundary in this original-label collision enlargement, and a nonzero value \(\mu_b\) cannot survive as a relative cocycle. In the critical even dyadic case, the factor \(n\) is not a unit and cannot be canceled; the resulting period may already be annihilated by the known endpoint torsion. Equation (29) records the distinction exactly.

## The full period after color motion

The complementary [colored unit-current primitive](colored-unit-current-primitive.md) supplies a stronger actual chain after allowing the unique dual color to move into an integrated field. For an integral lift \(v\in U_k\), it constructs

\[
\partial(\mathcal P^{\mathrm{col}}(v),-\Omega^{\mathrm{col}}(v))
=\sigma(\bar v),
\qquad
\Omega^{\mathrm{col}}(v)=-[E_d;(T+k)\bar v],
\tag{30}
\]

where \(E_d=d\mathbf1\,dz/z\) is an actual old scalar current. Both boundary terms of (30) belong to the original orientation on which (3) is already defined. The old term has \(\tau_{E_d}(\mathbf1)=0\). Hence

\[
\boxed{
\Psi_{h_t}\partial(\mathcal P^{\mathrm{col}}(v_n),-\Omega^{\mathrm{col}}(v_n))
=B(v_n,h_t)=\mu_b.
}
\tag{31}
\]

This is the full compatibility period, with no \(n\), \(d\), two, or three divided out. It applies also when the weaker original-label period (29) is killed by a nonunit factor.

Equation (31) is not a proof that \(\mu_b=0\). It proves that the explicit value-preserving full-face cochain (3) cannot extend to a closed relative cochain through that actual color-moving primitive unless its selected period vanishes. Any proposed further correction must confront (31), rather than appealing only to compatibility with the ordered and fused faces. Changing the value on the old cycle would abandon the displayed relative normalization; changing the endpoint value would abandon the selected normalization.

Thus the global product face correction is now concrete, and its next obstruction is represented by explicit finite chains. The remaining native cyclic comparison must supply a reason that this period vanishes, or construct a different comparison whose additional terms retain the selected value and have controlled periods. Neither the free three-color orbit, the ordinary Ward invariants problem, nor a formal declaration of a Connes operator supplies that step.
